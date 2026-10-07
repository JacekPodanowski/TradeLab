"""The WebHarvester: free research agents the Lab runs by itself (docs/FREE_RESEARCH.md).

The agents live in their own repo, WebHarvester (next to TradeLab on the PC; /harvester in the Lab's
containers, /work in the agents' own): researcher.md (their instructions), tools/ (for them to use),
queue/<id>.md (a topic), results/<id>.md (their answer), state.json (the runner's state).
Two halves:

- run_forever(work)    the `harvester` service. It sees only the WebHarvester repo, never TradeLab, .env or
                        data/. One agent at a time: the first topic in queue/ (the Manager's order in
                        topics.yaml, a retried one behind the rest) -> `opencode run` with a free
                        model (Big Pickle only, owner 2026-10-07), told to read researcher.md and write
                        results/<id>.md, for at most TOPIC_LIMIT_S. No result: the runner exits, so Docker
                        restarts the container fresh, and the same topic runs again; a second failure -> failed. Two
                        topics failing in a row = the free limit: it waits COOLDOWN, then goes on. While the
                        file `paused` exists (research asleep, owner 2026-10-06) it starts no agent and stops a
                        running one; that topic stays first in the queue, nothing counted. Stdlib only.
- sync(root, work)     the Lab's half (the research worker, every tick): the Manager's research/topics.yaml ->
                        queue/<id>.md for each topic not yet run; results/<id>.md -> research/inbox/free/<id>.md,
                        then deleted from WebHarvester; known.md (what we have, so the agents skip it);
                        brief/ (the only TradeLab files the agents see, as copies: the result format, failed.md,
                        our costs, the engine's vocabulary; never the compendium, strategies or results); a draft check under
                        each collected result (its formation/strategy blocks validated); results/HARVESTER.md
                        (the state); the `paused` flag while research is asleep. The
                        Manager reviews the inbox as before. For the panel's WebHarvester page it also writes
                        data/research/harvester_status.json (the runner's state, TradeLab's side) and keeps each
                        result's items in data/research/harvester.json, so they stay after the inbox is reviewed.
"""
from __future__ import annotations

import json
import logging
import os
import re
import shutil
import subprocess
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path

log = logging.getLogger("tradelab.harvester")
UTC = timezone.utc
RUN_TIMEOUT_S = 60 * 60          # one agent run (one model, so one run is the whole attempt)
TOPIC_LIMIT_S = 60 * 60          # one attempt at a topic (owner, 2026-10-07: a topic stuck for 12 h cycling through the
                                 # free models was a bug); no result -> the container restarts and the topic runs again
COOLDOWN = timedelta(hours=1)    # after two failures in a row, the free limit? (owner, 2026-10-07: 1 h, was 2)
MAX_TRIES = 2                    # failed hours before a topic counts as failed (the first resets the container)
LIMIT_AFTER = 2                  # topics failing in a row = the limit
IDLE_S = 60                      # an empty queue is looked at again after this
MIN_RESULT_BYTES = 200
DEFAULT_SEARCHES = 10            # a topic without `searches:` is a medium one (small 1-3 the Manager does itself)
MAX_SEARCHES = 50
MODEL = "opencode/big-pickle"    # the one model the agents use (owner, 2026-10-07: "use Big Pickle only")
ID_RE = re.compile(r"^[a-z0-9][a-z0-9-]{1,79}$")
PAUSED = "paused"                # the flag file: research is asleep, no agent runs
POLL_S = 5                       # a running agent looks for the flag this often

PROMPT = ("Read researcher.md in this folder and follow it exactly. Also read known.md (what we already have) and "
          "brief/ (what TradeLab expects: the result format, the failed list, our costs and our engine's vocabulary). "
          "Your topic is in queue/{id}.md. Write your result to results/{id}.md (that exact name), then stop.")
BRIEF = "brief"                  # WebHarvester/brief/: copies the Lab writes, the only TradeLab files the agents see
DRAFT_HEAD = "## TradeLab draft check"


def now_iso() -> str:
    return datetime.now(UTC).strftime("%Y-%m-%dT%H:%M:%SZ")


def harvester_dir(root: Path) -> Path:
    """The WebHarvester repo: $TRADELAB_HARVESTER, /harvester in a Lab container, else next to the repo."""
    env = os.environ.get("TRADELAB_HARVESTER")
    if env:
        return Path(env)
    if Path("/harvester").is_dir():
        return Path("/harvester")
    return Path(root).resolve().parent / "WebHarvester"


def read_state(work: Path) -> dict:
    try:
        return json.loads((work / "state.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}


def _write_state(work: Path, st: dict) -> None:
    tmp = work / "state.json.tmp"
    tmp.write_text(json.dumps(st, indent=1), encoding="utf-8")
    os.replace(tmp, work / "state.json")


# ---------------- the agents' half (the harvester service) ----------------

def free_models(opencode: str = "opencode") -> list[str]:
    """The models to try, in order: Big Pickle only (owner, 2026-10-07: no switching between models)."""
    return [MODEL]


SEARCH_LINE = re.compile(r"web ?search|web ?fetch", re.I)      # OpenCode prints one line per search / page read


def count_searches(output: str) -> int:
    """Web searches and page reads in an `opencode run` output (failed ones count too: they were tried)."""
    return sum(1 for ln in output.splitlines() if SEARCH_LINE.search(ln) and not ln.lstrip().startswith("Error"))


class Paused(Exception):
    """Research went to sleep while an agent ran: it was stopped, the topic waits."""


def paused(work: Path) -> bool:
    return (Path(work) / PAUSED).exists()


def _agent(cmd: list[str], work: Path, timeout_s: int) -> str:
    """One `opencode run`: its output; stopped (Paused) when the `paused` flag appears, TimeoutExpired past
    timeout_s."""
    p = subprocess.Popen(cmd, cwd=work, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True,
                         encoding="utf-8", errors="replace")
    end = time.monotonic() + timeout_s
    while True:
        try:
            out, _ = p.communicate(timeout=POLL_S)
            return out or ""
        except subprocess.TimeoutExpired:
            if paused(work) or time.monotonic() > end:
                p.kill()
                p.communicate()
                if paused(work):
                    raise Paused() from None
                raise


def run_topic(work: Path, tid: str, models: list[str], opencode: str = "opencode",
              timeout_s: int = RUN_TIMEOUT_S, limit_s: int = TOPIC_LIMIT_S) -> tuple[str | None, int]:
    """Try each model until results/<tid>.md appears, for at most limit_s in all. Returns (the model that answered
    or None, the searches used over every attempt). Raises Paused when research went to sleep meanwhile."""
    out = work / "results" / f"{tid}.md"
    used = 0
    t0 = time.monotonic()
    for m in models:
        if paused(work):
            raise Paused()
        left = limit_s - (time.monotonic() - t0)
        if left <= 0:
            log.warning("harvester: %s gave no result in %d min over the models: to the back of the queue",
                        tid, limit_s // 60)
            break
        try:
            text = _agent([opencode, "run", "-m", m, PROMPT.format(id=tid)], work, min(timeout_s, int(left)))
            used += count_searches(text)
            tail = text[-300:].strip().replace("\n", " ")
        except subprocess.TimeoutExpired:
            tail = "timeout"
        except OSError as e:
            tail = str(e)
        if out.exists() and out.stat().st_size >= MIN_RESULT_BYTES:
            return m, used
        log.info("harvester: %s on %s gave no result (%s)", tid, m, tail[-160:])
    return None, used


def _git_commit(work: Path, msg: str) -> None:
    if not (work / ".git").exists():
        return
    env = dict(os.environ, GIT_AUTHOR_NAME="webharvester", GIT_AUTHOR_EMAIL="webharvester@localhost",
               GIT_COMMITTER_NAME="webharvester", GIT_COMMITTER_EMAIL="webharvester@localhost")
    subprocess.run(["git", "-C", str(work), "add", "-A"], capture_output=True, env=env)
    subprocess.run(["git", "-C", str(work), "commit", "-q", "-m", msg], capture_output=True, env=env)


def step(work: Path, opencode: str = "opencode", models: list[str] | None = None, now: datetime | None = None) -> str:
    """One topic, or nothing. Returns what happened: idle | paused | limited | done | failed | reset."""
    now = now or datetime.now(UTC)
    if paused(work):
        return "paused"
    st = read_state(work)
    topics = st.setdefault("topics", {})
    until = st.get("limited_until")
    if until and datetime.fromisoformat(until.replace("Z", "+00:00")) > now:
        return "limited"
    queue = sorted((work / "queue").glob("*.md"), key=lambda p: (_order(p), p.stat().st_mtime, p.name))   # the list's
    #                                                         order; a topic reset after a failed hour runs again first
    if not queue:
        st.update(running=None, limited_until=None)
        _write_state(work, st)
        return "idle"
    q = queue[0]
    tid = q.stem
    st.update(running=tid, started=now_iso(), limited_until=None)
    _write_state(work, st)
    budget = re.search(r"about (\d+) web searches", q.read_text(encoding="utf-8"))
    try:
        model, used = run_topic(work, tid, models or free_models(opencode), opencode)
    except Paused:                                       # research asleep: the topic waits, nothing counted
        st["running"] = None
        _write_state(work, st)
        log.info("harvester: %s stopped, research is asleep", tid)
        return "paused"
    t = topics.setdefault(tid, {"tries": 0})
    t["searches"] = t.get("searches", 0) + used
    if budget:
        t["budget"] = int(budget[1])
    t["last"] = now_iso()
    st["running"] = None
    if model:
        t.update(status="done", model=model)
        st["fails_in_row"] = 0
        q.unlink(missing_ok=True)
        what = "done"
    else:
        t["tries"] = t.get("tries", 0) + 1
        st["fails_in_row"] = st.get("fails_in_row", 0) + 1
        if t["tries"] >= MAX_TRIES:
            t["status"] = "failed"
            (work / "failed").mkdir(exist_ok=True)
            os.replace(q, work / "failed" / q.name)
            what = "failed"
        else:                                            # the first failed hour: reset (owner, 2026-10-07): the
            t["status"] = "retry"                        # runner exits, Docker restarts the container with a
            what = "reset"                               # fresh OpenCode, and the same topic runs again
        if st["fails_in_row"] >= LIMIT_AFTER:
            st["limited_until"] = (now + COOLDOWN).strftime("%Y-%m-%dT%H:%M:%SZ")
            st["fails_in_row"] = 0
            log.warning("harvester: %d topics in a row failed: the free limit? waiting until %s",
                        LIMIT_AFTER, st["limited_until"])
    _write_state(work, st)
    _git_commit(work, f"{tid}: {what}")
    return what


def run_forever(work: Path, opencode: str = "opencode") -> None:
    work = Path(work)
    for d in ("queue", "results", "tools"):
        (work / d).mkdir(parents=True, exist_ok=True)
    log.info("harvester started in %s", work)
    while True:
        try:
            what = step(work, opencode)
        except Exception as e:                           # noqa: BLE001  keep going; the next step tries again
            log.exception("harvester step: %s", e)
            what = "error"
        if what == "reset":
            log.warning("harvester: a topic failed its first hour: the container restarts and tries it again")
            raise SystemExit(3)                          # restart: unless-stopped brings it back fresh
        if what in ("idle", "paused", "limited", "error"):
            time.sleep(IDLE_S)


# ---------------- the Lab's half ----------------

def load_topics(root: Path) -> list[dict]:
    import yaml
    p = Path(root) / "research" / "topics.yaml"
    if not p.exists():
        return []
    doc = yaml.safe_load(p.read_text(encoding="utf-8")) or {}
    out = []
    for t in doc.get("topics") or []:
        if isinstance(t, dict) and ID_RE.match(str(t.get("id", ""))) and t.get("topic"):
            out.append(t)
        else:
            log.warning("research/topics.yaml: skipped a topic without a valid id/topic: %s", t)
    return out


def searches(t: dict) -> int:
    """The topic's search budget: the Manager's estimate (`searches:`), DEFAULT_SEARCHES without one, 1..MAX."""
    try:
        n = int(t.get("searches") or DEFAULT_SEARCHES)
    except (TypeError, ValueError):
        n = DEFAULT_SEARCHES
    return max(1, min(MAX_SEARCHES, n))


ORDER = re.compile(r"^<!-- order: (\d+) -->")


def _order(p: Path) -> int:
    """The topic's place in the Manager's list (written by sync); a file without one goes after the rest."""
    try:
        m = ORDER.match(p.read_text(encoding="utf-8"))
    except OSError:
        m = None
    return int(m[1]) if m else 10**6


def _topic_md(t: dict, order: int | None = None) -> str:
    lines = ([f"<!-- order: {order} -->"] if order is not None else []) + [f"# {t['id']}", "", f"**Topic:** {str(t['topic']).strip()}",
             f"**Search budget:** about {searches(t)} web searches or page reads; stop near it, unless a lead is promising: then dig deeper, past the budget if the search is going great"]
    for k in ("focus", "skip", "where"):
        if t.get(k):
            lines.append(f"**{k.capitalize()}:** {str(t[k]).strip()}")
    return "\n".join(lines) + "\n"


def _symbols(root: Path) -> list[str]:
    """control/symbols.yaml's active symbols (the 7 we started with when it can't be read)."""
    try:
        from ..symbols import active_symbols
        return sorted(active_symbols(Path(root)))      # sorted: the brief stays byte-identical between syncs
    except Exception:                                    # noqa: BLE001  the brief is written anyway
        return ["XAUUSD", "NAS100", "EURUSD", "GBPUSD", "USDJPY", "BTCUSD", "XTIUSD"]


def _known_md(root: Path) -> str:
    """What we already have or dropped: the agents skip it (names only, nothing private)."""
    root = Path(root)
    fam = sorted(d.name for d in (root / "strategies").iterdir() if d.is_dir() and not d.name.startswith("_")
                 and d.name != "archive") if (root / "strategies").is_dir() else []
    arch = sorted(d.name for d in (root / "strategies" / "archive").iterdir() if d.is_dir()) \
        if (root / "strategies" / "archive").is_dir() else []
    forms = sorted(p.stem for p in (root / "formations").glob("*.yaml"))
    farch = sorted(p.stem for p in (root / "formations" / "archive").glob("*.yaml"))
    titles = []
    for name in ("leads.jsonl", "dropped.jsonl"):
        p = root / "research" / name
        for line in (p.read_text(encoding="utf-8").splitlines() if p.exists() else []):
            try:
                titles.append(json.loads(line).get("title", ""))
            except ValueError:
                pass
    out = ["# What TradeLab already has (skip these unless you bring new evidence)", "",
           f"Our symbols: {' '.join(_symbols(root))} (CFDs: spread, commission, slippage, swaps).", "",
           "## Strategies we test now", ", ".join(fam), "", "## Strategies that failed (archived)", ", ".join(arch), "",
           "## Formations we test now", ", ".join(forms), "", "## Formations that failed (archived)", ", ".join(farch), "",
           "## Leads already seen or dropped"] + [f"- {t}" for t in titles if t]
    return "\n".join(out) + "\n"


def _brief_files(root: Path) -> dict[str, str]:
    """WebHarvester/brief/: what the agents may see of TradeLab, as copies (the free models' providers may train
    on what they read, owner 2026-10-06). Exactly: research/brief/* (the format and generic examples), the failed
    list, our cost table and the engine's vocabulary. Never the compendium, under_test, strategies or results."""
    root = Path(root)
    out = {p.name: p.read_text(encoding="utf-8") for p in sorted((root / "research" / "brief").glob("*"))
           if p.is_file() and p.name != "README.md"}
    failed = root / "knowledge" / "failed.md"
    if failed.exists():
        out["failed.md"] = failed.read_text(encoding="utf-8")
    try:
        import yaml
        costs = (yaml.safe_load((root / "config" / "costs.yaml").read_text(encoding="utf-8")) or {}).get("symbols") or {}
        syms = _symbols(root)
        def n(x):
            return format(float(x), "f").rstrip("0").rstrip(".") if isinstance(x, (int, float)) else "?"
        rows = [f"| {s} | {n(c.get('spread'))} | {n(c.get('commission'))} | {n(c.get('slippage'))} | "
                f"{n((c.get('swap') or {}).get('long'))} / {n((c.get('swap') or {}).get('short'))} |"
                for s, c in costs.items() if s in syms]
        out["costs.md"] = "\n".join([
            "# Our costs per trade (CFDs), in price units of each symbol", "",
            "A trade pays the spread and the commission (round trip) once, slippage on every market or stop fill, "
            "and the swap for every night held (three nights on Wednesday for FX and gold, Friday for NAS100 and oil). "
            "An edge smaller than about 4 x (spread + commission + slippage) per trade rarely survives.", "",
            "| symbol | spread | commission | slippage | swap a night, long / short |", "|---|---|---|---|---|", *rows]) + "\n"
    except (OSError, ValueError, AttributeError):
        pass
    try:
        from ..strategy.expr import FUNCS
        from ..strategy.indicators import LIBRARY
        out["vocabulary.md"] = "\n".join([
            "# What TradeLab's strategy engine can express", "",
            "A draft strategy or formation (format.md) may use only these. Anything else needs new code: write it "
            "as rules in words instead, and say what is missing.", "",
            "**Indicators** (`name: {fn: <fn>, <args>}`, outputs as `name.<output>`; `tf: H4` reads a higher timeframe):", "",
            *[f"- `{k}` → {', '.join(v[1])}" for k, v in LIBRARY.items()], "",
            "**Functions in conditions:** " + ", ".join(f"`{f}`" for f in FUNCS), "",
            "**Bars:** `open high low close` (bid), `x[1]` = one bar back, `x@H4` = the H4 value. Timeframes M1 to H4 trade; "
            "D1 is context. Sessions in any timezone (`session.timezone`)."]) + "\n"
    except ImportError:
        pass
    return out


def write_brief(root: Path, work: Path) -> None:
    """Refresh WebHarvester/brief/ (only changed files are written; files no longer listed are removed)."""
    d = Path(work) / BRIEF
    d.mkdir(exist_ok=True)
    files = _brief_files(root)
    for name, text in files.items():
        _write_if_changed(d / name, text)
    for p in d.iterdir():
        if p.is_file() and p.name not in files:
            p.unlink()


DRAFT = re.compile(r"```ya?ml[^\n]*\n\s*#\s*((?:formations/[a-z0-9_]+\.yaml)|(?:strategies/[a-z0-9_]+/v\d+\.tsf\.yaml))"
                   r"[^\n]*\n(.*?)```", re.S)


def _check_formation(doc, root: Path) -> list[str]:
    from ..formations.spec import detect_doc, horizon
    from ..strategy.validate import validate_file
    import tempfile
    import yaml
    if not isinstance(doc, dict):
        return ["not a YAML mapping"]
    miss = [k for k in ("id", "name", "description", "market", "detect", "claim") if not doc.get(k)]
    if miss:
        return [f"missing {', '.join(miss)}"]
    claim = doc["claim"] if isinstance(doc["claim"], dict) else {}
    errs = []
    if claim.get("direction") not in ("with", "against"):
        errs.append("claim.direction must be with or against")
    if not isinstance(claim.get("move_atr"), (int, float)):
        errs.append("claim.move_atr must be a number")
    if horizon(doc) == (None, None):
        errs.append("claim needs horizon_bars or horizon")
    if errs:
        return errs
    with tempfile.TemporaryDirectory() as tmp:
        p = Path(tmp) / "formation.tsf.yaml"
        p.write_text(yaml.safe_dump(detect_doc(doc), sort_keys=False), encoding="utf-8")
        return [str(i) for i in validate_file(p, root=root).errors]


def check_drafts(text: str, root: Path) -> str:
    """The draft check section: every `# formations/<id>.yaml` or `# strategies/<family>/vN.tsf.yaml` block in a
    result, compiled by our own validator (a formation as the Formationer runs it). '' when there are none."""
    from ..strategy.validate import validate_file
    import tempfile
    import yaml
    lines = []
    for target, body in DRAFT.findall(text):
        try:
            doc = yaml.safe_load(body)
            if target.startswith("formations/"):
                errs = _check_formation(doc, root)
            else:
                with tempfile.TemporaryDirectory() as tmp:
                    p = Path(tmp) / target
                    p.parent.mkdir(parents=True)
                    p.write_text(body, encoding="utf-8")
                    errs = [str(i) for i in validate_file(p, root=root).errors]
        except Exception as e:                           # noqa: BLE001  a broken draft is the answer, not a crash
            errs = [f"{type(e).__name__}: {e}"]
        lines.append(f"- `{target}`: " + ("valid (compiles): review it against the item's Rules" if not errs else
                                         f"{len(errs)} error(s): " + "; ".join(e.strip() for e in errs[:3])))
    if not lines:
        return ""
    return "\n".join([DRAFT_HEAD, "", "Python ran `tradelab validate` on each draft block (a formation as the "
                      "Formationer compiles it). Valid = it compiles, not that it codes the item's claim: the "
                      "Manager checks that (MANAGER.md task 4).", "", *lines]) + "\n"


# ---------------- the idle topic (owner, 2026-10-07) ----------------
# With nothing waiting in the queue and no agent running, the Lab queues the one idle topic as `explore-<time>`,
# at most every EXPLORE_EVERY, so the agents never idle; the agent chooses the direction and the sources itself.
# Its result is reviewed like any (research/inbox/free/).
EXPLORE_EVERY = timedelta(minutes=10)
EXPLORE_SEARCHES = 15
IDLE_TOPIC = ("Search for the strategies we haven't tested yet: search in a random direction, search random "
              "sources. Skip everything in known.md and brief/failed.md.")


def _explore(root: Path, work: Path, st: dict, ledger: dict, now: datetime | None = None) -> str | None:
    """Queue the idle topic when nothing waits and no agent runs (at most every EXPLORE_EVERY); its id or None."""
    now = now or datetime.now(UTC)
    if any((work / "queue").glob("*.md")) or st.get("running") or paused(work):
        return None
    until = st.get("limited_until")
    if until and datetime.fromisoformat(until.replace("Z", "+00:00")) > now:
        return None
    last = max((v.get("at", "") for k, v in ledger.items() if k.startswith("explore-")), default="")
    if last and now - datetime.fromisoformat(last.replace("Z", "+00:00")) < EXPLORE_EVERY:
        return None
    tid = f"explore-{now:%Y%m%d-%H%M}"
    (work / "queue" / f"{tid}.md").write_text(_topic_md({"id": tid, "searches": EXPLORE_SEARCHES, "topic": IDLE_TOPIC}),
                                              encoding="utf-8")
    ledger[tid] = {"status": "queued", "at": now_iso()}
    return tid


ITEM = re.compile(r"^##\s*\d+\s*·\s*([A-Za-z-]+)\s*·\s*(.+?)\s*$")


def digest(text: str) -> dict:
    """A result's gist for the panel: where it searched and its items ({kind, title}), from the fixed form the
    agents write (researcher.md: '## n · KIND · title')."""
    searched = next((ln.strip() for ln in text.splitlines() if ln.startswith("Searched:")), None)
    items = []
    for ln in text.splitlines():
        m = ITEM.match(ln)
        if m:
            items.append({"kind": m[1].upper(), "title": m[2][:160]})
    return {"searched": searched[:400] if searched else None, "items": items}


def _write_if_changed(p: Path, text: str) -> None:
    if not p.exists() or p.read_text(encoding="utf-8") != text:
        p.write_text(text, encoding="utf-8")


def sync(root: Path, work: Path | None = None, data: Path | None = None, paused: str | None = None) -> dict:
    """Topics -> queue, results -> research/inbox/free/, known.md, results/HARVESTER.md, and the `paused` flag
    (`paused` = why research is asleep; None removes it). Returns a summary."""
    root = Path(root)
    work = Path(work) if work else harvester_dir(root)
    if not (work / "researcher.md").exists():
        return {"ok": False, "why": f"no WebHarvester repo at {work}"}
    flag = work / PAUSED
    if paused and not flag.exists():
        flag.write_text(f"{now_iso()} {paused}\n", encoding="utf-8")
    elif not paused:
        flag.unlink(missing_ok=True)
    for d in ("queue", "results", "tools"):
        (work / d).mkdir(exist_ok=True)
    ledger_p = Path(data or root / "data") / "research" / "harvester.json"
    ledger = {}
    if ledger_p.exists():
        try:
            ledger = json.loads(ledger_p.read_text(encoding="utf-8"))
        except ValueError:
            ledger = {}
    inbox = root / "research" / "inbox" / "free"
    collected = []
    st = read_state(work)
    for r in sorted((work / "results").glob("*.md")):
        tid = r.stem
        if r.stat().st_size < MIN_RESULT_BYTES or time.time() - r.stat().st_mtime < 30 or st.get("running") == tid:
            continue                                     # still being written, or its agent still runs
        inbox.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(r, inbox / f"{tid}.md")
        try:
            drafts = check_drafts(r.read_text(encoding="utf-8", errors="replace"), root)
        except Exception as e:                           # noqa: BLE001  the result arrives anyway
            drafts = ""
            log.warning("harvester: draft check of %s failed: %s", tid, e)
        if drafts:
            p = inbox / f"{tid}.md"
            p.write_text(p.read_text(encoding="utf-8", errors="replace").rstrip() + "\n\n" + drafts, encoding="utf-8")
        s = (st.get("topics") or {}).get(tid, {})
        ledger[tid] = {"status": "collected", "at": now_iso(), **digest(r.read_text(encoding="utf-8", errors="replace")),
                       **{k: s[k] for k in ("searches", "budget", "model") if s.get(k) is not None}}
        r.unlink()
        collected.append(tid)
    queued = []
    topics = load_topics(root)
    for pos, t in enumerate(topics, 1):
        tid = t["id"]
        state = (st.get("topics") or {}).get(tid, {}).get("status")
        q = work / "queue" / f"{tid}.md"
        if state in ("done", "failed"):
            continue
        if q.exists():                                   # waiting: its place in the list may have changed
            if st.get("running") != tid:                 # (never touch the one an agent is working on)
                _write_if_changed(q, _topic_md(t, pos))
            continue
        if tid in ledger:
            continue
        q.write_text(_topic_md(t, pos), encoding="utf-8")
        ledger[tid] = {"status": "queued", "at": now_iso()}
        queued.append(tid)
    explored = _explore(root, work, st, ledger)
    if explored:
        queued.append(explored)
    _write_if_changed(work / "known.md", _known_md(root))
    write_brief(root, work)
    ledger_p.parent.mkdir(parents=True, exist_ok=True)
    ledger_p.write_text(json.dumps(ledger, indent=1), encoding="utf-8")
    _write_if_changed(root / "results" / "HARVESTER.md", report(topics, ledger, st))
    snap = {"at": now_iso(), "running": st.get("running"), "started": st.get("started"),
            "limited_until": st.get("limited_until"), "paused": paused or None,
            "waiting": sorted(p.stem for p in (work / "queue").glob("*.md")),
            "topics": {k: {x: v[x] for x in ("status", "tries", "searches", "budget", "last", "model") if x in v}
                       for k, v in (st.get("topics") or {}).items()}}
    _write_if_changed(ledger_p.with_name("harvester_status.json"), json.dumps(snap, indent=1))
    return {"ok": True, "collected": collected, "queued": queued}


def report(topics: list[dict], ledger: dict, st: dict) -> str:
    agent = "idle"
    if st.get("running"):
        agent = f"running `{st['running']}` since {st.get('started', '?')}"
    elif st.get("limited_until"):
        agent = f"free limit hit: waiting until {st['limited_until']}"
    rows = []
    explores = sorted(k for k in ledger if k.startswith("explore-"))[-5:]          # the latest explorations
    for t in topics + [{"id": k} for k in explores]:
        tid = t["id"]
        s = (st.get("topics") or {}).get(tid, {})
        l = ledger.get(tid, {})
        if l.get("status") == "collected":
            what = f"result in research/inbox/free/{tid}.md ({l['at'][:10]})"
            if s.get("searches") is not None:
                what += f" · {s['searches']} searches" + (f" of about {s['budget']}" if s.get("budget") else "")
        elif s.get("status") == "failed":
            what = f"failed ({s.get('tries')} tries): give it a new id to run it again"
        elif st.get("running") == tid:
            what = "running"
        else:
            what = "queued" + (f" (retry {s['tries']})" if s.get("tries") else "")
        rows.append(f"| `{tid}` | {what} |")
    return "\n".join([
        "# HARVESTER: the free research agents", "",
        "The Lab runs one free agent at a time over research/topics.yaml (docs/FREE_RESEARCH.md). "
        "Results land in research/inbox/free/ for the Manager to review.", "",
        f"**Agent:** {agent}", "",
        "| topic | state |", "|---|---|", *(rows or ["| - | no topics in research/topics.yaml |"]), ""])


if __name__ == "__main__":                              # the harvester service: python -m tradelab.research.harvester /work
    import sys
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    run_forever(Path(sys.argv[1] if len(sys.argv) > 1 else "/work"))
