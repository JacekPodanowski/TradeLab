"""The panel's Research, Formations and Trader pages: live Lab state, not analyzer tables, so they work in fixture
mode too.

Research: control/research.yaml (every write commits only that file), data/research/status.json from the
research worker, and the backfill grid. Meditation (the top bar's button) is a 2-hour research pause in that file.
Formations: formations/*.yaml (the Formationer writes each verdict into its file); archived ones are not shown.
Trader: data/lab/traders.json written by lab-sync, plus buttons that call the Trader through the Lab.
The Book (the Strategies page's card): results/data/book.csv, the research worker's daily map of the book.

Every function the pages need is in CALLS, by name, as `fn(root, data, *args, **kwargs)`: the panel runs them here,
or (the PC's panel, LAB_URL set) on the VPS through the `lab-api`, which runs the same functions on the Lab's files.
"""
from __future__ import annotations

import os
from datetime import datetime, timedelta, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

from fastapi import Body, FastAPI, Form, Request
from fastapi.responses import HTMLResponse, JSONResponse, PlainTextResponse, Response

from ..research import config as rc
from ..research.backfill import Backfill, load_engine
from ..research.schedule import DAYS, base_state, override_active, override_end, state, window_on
from ..research.worker import read_status
from ..sync.client import TraderError, TraderUnreachable
from ..sync.lab import Lab, SyncError

UTC = timezone.utc
WORKER_STALE_S = 120


def _now() -> datetime:
    return datetime.now(UTC)


# ---------------- research ----------------
def week_view(cfg: dict, now: datetime) -> list[dict]:
    """7 rows (Mon..Sun of this week, local) of ON segments from the schedule (without the override)."""
    tz = ZoneInfo(cfg["timezone"])
    local_now = now.astimezone(tz)
    monday = local_now.date() - timedelta(days=local_now.weekday())
    days = []
    for i in range(7):
        d = monday + timedelta(days=i)
        segs, cur = [], None
        for slot in range(96):
            t = (datetime.combine(d, datetime.min.time()) + timedelta(minutes=15 * slot)).replace(tzinfo=tz)
            on, source, label = base_state(cfg, t.astimezone(UTC))
            kind = ("once" if source == "once" else "on") if on else None
            if cur and cur["kind"] == kind and cur["title"] == label:
                cur["end"] = slot + 1
            else:
                cur = {"kind": kind, "start": slot, "end": slot + 1, "title": label}
                segs.append(cur)
        now_pct = None
        if d == local_now.date():
            now_pct = round((local_now.hour * 60 + local_now.minute) / 1440 * 100, 2)
        days.append({"name": DAYS[i].title(), "date": d.isoformat(), "today": d == local_now.date(), "now": now_pct,
                     "segs": [{"kind": s["kind"], "left": s["start"] / 96 * 100, "width": (s["end"] - s["start"]) / 96 * 100,
                               "title": s["title"]} for s in segs if s["kind"]]})
    return days


def meditation(cfg: dict, now: datetime | None = None) -> dict | None:
    """{until, left_s} while a meditation runs, else None."""
    now = now or _now()
    o = cfg.get("override")
    if not o or o.get("why") != "meditate" or not override_active(cfg, now):
        return None
    end = override_end(cfg, o)
    return {"until": end.isoformat(), "left_s": max(0, int((end - now).total_seconds()))}


def meditation_state(root: Path) -> dict | None:
    try:
        return meditation(rc.load(root))
    except (OSError, ValueError, KeyError):         # a broken research.yaml never breaks the status bar
        return None


def set_meditation(root: Path, on: bool) -> str | None:
    """Start a 2-hour meditation, or end the running one (research follows the schedule again)."""
    cfg = rc.load(root)
    if on:
        return _apply(root, rc.meditate, "meditate 2 h")
    if meditation(cfg) is None:
        return None
    return _apply(root, rc.clear_override, "end meditation")


def research_data(root: Path, data: Path, now: datetime | None = None) -> dict:
    now = now or _now()
    cfg = rc.load(root)
    st = state(cfg, now)
    tz = ZoneInfo(cfg["timezone"])
    worker = read_status(data)
    stale = worker is None or (now - datetime.fromisoformat(worker["updated_at"])).total_seconds() > WORKER_STALE_S
    bf = Backfill(root, data, None, load_engine()).grid(now)
    return {"config": cfg, "state": {**st.as_dict(cfg["timezone"]), "on": st.on}, "worker": worker, "worker_stale": stale,
            "backfill": bf, "meditation": meditation(cfg, now), "today": now.astimezone(tz).date().isoformat(),
            "tomorrow": (now.astimezone(tz).date() + timedelta(days=1)).isoformat()}


def core_columns(worker: dict | None, on: bool = True) -> list[dict]:
    """The Research page's Cores card (owner, 2026-10-06; docs/CORES.md): data/research/status.json's `cores` as the
    research scheduler writes them, one column per core: the task on it now (its own lane's, or "helping <lane>"),
    or while research is asleep the task it stopped there (grey, with a zzz), then the next 3 it will take. Only
    shown, never guessed."""
    out, local = [], int((worker or {}).get("cores_local") or 0)
    for c in (worker or {}).get("cores") or []:
        if not isinstance(c, dict):
            return []                                   # a status from before the scheduler
        now = c.get("now")
        pc = bool(c.get("pc"))                          # one of the PC helper's cores (research/remote.py)
        out.append({"n": c.get("n"), "lane": c.get("lane"), "now": now, "pc": pc,
                    "name": f"PC {c.get('n') - local}" if pc and local else f"Core {c.get('n')}",
                    "now_times": task_times(now), "stopped": None if now or on else c.get("stopped"),
                    "next": [{**t, "times": task_times(t)} for t in (c.get("next") or [])[:3]] if on else []})
    return out


def task_times(t: dict | None) -> str:
    """A task's expected time on each machine, for its tooltip: " · VPS ~12 min · PC ~5 min" (only what is known)."""
    t = t or {}
    return "".join(f" · {name} ~{_span(t[k])}" for name, k in (("VPS", "vps_s"), ("PC", "pc_s")) if t.get(k))


def _span(s: float) -> str:
    m = max(int(round(s / 60)), 1)
    d, rest = divmod(m, 1440)
    h, m = divmod(rest, 60)
    return (f"{d} d {h} h" if d else f"{h} h {m:02d} min" if h else f"{m} min")


def tasks_left(worker: dict | None, tz: str, on: bool = True) -> dict | None:
    """The Cores card's headline (owner, 2026-10-06): every research task still to do and when all are done, from
    the scheduler's `left` (research/scheduler.py: learned seconds per year of data, spread over the cores).
    {"text", "title"}; None for a status from before it."""
    left = (worker or {}).get("left")
    if not isinstance(left, dict):
        return None
    n = int(left.get("tasks") or 0)
    if not n:
        return {"text": "no tasks left", "title": "every lane's queue is empty"}
    text = f"{n:,} task{'s' if n != 1 else ''} left"
    unknown = left.get("unknown") or []
    if not on:
        text += " · asleep"
    elif left.get("eta_s") is not None:
        end = datetime.fromisoformat(worker["updated_at"]) + timedelta(seconds=left["eta_s"])
        local = end.astimezone(ZoneInfo(tz))
        when = f"{local:%H:%M}" if left["eta_s"] < 20 * 3600 else f"{local:%a %d %b %H:%M}"
        text += f" · done in ~{_span(left['eta_s'])} ({when})"
        if left.get("eta_pc_s") is not None and left.get("eta_vps_s") is not None:   # the PC helper (owner, 2026-10-10)
            text += f" · all done: ~{_span(left['eta_pc_s'])} with the PC, ~{_span(left['eta_vps_s'])} VPS only"
    else:
        text += " · time estimate after the first tasks end"
    by = ", ".join(f"{lane} {k:,}" for lane, k in (left.get("by_lane") or {}).items())
    title = by + (f"; {', '.join(unknown)} timed at the other lanes' mean pace until a task of theirs ends"
                  if unknown else "")
    if "evolver" in (left.get("by_lane") or {}):
        title += "; the evolver counts only its current stage"
    return {"text": text, "title": title}


def cores_ctx(root: Path, data: Path, now: datetime | None = None) -> dict:
    """What the Cores card needs, cheaply (it asks every 2 s): the status file and the schedule's ON/OFF.
    `cores_v` changes whenever the card would: the scheduler's `seq`, its run, ON/OFF, a silent worker."""
    now = now or _now()
    cfg = rc.load(root)
    on = state(cfg, now).on
    worker = read_status(data)
    stale = worker is None or (now - datetime.fromisoformat(worker["updated_at"])).total_seconds() > WORKER_STALE_S
    v = "stale" if stale else f"{worker.get('run', '')}.{worker.get('seq', '')}.{int(on)}"
    return {"worker": worker, "worker_stale": stale, "st": {"on": on}, "cores": core_columns(worker, on), "cores_v": v,
            "left": tasks_left(worker, cfg["timezone"], on)}


def research_ctx(root: Path, data: Path, message: str | None = None, error: bool = False) -> dict:
    now = _now()
    d = research_data(root, data, now)
    cfg = d["config"]
    return {"r": d, "cfg": cfg, "st": d["state"], "worker": d["worker"], "worker_stale": d["worker_stale"],
            "cores": core_columns(d["worker"], d["state"]["on"]),
            "cores_v": cores_ctx(root, data, now)["cores_v"], "left": tasks_left(d["worker"], cfg["timezone"], d["state"]["on"]),
            "bf": d["backfill"], "week": week_view(cfg, now), "days": DAYS, "message": message, "error": error,
            "windows": [{**w, "on": window_on(cfg, w)} for w in cfg["windows"]],
            "once": [{**w, "on": window_on(cfg, w)} for w in cfg["once"]]}


# ---------------- formations ----------------
FORMATION_ORDER = {"confirmed": 0, "needs_more_data": 1, "testing": 2, "untested": 3, "rejected": 4}


def formation_next(f: dict, wide: str | None = None, downloads: bool = False) -> tuple[str, str]:
    """(label, css kind): what EXECUTOR.md task 2 step 4 does with a formation next; `wide` = the status of its
    copy on more data (formations/widen.py), if it has one."""
    from ..formations.run import MIN_EVENTS, outdated
    from ..formations.widen import due
    st, r = f.get("status"), f.get("results") or {}
    if wide in ("untested", "testing"):
        return "testing on more data", ""
    if wide:
        return "superseded by its wider test", "loss"
    if st == "testing":
        return "testing now", ""
    if st == "untested":
        return "test queued", ""
    if outdated(f):
        return "re-test queued", ""
    if st == "confirmed":
        return "build a strategy", "acc"
    if st == "rejected":
        return "archive", "loss"
    ci = r.get("ci") or [None, None]
    if str(r.get("why", "")).startswith("edge"):
        return "strategy: better exits", "acc"
    if ci[0] is not None and ci[0] > 0:
        return "strategy test", "acc"
    if due(f) and downloads:                      # widening waits for the downloads, then takes every symbol
        return "more data after the downloads", ""
    if due(f):                                    # widen_all found nothing to add (it runs every 10 minutes)
        return "no more data: strategy or archive", "warn"
    return "watch: strategy or archive", "warn"


def _formation_row(f: dict, wide: str | None = None, downloads: bool = False) -> dict:
    from ..formations.spec import claim_warnings, excess
    r = f.get("results") or {}
    bt = r.get("backtest") or {}
    c = f.get("claim") or {}
    nxt, kind = formation_next(f, wide, downloads)
    unit = "R" if "excess_r" in r else ("ATR" if "excess_atr" in r else "")
    br = bt.get("bracket")
    return {"id": f["id"], "name": f.get("name") or f["id"], "kind": f.get("kind"), "status": f.get("status"),
            "description": f.get("description"), "source": f.get("source") or {},
            "symbols": (f.get("market") or {}).get("symbols") or [],
            "timeframes": (f.get("market") or {}).get("timeframes") or [],
            "claim": {"direction": c.get("direction"), "move_atr": c.get("move_atr"),
                      "horizon": c.get("horizon") or (f"{c['horizon_bars']} bars" if c.get("horizon_bars") else None),
                      "probability": c.get("probability")},
            "tested": r.get("tested"), "period": r.get("period"), "events": r.get("events"),
            "excess": excess(r), "unit": unit, "ci": r.get("ci") or r.get("ci95"), "p": r.get("p"), "q": r.get("q"),
            "hit": r.get("hit"), "baseline_hit": r.get("baseline_hit"),
            "bt": {"trades": bt.get("trades"), "e": bt.get("e_r"), "ci": bt.get("ci") or bt.get("ci95"),
                   "pf": bt.get("pf"), "total": bt.get("total_r"), "screen": bool(bt.get("screen")),
                   "bracket": br if isinstance(br, dict) else None} if bt else None,
            "why": r.get("why") or r.get("error"), "warnings": r.get("warnings") or claim_warnings(f),
            "inverse_of": r.get("inverted_from"), "inverse": (r.get("inverse") or {}).get("id"),
            "next": nxt, "next_kind": kind}


def formations_ctx(root: Path) -> dict:
    """The Formations page: every formation under test with its verdict, best first. Archived ones are not shown
    (owner, 2026-10-06): they live in formations/archive/ and knowledge/failed.md."""
    from ..formations.spec import load
    rows, broken = [], []
    paths = sorted((Path(root) / "formations").glob("*.yaml")) + sorted((Path(root) / "formations" / "discovered").glob("*.yaml"))
    status = {}
    for p in paths:
        try:
            status[p.stem] = load(p).get("status")
        except Exception:                                   # noqa: BLE001  reported below
            pass
    try:                                           # a symbol still downloading: widening waits (formations/widen.py)
        from ..formations.widen import downloading
        downloads = bool(downloading(root))
    except Exception:                              # noqa: BLE001  the page never fails on it
        downloads = False
    for p in paths:
        try:
            rows.append(_formation_row(load(p), status.get(f"{p.stem}_wide"), downloads))
        except Exception:                                   # one broken file never breaks the page
            broken.append(p.name)
    rows.sort(key=lambda x: (FORMATION_ORDER.get(x["status"], 9), -abs(x["excess"] or 0), x["id"]))
    counts: dict[str, int] = {}
    for x in rows:
        counts[x["status"]] = counts.get(x["status"], 0) + 1
    return {"rows": rows, "counts": sorted(counts.items(), key=lambda kv: FORMATION_ORDER.get(kv[0], 9)),
            "broken": broken}


# ---------------- the Book (PLAN.md direction 11 part 6) ----------------
def book_card(root: Path) -> dict | None:
    """The Strategies page's Book card: results/data/book.csv read back by research/book.py `card` (None: no book yet,
    or a file it can't read; the page never fails on it)."""
    from ..research.book import card
    try:
        return card(root)
    except Exception:                              # noqa: BLE001  the page never fails on it
        return None


def _apply(root: Path, change, message: str) -> str:
    cfg = change(rc.load(root))
    commit = rc.save(root, cfg, f"{message} (owner, web panel)")
    return f"Saved{' · commit ' + commit if commit else ''}."


# ---------------- the WebHarvester ----------------
HARVESTER_STALE_S = 600          # the research worker syncs every tick: an older snapshot means it isn't running
RECENT = 12                      # results shown under Recent work


def _iso(s: str | None) -> datetime | None:
    try:
        return datetime.fromisoformat(str(s).replace("Z", "+00:00")) if s else None
    except ValueError:
        return None


def harvester_ctx(root: Path, data: Path, now: datetime | None = None) -> dict:
    """The WebHarvester page (owner, 2026-10-06): the free research agents' state, the topic list in the Executor's
    order with each topic's state, what the agent works on now, and its recent results with their items. Read only
    from TradeLab's side (CLAUDE.md task B: the WebHarvester is a black box): research/topics.yaml,
    research/inbox/free/, and what the research worker's sync writes, data/research/harvester_status.json (the
    runner's state) and data/research/harvester.json (each result, its items kept after the inbox is reviewed)."""
    import json
    from ..research.harvester import digest, harvester_dir, load_topics, read_live, searches
    now = now or _now()
    root, data = Path(root), Path(data)

    def read(p: Path) -> dict:
        try:
            return json.loads(p.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            return {}
    snap = read(data / "research" / "harvester_status.json")
    ledger = read(data / "research" / "harvester.json")
    work = harvester_dir(root)                           # mounted read-only in the panel: the runner's own state
    fresh = read(work / "state.json")                    # beats the sync's snapshot (the live card, every 5 s)
    if snap and fresh:
        snap = {**snap, **{k: fresh.get(k) for k in ("running", "started", "limited_until")},
                "live": read_live(work) if fresh.get("running") else None}
    inbox = root / "research" / "inbox" / "free"
    st_topics = snap.get("topics") or {}
    at = _iso(snap.get("at"))
    stale = at is None or (now - at).total_seconds() > HARVESTER_STALE_S
    limited = _iso(snap.get("limited_until"))
    topics = load_topics(root)
    by_id = {t["id"]: t for t in topics}

    if not snap:
        state, why = "unknown", "the research worker hasn't written the WebHarvester's state yet"
    elif snap.get("paused"):
        state, why = "asleep", f"research is asleep: {snap['paused']}"
    elif snap.get("running"):
        state, why = "working", f"since {_iso(snap.get('started')):%H:%M} UTC" if _iso(snap.get("started")) else "working"
    elif limited and limited > now:
        state, why = "waiting", f"the free models' limit: tries again at {limited:%H:%M} UTC"
    else:
        state, why = "idle", "no topic waiting" if not snap.get("waiting") else "about to take the next topic"

    def topic_state(tid: str) -> tuple[str, str]:
        s, l = st_topics.get(tid, {}), ledger.get(tid, {})
        if snap.get("running") == tid:
            return "running", ""
        if l.get("status") == "collected":
            return ("to review", "result in the inbox") if (inbox / f"{tid}.md").exists() else ("reviewed", "")
        if s.get("status") == "failed":
            return "failed", f"{s.get('tries')} tries: `tradelab research harvester rerun` runs it again"
        if s.get("tries"):
            return "queued", f"retry {s['tries']}"
        return "queued", ""

    rows = []
    for pos, t in enumerate(topics, 1):
        kind, note = topic_state(t["id"])
        rows.append({"n": pos, "id": t["id"], "topic": str(t.get("topic") or "").strip(), "budget": searches(t),
                     "state": kind, "note": note})
    cur = None
    if snap.get("running"):
        t = by_id.get(snap["running"], {})
        started = _iso(snap.get("started"))
        cur = {"id": snap["running"], "topic": str(t.get("topic") or "").strip(), "budget": searches(t) if t else None,
               "focus": str(t.get("focus") or "").strip(), "started": started,
               "minutes": int((now - started).total_seconds() // 60) if started else None,
               "tries": st_topics.get(snap["running"], {}).get("tries", 0), "live": snap.get("live")}

    recent = []
    for tid, l in ledger.items():
        if l.get("status") != "collected":
            continue
        f = inbox / f"{tid}.md"
        g = l if "items" in l else (digest(f.read_text(encoding="utf-8", errors="replace")) if f.exists() else {})
        kinds: dict[str, int] = {}
        for it in g.get("items") or []:
            kinds[it["kind"]] = kinds.get(it["kind"], 0) + 1
        s = st_topics.get(tid, {})
        recent.append({"id": tid, "at": _iso(l.get("at")), "to_review": f.exists(), "found": g.get("items") or [],
                       "kinds": sorted(kinds.items(), key=lambda kv: -kv[1]), "searched": g.get("searched"),
                       "searches": l.get("searches", s.get("searches")), "budget": l.get("budget", s.get("budget"))})
    recent.sort(key=lambda r: r["at"] or datetime.min.replace(tzinfo=timezone.utc), reverse=True)
    week = [r for r in recent if r["at"] and now - r["at"] <= timedelta(days=7)]
    day = [r for r in week if now - r["at"] <= timedelta(days=1)]
    counts: dict[str, int] = {}
    for r in rows:
        counts[r["state"]] = counts.get(r["state"], 0) + 1
    return {"h": {"now": now, "state": state, "why": why, "stale": stale and bool(snap), "at": at, "current": cur, "rows": rows,
                  "counts": counts, "recent": recent[:RECENT], "total": len(recent),
                  "day": len(day), "week": len(week), "items_week": sum(len(r["found"]) for r in week),
                  "searches_week": sum(r["searches"] or 0 for r in week),
                  "to_review": sum(r["to_review"] for r in recent),
                  "failed": sum(1 for s in st_topics.values() if s.get("status") == "failed")}}


# ---------------- trader ----------------
def trader_ctx(root: Path, data: Path, message: str | None = None, error: bool = False) -> dict:
    lab = Lab(root, data, os.environ)
    return {"t": lab.summary(), "message": message, "error": error, "has_backup": "backup" in lab.clients()}


# ---------------- the calls the pages make (by name: the lab-api serves the same list) ----------------
def _research_change(op: str, p: dict, api: bool = False):
    """(change(cfg) -> cfg, commit message) for one of the Research page's writes."""
    sfx = " (API)" if api else ""
    if op == "override":
        def change(cfg):
            if p.get("duration"):
                end = _now() + rc.parse_duration(p["duration"])
            else:
                end = rc.until_local(p["until"], cfg["timezone"]) if p.get("until") else None
            return rc.set_override(cfg, p.get("state", ""), end)
        return change, ("override (API)" if api else "pause by hand" if p.get("state") == "off" else "start by hand")
    if op == "override_clear":
        return rc.clear_override, "follow the schedule again" + sfx
    if op == "add_window":
        days, date, start, end, st = p.get("days") or [], p.get("date") or "", p.get("start", ""), p.get("end", ""), p.get("state") or None

        def change(cfg):
            if date:
                return rc.add_once(cfg, date, start, end, st)[0]
            if not days:
                raise rc.ConfigError("pick at least one day")
            return rc.add_window(cfg, days, start, end, st)[0]
        return change, ("add window (API)" if api else f"add window {'on ' + date if date else ','.join(days)} {start}-{end}")
    if op == "delete_window":
        return (lambda cfg: rc.remove_window(cfg, p["wid"])), f"remove window {p['wid']}" + sfx
    if op == "default":
        return (lambda cfg: rc.set_default(cfg, p.get("value", ""))), ("default (API)" if api else f"default {p.get('value')}")
    if op == "meditate":
        return rc.meditate, "meditate 2 h" + sfx
    if op == "meditate_end":
        return rc.clear_override, "end meditation" + sfx
    raise ValueError(f"unknown research change {op!r}")


def research_op(root: Path, data: Path, op: str, api: bool = False, **p) -> str:
    change, message = _research_change(op, p, api)
    return _apply(root, change, message)


def prioritize(root: Path, data: Path, row: str) -> None:
    Backfill(root, data, None).prioritize(row)


def backfill_grid(root: Path, data: Path) -> dict:
    return Backfill(root, data, None, load_engine()).grid()


TRADER_ACTIONS = ("check", "pull", "push", "takeover", "handback")


def trader_action(root: Path, data: Path, action: str) -> str:
    lab = Lab(root, data, os.environ)
    if action == "check":
        for role in lab.clients():
            lab.check(role)
        return "Checked."
    if action == "pull":
        r = lab.pull("primary")
        return f"Collected {r['new_rows']} new rows; the Trader deleted {r.get('deleted_on_trader') or 0}."
    if action == "push":
        r = lab.push(force=False)
        return "Settings sent." if r["sent"] else "The Trader already has these settings."
    if action == "takeover":
        return " · ".join(lab.takeover())
    if action == "handback":
        return " · ".join(lab.handback())
    raise ValueError(action)


def _gitsync():
    from .. import gitsync
    return gitsync


def trader_summary(root: Path, data: Path) -> dict:
    return Lab(root, data, os.environ).summary()


CALLS = {
    "research_ctx": research_ctx,
    "cores_ctx": lambda root, data: cores_ctx(root, data),
    "research_data": lambda root, data: research_data(root, data),
    "harvester_ctx": lambda root, data: harvester_ctx(root, data),
    "formations_ctx": lambda root, data: formations_ctx(root),
    "book_card": lambda root, data: book_card(root),
    "trader_ctx": trader_ctx,
    "trader_summary": trader_summary,
    "trader_action": trader_action,
    "meditation_state": lambda root, data: meditation_state(root),
    "set_meditation": lambda root, data, on: set_meditation(root, on),
    "research_op": research_op,
    "prioritize": prioritize,
    "backfill_grid": backfill_grid,
    "pull_now": lambda root, data, wait_s=15.0: _gitsync().pull_now(data, min(float(wait_s), 15.0)),   # `tradelab vps pull`
    "pull_state": lambda root, data: _gitsync().pull_answer(data),
}


def local_call(root: Path, data: Path):
    """call(name, *args, **kwargs) that runs the function here."""
    def call(name: str, *args, **kwargs):
        return CALLS[name](root, data, *args, **kwargs)
    return call


def pc_columns(cores: list[dict], pc: dict) -> list[dict]:
    """The PC helper's columns as the work line counts them (owner, 2026-10-11: "same real data"). The VPS's status
    keeps a PC task on its core until its lease ends, after the helper here has slept or given it back; the work
    line reads this PC's own state, so only its `busy` PC columns keep a task, the rest show free."""
    left, out = int(pc.get("busy") or 0), []
    for c in cores:
        if c.get("pc") and c.get("now"):
            if left > 0:
                left -= 1
            else:
                c = {**c, "now": None, "now_times": ""}
        out.append(c)
    return out


def merge_local(ctx: dict, local=None) -> dict:
    """ctx plus what this machine adds (`local(ctx)`); its work line becomes part of the Cores card's version."""
    if local is None:
        return ctx
    extra = local(ctx)
    ctx = {**ctx, **extra}
    if ctx.get("cores") and extra.get("work"):
        ctx["cores"] = pc_columns(ctx["cores"], extra["work"]["pc"])
    if "cores_v" in ctx and extra.get("work"):
        ctx["cores_v"] = f"{ctx['cores_v']}|{extra['work']['text']}"
    return ctx


def register(app: FastAPI, render, root: Path, data: Path, call=None, local=None) -> None:
    """The Research, Trader and Formations routes. `call` runs a CALLS function: here (default) or on the VPS.
    `local(ctx) -> dict` adds what this machine knows (the PC helper's part of the work line, T-102): merged into the
    Research page and the Cores card, its `work.text` part of the card's version."""
    call = call or local_call(root, data)

    def with_local(ctx: dict) -> dict:
        return merge_local(ctx, local)

    def research_page(request: Request, message=None, error=False, status_code=200):
        return render(request, "pages/research.html", status_code=status_code,
                      **with_local(call("research_ctx", message, error)))

    def trader_page(request: Request, message=None, error=False):
        return render(request, "pages/trader.html", **call("trader_ctx", message, error))

    def htmx_only(request: Request):
        if request.headers.get("hx-request") != "true":
            return PlainTextResponse("Use the panel's buttons or the JSON API.", status_code=403)
        return None

    def research_change(request: Request, op: str, **p):
        if denied := htmx_only(request):
            return denied
        try:
            return research_page(request, call("research_op", op, **p))
        except (rc.ConfigError, ValueError) as e:
            return research_page(request, str(e), error=True)

    # ---- research: HTMX ----
    @app.get("/p/research/status", response_class=HTMLResponse)
    def p_research_status(request: Request):
        return render(request, "partials/research_status.html", **call("research_ctx"))

    @app.get("/p/harvester/now", response_class=HTMLResponse)
    def p_harvester_now(request: Request):
        """The WebHarvester page's live "Working on now" card (every 5 s while the page is open)."""
        return render(request, "partials/harvester_now.html", **call("harvester_ctx"))

    @app.get("/p/research/cores", response_class=HTMLResponse)
    def p_research_cores(request: Request, v: str | None = None):
        """The live Cores card: 204 (htmx keeps what it shows) while nothing changed, the new card when it did."""
        ctx = with_local(call("cores_ctx"))
        if v is not None and v == ctx["cores_v"]:
            return Response(status_code=204)
        return render(request, "partials/research_cores.html", **ctx)

    @app.post("/p/research/override", response_class=HTMLResponse)
    def p_override(request: Request, state: str = Form(...), duration: str = Form(""), until: str = Form("")):
        return research_change(request, "override", state=state, duration=duration, until=until)

    @app.post("/p/research/override/clear", response_class=HTMLResponse)
    def p_override_clear(request: Request):
        return research_change(request, "override_clear")

    @app.post("/p/research/windows", response_class=HTMLResponse)
    async def p_add_window(request: Request):
        form = await request.form()
        return research_change(request, "add_window", days=form.getlist("days"), date=form.get("date", ""),
                               start=form.get("start", ""), end=form.get("end", ""), state=form.get("state") or None)

    @app.post("/p/research/windows/{wid}/delete", response_class=HTMLResponse)
    def p_delete_window(request: Request, wid: str):
        return research_change(request, "delete_window", wid=wid)

    @app.post("/p/research/default", response_class=HTMLResponse)
    def p_default(request: Request, value: str = Form(...)):
        return research_change(request, "default", value=value)

    @app.post("/p/research/backfill/priority", response_class=HTMLResponse)
    def p_priority(request: Request, row: str = Form(...)):
        if denied := htmx_only(request):
            return denied
        call("prioritize", row)
        return research_page(request, f"{row} goes next.")

    # ---- research: JSON ----
    def api_change(op: str, **p):
        try:
            call("research_op", op, api=True, **p)
        except (rc.ConfigError, ValueError) as e:
            return JSONResponse({"detail": str(e)}, status_code=422)
        return call("research_data")

    @app.get("/api/research")
    def api_research():
        return call("research_data")

    @app.post("/api/research/override")
    def api_override(body: dict = Body(...)):
        return api_change("override", state=body.get("state", ""), until=body.get("until"))

    @app.delete("/api/research/override")
    def api_override_clear():
        return api_change("override_clear")

    @app.post("/api/research/windows")
    def api_add_window(body: dict = Body(...)):
        return api_change("add_window", date=body.get("date"), days=body.get("days") or [], start=body.get("start", ""),
                          end=body.get("end", ""), state=body.get("state"))

    @app.delete("/api/research/windows/{wid}")
    def api_delete_window(wid: str):
        return api_change("delete_window", wid=wid)

    @app.put("/api/research/default")
    def api_default(body: dict = Body(...)):
        return api_change("default", value=body.get("default", ""))

    @app.post("/api/research/meditate")
    def api_meditate():
        return api_change("meditate")

    @app.delete("/api/research/meditate")
    def api_meditate_end():
        if call("meditation_state") is None:
            return call("research_data")
        return api_change("meditate_end")

    @app.get("/api/research/backfill")
    def api_backfill():
        return call("backfill_grid")

    @app.post("/api/research/backfill/priority")
    def api_priority(body: dict = Body(...)):
        call("prioritize", body.get("row") or f"{body.get('strategy')}@v{body.get('version')}")
        return call("backfill_grid")

    # ---- trader ----
    @app.get("/api/trader")
    def api_trader():
        return call("trader_summary")

    @app.post("/api/trader/{action}")
    def api_trader_action(action: str):
        if action not in TRADER_ACTIONS:
            return Response(status_code=404)
        try:
            msg = call("trader_action", action)
        except (TraderUnreachable, TraderError, SyncError) as e:
            return JSONResponse({"detail": str(e)}, status_code=502)
        return {"message": msg, **call("trader_summary")}

    @app.post("/p/trader/{action}", response_class=HTMLResponse)
    def p_trader_action(request: Request, action: str):
        if denied := htmx_only(request):
            return denied
        if action not in TRADER_ACTIONS:
            return Response(status_code=404)
        try:
            return trader_page(request, call("trader_action", action))
        except (TraderUnreachable, TraderError, SyncError) as e:
            return trader_page(request, str(e), error=True)
