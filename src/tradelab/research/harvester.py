"""The WebHarvester: free research agents the Lab runs by itself (docs/FREE_RESEARCH.md).

The agents live in their own repo, WebHarvester (next to TradeLab on the PC; /harvester in the Lab's
containers, /work in the agents' own): researcher.md (their instructions), tools/ (for them to use),
queue/<id>.md (a topic), results/<id>.md (their answer), state.json (the runner's state).
Two halves:

- run_forever(work)    the `harvester` service. It sees only the WebHarvester repo, never TradeLab, .env or
                        data/. One agent at a time: the first topic in queue/ (the Manager's order in
                        topics.yaml, a retried one behind the rest) -> `opencode run` with a free
                        model, told to read researcher.md and write results/<id>.md. A model that brings no file:
                        the next free model. A topic no model answers: a failure (MAX_TRIES -> failed). Two
                        topics failing in a row = the free limit: it waits COOLDOWN, then goes on. While the
                        file `paused` exists (research asleep, owner 2026-10-06) it starts no agent and stops a
                        running one; that topic stays first in the queue, nothing counted. Stdlib only.
- sync(root, work)     the Lab's half (the research worker, every tick): the Manager's research/topics.yaml ->
                        queue/<id>.md for each topic not yet run; results/<id>.md -> research/inbox/free/<id>.md,
                        then deleted from WebHarvester; known.md (what we have, so the agents skip it);
                        results/HARVESTER.md (the state); the `paused` flag while research is asleep. The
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
RUN_TIMEOUT_S = 20 * 60          # one agent run
COOLDOWN = timedelta(hours=2)    # after the free limit
MAX_TRIES = 2                    # rounds of every model before a topic counts as failed
LIMIT_AFTER = 2                  # topics failing in a row = the limit
IDLE_S = 60                      # an empty queue is looked at again after this
MIN_RESULT_BYTES = 200
DEFAULT_SEARCHES = 10            # a topic without `searches:` is a medium one (small 1-3 the Manager does itself)
MAX_SEARCHES = 50
PREFERRED = ("opencode/nemotron-3-ultra-free", "opencode/mimo-v2.6-flash-free")
ID_RE = re.compile(r"^[a-z0-9][a-z0-9-]{1,79}$")
PAUSED = "paused"                # the flag file: research is asleep, no agent runs
POLL_S = 5                       # a running agent looks for the flag this often

PROMPT = ("Read researcher.md in this folder and follow it exactly. Also read known.md (what we already have). "
          "Your topic is in queue/{id}.md. Write your result to results/{id}.md (that exact name), then stop.")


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
    try:
        out = subprocess.run([opencode, "models"], capture_output=True, text=True, timeout=120).stdout
    except (OSError, subprocess.TimeoutExpired):
        out = ""
    found = [m.strip() for m in out.splitlines() if m.strip().startswith("opencode/") and m.strip().endswith("-free")]
    return [m for m in PREFERRED if m in found] + [m for m in found if m not in PREFERRED] or list(PREFERRED)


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
              timeout_s: int = RUN_TIMEOUT_S) -> tuple[str | None, int]:
    """Try each model until results/<tid>.md appears. Returns (the model that answered or None, the searches
    used over every attempt). Raises Paused when research went to sleep meanwhile."""
    out = work / "results" / f"{tid}.md"
    used = 0
    for m in models:
        if paused(work):
            raise Paused()
        try:
            text = _agent([opencode, "run", "-m", m, PROMPT.format(id=tid)], work, timeout_s)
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
    """One topic, or nothing. Returns what happened: idle | paused | limited | done | failed | retry."""
    now = now or datetime.now(UTC)
    if paused(work):
        return "paused"
    st = read_state(work)
    topics = st.setdefault("topics", {})
    until = st.get("limited_until")
    if until and datetime.fromisoformat(until.replace("Z", "+00:00")) > now:
        return "limited"
    queue = sorted((work / "queue").glob("*.md"), key=lambda p: (topics.get(p.stem, {}).get("tries", 0), _order(p),
                                                                  p.stat().st_mtime, p.name))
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
        else:
            t["status"] = "retry"
            os.utime(q)                                  # to the back of the queue
            what = "retry"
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
           "Our symbols: XAUUSD NAS100 EURUSD GBPUSD USDJPY BTCUSD XTIUSD (CFDs: spread, commission, slippage, swaps).", "",
           "## Strategies we test now", ", ".join(fam), "", "## Strategies that failed (archived)", ", ".join(arch), "",
           "## Formations we test now", ", ".join(forms), "", "## Formations that failed (archived)", ", ".join(farch), "",
           "## Leads already seen or dropped"] + [f"- {t}" for t in titles if t]
    return "\n".join(out) + "\n"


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
        if r.stat().st_size < MIN_RESULT_BYTES or time.time() - r.stat().st_mtime < 30:
            continue                                     # still being written
        inbox.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(r, inbox / f"{tid}.md")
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
    _write_if_changed(work / "known.md", _known_md(root))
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
    for t in topics:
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
