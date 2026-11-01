"""The WebHarvester: free research agents the Lab runs by itself (docs/FREE_RESEARCH.md).

The agents live in their own repo, WebHarvester (next to TradeLab on the PC; /harvester in the Lab's
containers, /work in the agents' own): researcher.md (their instructions), tools/ (for them to use),
queue/<id>.md (a topic), results/<id>.md (their answer), state.json (the runner's state).
Two halves:

- run_forever(work)    the `harvester` service. It sees only the WebHarvester repo, never TradeLab, .env or
                        data/. One agent at a time: the first topic in queue/ (the Executor's order in
                        topics.yaml, a retried one behind the rest) -> `opencode run` with a free
                        model (Big Pickle only, owner 2026-10-07), told to read researcher.md and write
                        results/<id>.md, for at most attempt_limit() (60 min, then 90 min). No result: the topic is tried again
                        in the same process after a backoff (BACKOFF_S) while the next topic runs; the third failure -> failed
                        (skipped, back after 24 h); no single failure ends the process. Every failed attempt is a line in
                        failures.jsonl with its reason. Two
                        topics failing in a row = the free limit: it waits COOLDOWN, then goes on. While the
                        file `paused` exists (research asleep, owner 2026-10-06) it starts no agent and stops a
                        running one; that topic stays first in the queue, nothing counted. Stdlib only.
- sync(root, work)     the Lab's half (the research worker, every tick): the Executor's research/topics.yaml ->
                        queue/<id>.md for each topic not yet run; results/<id>.md -> research/inbox/free/<id>.md,
                        then deleted from WebHarvester; brief/ (the only TradeLab files the agents see, three of
                        them since T-67: how.md the format, vocabulary and examples; known.md what to skip, with
                        their failed drafts and the sources already used; costs.md; never the compendium, worked.md, strategies
                        that work or results); the result's draft files and blocks imported into the library
                        (research/intake.py, T-64: the Lab tests them itself; a `## TradeLab import` section under
                        the result); results/HARVESTER.md (the state, the latest imports); the `paused` flag while
                        research is asleep; the daily news topic (`news-<day>`, research/news/, for the
                        Researcher). The Executor reviews the inbox as before, an imported draft once it
                        survives. For the panel's WebHarvester page it also writes data/research/harvester_status.json
                        (the runner's state, TradeLab's side) and keeps each result's items and sources in
                        data/research/harvester.json, so they stay after the inbox is reviewed.
"""
from __future__ import annotations

import json
import logging
import os
import re
import shutil
import subprocess
import tempfile
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path

log = logging.getLogger("tradelab.harvester")
UTC = timezone.utc
RUN_TIMEOUT_S = 90 * 60          # the longest one agent run may go (one model, so one run is the whole attempt): the attempt's own
                                 # limit below is what cuts it, and no attempt is longer than this
STALL_S = 15 * 60                # an agent with 0 searches or page reads this long is stuck (owner, 2026-10-24): killed, "stalled"
ATTEMPT_LIMITS_S = (60 * 60, 90 * 60)  # one attempt at a topic, by attempt number: the first 60 min, the second 90 min
                                 # (owner, 2026-10-22), then failed (owner, 2026-10-07: a topic stuck for 12 h cycling through
                                 # the free models was a bug); no result -> retried in process after a backoff


def attempt_limit(tries: int) -> int:
    """The seconds one attempt at a topic may take, given the failed attempts it already had."""
    return ATTEMPT_LIMITS_S[min(tries, len(ATTEMPT_LIMITS_S) - 1)]
COOLDOWN = timedelta(minutes=10) # the wait after the free limit (named by OpenCode, or two failures in a row): owner,
                                 # 2026-10-20: 10 min flat, retry as often as the limit lets us (was 1 h)
MAX_TRIES = 3                    # failed attempts before a topic counts as failed (out to failed/, back after RETRY_FAILED_AFTER)
BACKOFF_S = (10 * 60, 30 * 60)   # the wait before a failed topic's next attempt, by failures so far (other topics run meanwhile)
HARD_EXIT_AFTER = timedelta(hours=12)   # every topic failing this long, with HARD_EXIT_FAILS failed topic attempts: the one hard exit
HARD_EXIT_FAILS = 6
FAILURES = "failures.jsonl"      # WebHarvester/failures.jsonl: one line per failed attempt (why, which model, how long)
FAILURES_SHOWN = 10              # the last failures kept in state.json for the status
LIMIT_AFTER = 2                  # topics failing in a row = the limit (the fallback for a failure with no known text)
RETRY_FAILED_AFTER = timedelta(hours=24)  # a failed topic runs again this long after it failed, each time it fails (owner, 2026-10-27)
QUOTA_RE = re.compile(r"rate.?limit|\b429\b|quota|usage limit|too many requests|(free|daily|monthly) (usage|tier|limit)"
                      r"|limit (reached|exceeded)|api key has expired", re.I)
IDLE_S = 60                      # an empty queue is looked at again after this
MIN_RESULT_BYTES = 200
DEFAULT_SEARCHES = 10            # a topic without `searches:` is a medium one (small 1-3 the Executor does itself)
MAX_SEARCHES = 50
MODEL = "opencode/big-pickle"    # the one model the agents use (owner, 2026-10-07: "use Big Pickle only")
ID_RE = re.compile(r"^[a-z0-9][a-z0-9-]{1,79}$")
PAUSED = "paused"                # the flag file: research is asleep, no agent runs
POLL_S = 5                       # a running agent looks for the flag this often

PROMPT = ("Read researcher.md in this folder and follow it exactly. Before searching read brief/known.md (what TradeLab "
          "has, what failed, how your earlier drafts did, the sources already used) and brief/how.md (the result "
          "format, the draft files, our engine's vocabulary); brief/costs.md has our costs. Your topic is in "
          "queue/{id}.md. Write your result to results/{id}.md (that exact name) and each draft file as brief/how.md "
          "says, check them with tools/check_draft.py, then stop.")
BRIEF = "brief"                  # WebHarvester/brief/: copies the Lab writes, the only TradeLab files the agents see
DRAFT_HEAD = "## TradeLab draft check"
CONVERT = "convert-"             # research/convert.py's results: an older report's items as draft files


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

FALLBACK_MAX = 2                 # free models tried after Big Pickle when it is silent (T-216, 2026-10-28)
SILENT_ROTATE = 2                # topics in a row that ended with 0 searches: the next model goes first


def discover_free(opencode: str = "opencode") -> list[str]:
    """The free models `opencode models` lists (`opencode/<name>-free`), never a name guessed. [] when it can't say."""
    try:
        p = subprocess.run([opencode, "models"], stdin=subprocess.DEVNULL, capture_output=True, text=True,
                           encoding="utf-8", errors="replace", timeout=60)
    except (OSError, subprocess.SubprocessError):
        return []
    names = [ANSI.sub("", ln).strip() for ln in (p.stdout or "").splitlines()]
    return [n for n in names if re.fullmatch(r"opencode/[\w.-]+-free", n) and n != MODEL][:FALLBACK_MAX]


def free_models(opencode: str = "opencode", silent: int = 0) -> list[str]:
    """The models to try, in order: Big Pickle, then the free ones OpenCode lists (T-216: Big Pickle went silent
    2026-10-28 and every topic stalled 15 min). `silent` = topics in a row with 0 searches: each SILENT_ROTATE of
    them moves the next model to the front, so a model that answers is not behind a silent one for every topic."""
    models = [MODEL] + discover_free(opencode)
    k = (silent // SILENT_ROTATE) % len(models)
    return models[k:] + models[:k]


SEARCH_LINE = re.compile(r"web ?search|web ?fetch", re.I)      # OpenCode prints one line per search / page read


def count_searches(output: str) -> int:
    """Web searches and page reads in an `opencode run` output (failed ones count too: they were tried)."""
    return sum(1 for ln in output.splitlines() if SEARCH_LINE.search(ln) and not ln.lstrip().startswith("Error"))


LIVE = "live.json"               # WebHarvester/live.json: how the running agent is doing, one sentence (the panel)
ANSI = re.compile(r"\x1b\[[0-9;]*[A-Za-z]")
TOOL_LINE = re.compile(r"^[^A-Za-z0-9]*(websearch|webfetch|read|write|edit|patch|bash|glob|grep|list)\b\s*(.*)$", re.I)


def progress_line(output: str) -> str:
    """One sentence on how an agent's run is going, read from its output so far (owner, 2026-10-09: "how it is
    going, not that it is going"): its searches and page reads, the files it wrote, refused actions, its latest
    step. Tolerant of OpenCode's format: an unknown line shows as the latest step."""
    lines = [x for x in (ANSI.sub("", ln).strip() for ln in output.splitlines()) if x]
    written, refused, last = [], 0, None
    for ln in lines:
        m = TOOL_LINE.match(ln)
        if not m:
            continue
        last = ln
        if ln.startswith(("✗", "×")) or "rejected" in ln or ln.endswith("failed"):
            refused += 1
        elif m[1].lower() in ("write", "edit", "patch") and m[2]:
            f = m[2].split()[0]
            written += [] if f in written else [f]
    now = re.sub(r"^[^A-Za-z0-9]+", "", last or (lines[-1] if lines else "starting up")) or "working"
    files = (f"{len(written)} file(s) written ({', '.join(Path(f).name for f in written[-3:])})" if written
             else "no file written yet")
    return (f"{count_searches(output)} searches or page reads, {files}"
            + (f", {refused} refused action(s)" if refused else "") + f"; latest: {now[:140]}")


def _write_live(work: Path, line: str | None) -> None:
    p = Path(work) / LIVE
    if line is None:
        p.unlink(missing_ok=True)
        return
    tmp = p.with_suffix(".tmp")
    tmp.write_text(json.dumps({"at": now_iso(), "line": line}), encoding="utf-8")
    os.replace(tmp, p)


def read_live(work: Path) -> str | None:
    try:
        return json.loads((Path(work) / LIVE).read_text(encoding="utf-8")).get("line")
    except (OSError, ValueError, AttributeError):
        return None


class Paused(Exception):
    """Research went to sleep while an agent ran: it was stopped, the topic waits."""


def paused(work: Path) -> bool:
    return (Path(work) / PAUSED).exists()


class Stalled(Exception):
    """The agent made no web search or page read in STALL_S (its container may need a restart)."""


def _agent(cmd: list[str], work: Path, timeout_s: int, info: dict | None = None) -> str:
    """One `opencode run`: its output (the exit code into `info["exit"]`); stopped (Paused) when the `paused` flag
    appears, TimeoutExpired past timeout_s, Stalled when it has searched nothing in STALL_S. Meanwhile live.json says how it is going (progress_line), for the panel."""
    _write_live(work, "starting up")
    with tempfile.TemporaryFile("w+", encoding="utf-8", errors="replace") as out:
        p = subprocess.Popen(cmd, cwd=work, stdin=subprocess.DEVNULL, stdout=out, stderr=subprocess.STDOUT)
        #                     stdin closed: an open one makes `opencode run` wait for it forever (2026-10-09)
        start = time.monotonic()
        end, seen = start + timeout_s, None
        while True:
            try:
                p.wait(timeout=POLL_S)
                if info is not None:
                    info["exit"] = p.returncode
                out.seek(0)
                return out.read()
            except subprocess.TimeoutExpired:
                out.seek(0)
                text = out.read()
                line = progress_line(text)
                if line != seen:
                    _write_live(work, line)
                    seen = line
                stalled = time.monotonic() - start > STALL_S and count_searches(text) == 0
                if paused(work) or stalled or time.monotonic() > end:
                    p.kill()
                    p.wait()
                    if paused(work):
                        raise Paused() from None
                    if stalled:
                        if info is not None:
                            info["text"] = text
                        raise Stalled() from None
                    raise


def quota_hit(text: str) -> tuple[str, timedelta] | None:
    """The free limit named by OpenCode itself (T-179): (the message line, how long to wait) when an attempt's output
    says the quota, a rate limit or an expired key stopped it, else None. The wait is always COOLDOWN (owner,
    2026-10-20: try again every 10 min, whatever reset time the message gives)."""
    for line in text.splitlines():
        if QUOTA_RE.search(line):
            clean = re.sub(r"\x1b\[[0-9;]*m", "", line).strip()[:160]
            return clean, COOLDOWN
    return None


def _attempt(m: str, t0: str, secs: float, reason: str, used: int, text: str, exit_code: int | None) -> dict:
    """One attempt's record (T-198): why it failed (see classify), for the status file and failures.jsonl."""
    lines = [re.sub(r"\x1b\[[0-9;]*m", "", l) for l in text.strip().splitlines()[-20:]]
    return {"model": m, "start": t0, "secs": round(secs), "exit": exit_code, "reason": classify(reason, text),
            "searches": used, "tail": " | ".join(lines)[-ATTEMPT_TAIL:]}


AUTH_RE = re.compile(r"\b401\b|\b403\b|unauthori[sz]ed|forbidden|invalid.{0,12}(api )?key|not logged in|authenticat", re.I)
PROVIDER_RE = re.compile(r"\b5\d\d\b|overloaded|unavailable|bad gateway|timed? ?out|connection|ECONN|ENOTFOUND|"
                         r"model .{0,30}not found|provider|^\s*error\b", re.I | re.M)
REASON_WORDS = {"stalled": f"stalled, no web search in {STALL_S // 60} min", "timeout": "timed out",
                "free_limit": "free limit hit", "auth": "login or key refused",
                "provider_error": "the model service returned an error", "empty": "the model gave no output",
                "no_answer": "it talked but wrote no result", "exception": "the harvester itself raised an error"}


def classify(reason: str, text: str) -> str:
    """The reason code of a failed attempt: timeout | stalled | free_limit | auth | provider_error | empty | no_answer |
    exception. A run that ended on its own with no result is looked at: no output (empty), a login error (auth), a
    provider or network error (provider_error), else it talked but wrote no result (no_answer)."""
    if reason != "no_answer":
        return reason
    clean = ANSI.sub("", text).strip()
    body = [l for l in clean.splitlines() if l.strip() and not l.strip().startswith(">")]
    if not body:
        return "empty"
    if AUTH_RE.search(clean):
        return "auth"
    if PROVIDER_RE.search(clean):
        return "provider_error"
    return "no_answer"


def record_failures(work: Path, tid: str, attempt_no: int, tried: list, st: dict) -> None:
    """Every failed attempt of a topic run: a line each in failures.jsonl, the counts per reason and the last
    FAILURES_SHOWN in state.json (`failure_counts`, `last_failures`), and a plain-words log line with the reason."""
    if not tried:
        return
    rows = []
    for a in tried:
        rows.append({"at": a.get("start") or now_iso(), "topic": tid, "attempt": attempt_no, "model": a["model"],
                     "reason": a["reason"], "error": (a.get("tail") or "")[-300:], "secs": a["secs"],
                     "searches": a["searches"], "exit": a.get("exit")})
        log.warning("harvester: %s attempt %d on %s failed: %s (%s; %d s, %d searches)", tid, attempt_no, a["model"],
                    REASON_WORDS.get(a["reason"], a["reason"]), (a.get("tail") or "")[-120:], a["secs"], a["searches"])
    counts = st.setdefault("failure_counts", {})
    for r in rows:
        counts[r["reason"]] = counts.get(r["reason"], 0) + 1
    st["last_failures"] = (st.get("last_failures", []) + rows)[-FAILURES_SHOWN:]
    try:
        f = Path(work) / FAILURES
        with f.open("a", encoding="utf-8") as fh:
            fh.write("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows))
        if f.stat().st_size > 1_000_000:                  # keep the file small: the last 1000 lines
            f.write_text("".join(f.read_text(encoding="utf-8").splitlines(True)[-1000:]), encoding="utf-8")
    except OSError as e:
        log.warning("harvester: cannot write %s: %s", FAILURES, e)


def failures(work: Path, n: int = 20) -> str:
    """Recent failed attempts and the count per reason (`tradelab research harvester failures`)."""
    rows = []
    try:
        for ln in (Path(work) / FAILURES).read_text(encoding="utf-8").splitlines():
            try:
                rows.append(json.loads(ln))
            except ValueError:
                pass
    except OSError:
        pass
    if not rows:
        return "no failed attempts recorded"
    by: dict = {}
    for r in rows:
        by[r["reason"]] = by.get(r["reason"], 0) + 1
    out = ["failed attempts by reason: " + ", ".join(f"{k} {v}" for k, v in sorted(by.items(), key=lambda x: -x[1]))]
    for r in rows[-n:]:
        out.append(f"  {r['at']} {r['topic']} #{r['attempt']} {r['model']}: {r['reason']} "
                   f"({r['secs']} s, {r['searches']} searches) {r['error'][-100:]}")
    return "\n".join(out)


def run_topic(work: Path, tid: str, models: list[str], opencode: str = "opencode",
              timeout_s: int = RUN_TIMEOUT_S, limit_s: int = ATTEMPT_LIMITS_S[0], prompt: str | None = None,
              min_bytes: int = MIN_RESULT_BYTES, signal: dict | None = None,
              attempts: list | None = None) -> tuple[str | None, int]:
    """Try each model until results/<tid>.md appears, for at most limit_s in all. Returns (the model that answered
    or None, the searches used over every attempt). Raises Paused when research went to sleep meanwhile. A failed
    attempt whose output names the free limit (quota_hit) fills `signal` (message, wait) and stops the models.
    Each attempt that gave no result is appended to `attempts` (its reason, time, exit code, last lines)."""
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
        t_start, m0, text, info, reason, n = now_iso(), time.monotonic(), "", {}, "no_answer", 0
        try:
            text = _agent([opencode, "run", "-m", m, prompt or PROMPT.format(id=tid)], work, min(timeout_s, int(left)),
                          info)
            n = count_searches(text)
            used += n
            tail = text[-300:].strip().replace("\n", " ")
            hit = quota_hit(text)
            if hit and signal is not None and not (out.exists() and out.stat().st_size >= min_bytes):
                if attempts is not None:
                    attempts.append(_attempt(m, t_start, time.monotonic() - m0, "free_limit", n, text, info.get("exit")))
                signal.update(message=hit[0], wait=hit[1])
                log.warning("harvester: %s on %s hit the free limit: %s; last lines: %s", tid, m, hit[0],
                            " | ".join(text.strip().splitlines()[-20:])[-1500:])
                break
        except subprocess.TimeoutExpired:
            tail, reason = "timeout", "timeout"
        except Stalled:
            text, tail, reason = info.get("text", ""), f"stalled: 0 searches in {STALL_S // 60} min", "stalled"
        except OSError as e:
            tail, reason = str(e), "exception"
        if out.exists() and out.stat().st_size >= min_bytes:
            return m, used
        if attempts is not None:
            attempts.append(_attempt(m, t_start, time.monotonic() - m0, reason, n, text or tail, info.get("exit")))
        log.info("harvester: %s on %s gave no result (%s)", tid, m, tail[-160:])
    return None, used


ATTEMPT_TAIL = 1500                                      # characters of an attempt's last 20 lines kept (T-198)
ATTEMPTS_KEPT = 5                                        # attempts kept per topic in the status


PING_PROMPT = "Reply with exactly one word and nothing else: pong"
PING_TIMEOUT_S = 120


def ping(opencode: str = "opencode", timeout_s: int = PING_TIMEOUT_S) -> tuple[bool, str]:
    """`_ping_one` on Big Pickle, then on the fallback models while it says nothing: (answered, the report line,
    naming every model tried)."""
    ok, line = _ping_one(MODEL, opencode, timeout_s)
    if ok or not line.startswith(("NO ANSWER", "FAILED")):
        return ok, line
    fallback = discover_free(opencode)
    if not fallback:
        return ok, line
    tried = [f"{MODEL}: {line}"]
    for m in fallback:
        ok, l2 = _ping_one(m, opencode, timeout_s)
        if ok:
            return True, l2 + " (" + tried[0].split(":")[0] + " is silent)"
        tried.append(f"{m}: {l2}")
    return False, " || ".join(tried)


def _ping_one(model: str, opencode: str, timeout_s: int) -> tuple[bool, str]:
    """A hello to the free model, the way an agent reaches it (same login, same `opencode run`), with no tools and
    no topic: (answered, one report line). Says the free limit or the expired key when OpenCode names it. Run it in
    the harvester container (`tradelab research harvester ping`)."""
    t0 = time.monotonic()
    with tempfile.TemporaryDirectory() as tmp:               # not /work: the model sees nothing and writes nothing
        try:
            p = subprocess.run([opencode, "run", "-m", model, PING_PROMPT], cwd=tmp, stdin=subprocess.DEVNULL,
                               capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=timeout_s)
            text = ANSI.sub("", (p.stdout or "") + "\n" + (p.stderr or "")).strip()
        except subprocess.TimeoutExpired:
            return False, f"NO ANSWER: {model} said nothing in {timeout_s} s (the free service is slow or down)"
        except OSError as e:
            return False, f"CANNOT START: {type(e).__name__}: {e} (is this the harvester container?)"
    secs = round(time.monotonic() - t0, 1)
    if hit := quota_hit(text):
        return False, f"LIMITED: {hit[0]} (the agents wait about {round(hit[1].total_seconds() / 60)} min)"
    if "pong" in text.lower():
        return True, f"OK: {model} answered pong in {secs} s"
    last = " | ".join(text.splitlines()[-3:])[-240:] or "(no output)"
    return False, f"FAILED: {model} gave no pong after {secs} s (exit {p.returncode}); last lines: {last}"


RERUN = "rerun"                  # the flag file: topic ids (one per line) or `failed`, applied at the start of the next step


def ask_rerun(work: Path, ids: list[str] | None = None) -> str:
    """Run topics again (owner, 2026-10-20): the failed ones (`ids` empty) or the named ones. Only a flag is written;
    the runner applies it between two topics (it alone writes state.json). Returns what was asked."""
    work = Path(work)
    bad = [i for i in ids or [] if not ID_RE.match(i)]
    if bad:
        return f"not topic ids: {', '.join(bad)}"
    names = sorted(ids) if ids else ["failed"]
    tmp = work / (RERUN + ".tmp")
    tmp.write_text("\n".join(names) + "\n", encoding="utf-8")
    os.replace(tmp, work / RERUN)
    return "asked to run again: " + (", ".join(names) if ids else "every failed topic") + " (starts when the running topic ends)"


def apply_rerun(work: Path, st: dict) -> list[str]:
    """The flag of ask_rerun: each named (or every failed) topic leaves failed/ for queue/ with its tries cleared, and
    the free-limit wait ends. Returns the topic ids put back. The caller saves st."""
    flag = Path(work) / RERUN
    if not flag.exists():
        return []
    names = [x.strip() for x in flag.read_text(encoding="utf-8").splitlines() if x.strip()]
    flag.unlink(missing_ok=True)
    failed_dir, queue = Path(work) / "failed", Path(work) / "queue"
    ids = sorted(p.stem for p in failed_dir.glob("*.md")) if "failed" in names else [n for n in names if n != "failed"]
    back = []
    for tid in ids:
        src = failed_dir / f"{tid}.md"
        if not src.exists() or (queue / f"{tid}.md").exists():
            continue
        os.replace(src, queue / f"{tid}.md")
        (st.get("topics") or {}).pop(tid, None)
        back.append(tid)
    if back:
        st.update(limited_until=None, limited_message=None, fails_in_row=0)
        log.info("harvester: run again: %s", ", ".join(back))
    return back


def apply_retry(work: Path, st: dict, now: datetime) -> list[str]:
    """Owner, 2026-10-27: a failed topic runs again 24 h after it failed, each time it fails. Its retry time is kept in the
    topic's state (`retry_at`); a failed topic with none yet (failed before this rule) gets one now. A due one goes back
    to queue/ as apply_rerun does. Returns the topic ids put back. The caller saves st."""
    failed_dir, queue = Path(work) / "failed", Path(work) / "queue"
    topics = st.setdefault("topics", {})
    back = []
    for src in sorted(failed_dir.glob("*.md")):
        tid = src.stem
        rec = topics.setdefault(tid, {"status": "failed"})
        if not rec.get("retry_at"):
            rec["retry_at"] = (now + RETRY_FAILED_AFTER).strftime("%Y-%m-%dT%H:%M:%SZ")
            continue
        if datetime.fromisoformat(rec["retry_at"].replace("Z", "+00:00")) > now or (queue / src.name).exists():
            continue
        os.replace(src, queue / src.name)
        topics.pop(tid, None)
        back.append(tid)
    if back:
        log.info("harvester: failed a day ago, run again: %s", ", ".join(back))
    return back


def _git_commit(work: Path, msg: str) -> None:
    if not (work / ".git").exists():
        return
    env = dict(os.environ, GIT_AUTHOR_NAME="webharvester", GIT_AUTHOR_EMAIL="webharvester@localhost",
               GIT_COMMITTER_NAME="webharvester", GIT_COMMITTER_EMAIL="webharvester@localhost")
    subprocess.run(["git", "-C", str(work), "add", "-A"], capture_output=True, env=env)
    subprocess.run(["git", "-C", str(work), "commit", "-q", "-m", msg], capture_output=True, env=env)


def _convert_job(work: Path) -> Path | None:
    """The next one-time convert job (research/convert.py), or None."""
    d = Path(work) / "convert"
    jobs = sorted(d.glob("*.md")) if d.is_dir() else []
    return jobs[0] if jobs else None


def step(work: Path, opencode: str = "opencode", models: list[str] | None = None, now: datetime | None = None) -> str:
    """One topic, or nothing. Returns what happened: idle | waiting | paused | limited | done | failed | retry | fatal.
    A failed attempt never stops the loop: the topic waits BACKOFF_S (others run meanwhile), after MAX_TRIES it goes to
    failed/; `fatal` only when every topic has failed for HARD_EXIT_AFTER. A convert job
    waiting in convert/ (an older report into draft files, research/convert.py) runs first, before any topic
    (owner, 2026-10-09), with the same tries, backoff and limit rules."""
    now = now or datetime.now(UTC)
    if paused(work):
        return "paused"
    st = read_state(work)
    topics = st.setdefault("topics", {})
    back = apply_rerun(work, st) + apply_retry(work, st, now)
    if back:
        _write_state(work, st)
    until = st.get("limited_until")
    if until and datetime.fromisoformat(until.replace("Z", "+00:00")) > now:
        return "limited"
    def waiting(key: str, rec_: dict) -> bool:             # a failed topic's backoff has not ended
        nb = (rec_.get(key) or {}).get("not_before")
        return bool(nb) and datetime.fromisoformat(nb.replace("Z", "+00:00")) > now

    job = _convert_job(work)
    if job is not None and waiting(job.stem, st.get("converts", {})):
        job = None
    if job is not None:                                  # a convert job first: no web search, its own prompt
        from . import convert
        q, tid, rec, key = job, CONVERT + job.stem, st.setdefault("converts", {}), job.stem
        prompt, limit, min_bytes, failed_dir = (convert.PROMPT.format(id=job.stem), convert.JOB_LIMIT_S, 40,
                                                work / "convert" / "failed")
    else:
        queue = sorted((work / "queue").glob("*.md"), key=lambda p: (_order(p), p.stat().st_mtime, p.name))   # the
        #                                                 list's order
        ready = [p for p in queue if not waiting(p.stem, topics)]       # a topic in its backoff is skipped, the next runs
        if not ready:
            st.update(running=None, limited_until=None)
            _write_state(work, st)
            return "waiting" if queue else "idle"
        queue = ready
        q = queue[0]
        tid = key = q.stem
        rec, prompt, min_bytes, failed_dir = topics, None, MIN_RESULT_BYTES, work / "failed"
        limit = attempt_limit(topics.get(tid, {}).get("tries", 0))
    st.update(running=tid, started=now_iso(), limited_until=None, limited_message=None)
    _write_state(work, st)
    budget = re.search(r"about (\d+) web searches", q.read_text(encoding="utf-8"))
    t_run = time.monotonic()
    hit: dict = {}
    tried: list = []
    try:
        model, used = run_topic(work, tid, models or free_models(opencode, st.get("silent_in_row", 0)), opencode, limit_s=limit, prompt=prompt,
                                min_bytes=min_bytes, signal=hit, attempts=tried)
    except Paused:                                       # research asleep: the topic waits, nothing counted
        st["running"] = None
        _write_state(work, st)
        log.info("harvester: %s stopped, research is asleep", tid)
        return "paused"
    except Exception as e:                               # noqa: BLE001  a bug in one run is one failed attempt, never the end of the loop
        log.exception("harvester: %s raised %s", tid, e)
        tried.append(_attempt("-", now_iso(), time.monotonic() - t_run, "exception", 0, f"{type(e).__name__}: {e}", None))
        model, used = None, 0
    now = now + timedelta(seconds=int(time.monotonic() - t_run))      # the clock after the run (a run takes up to 90 min)

    def keep(rec_t: dict) -> None:                       # the last attempts, with why each failed
        rec_t["attempts"] = (rec_t.get("attempts", []) + tried)[-ATTEMPTS_KEPT:]

    def stamp(dt: datetime) -> str:
        return dt.strftime("%Y-%m-%dT%H:%M:%SZ")

    if hit and not model:                                # the limit named by OpenCode: wait at once, the topic is not counted
        t0 = rec.setdefault(key, {})
        keep(t0)
        record_failures(work, tid, t0.get("tries", 0) + 1, tried, st)
        st.update(running=None, limited_until=stamp(now + hit["wait"]), limited_message=hit["message"])
        _write_state(work, st)
        log.warning("harvester: free limit hit (%s): waiting until %s", hit["message"], st["limited_until"])
        return "limited"
    t = rec.setdefault(key, {"tries": 0})
    t["searches"] = t.get("searches", 0) + used
    if budget:
        t["budget"] = int(budget[1])
    t["last"] = now_iso()
    keep(t)
    st["running"] = None
    st["silent_in_row"] = 0 if used else st.get("silent_in_row", 0) + 1     # 0 searches = the model said nothing
    if model:
        t.update(status="done", model=model)
        t.pop("not_before", None)
        st.update(fails_in_row=0, total_fail_since=None, total_fails=0)
        q.unlink(missing_ok=True)
        what = "done"
    else:
        t["tries"] = t.get("tries", 0) + 1
        record_failures(work, tid, t["tries"], tried, st)
        st["fails_in_row"] = st.get("fails_in_row", 0) + 1
        st["total_fails"] = st.get("total_fails", 0) + 1
        st["total_fail_since"] = st.get("total_fail_since") or stamp(now)
        if t["tries"] >= MAX_TRIES:                      # skipped: out of the queue, back after RETRY_FAILED_AFTER
            t["status"] = "failed"
            t.pop("not_before", None)
            t["retry_at"] = stamp(now + RETRY_FAILED_AFTER)
            failed_dir.mkdir(exist_ok=True)
            os.replace(q, failed_dir / q.name)
            what = "failed"
            log.warning("harvester: %s skipped after %d failed attempts; it runs again at %s", tid, t["tries"], t["retry_at"])
        else:                                            # tried again in this process after a backoff; other topics run meanwhile
            wait = BACKOFF_S[min(t["tries"] - 1, len(BACKOFF_S) - 1)]
            t["status"] = "retry"
            t["not_before"] = stamp(now + timedelta(seconds=wait))
            what = "retry"
            log.warning("harvester: %s failed attempt %d of %d: next try after %s", tid, t["tries"], MAX_TRIES, t["not_before"])
        if st["fails_in_row"] >= LIMIT_AFTER:
            st["limited_until"] = stamp(now + COOLDOWN)
            st["fails_in_row"] = 0
            log.warning("harvester: %d topic attempts in a row failed: the free limit? waiting until %s",
                        LIMIT_AFTER, st["limited_until"])
        since = datetime.fromisoformat(st["total_fail_since"].replace("Z", "+00:00"))
        if st["total_fails"] >= HARD_EXIT_FAILS and now - since >= HARD_EXIT_AFTER:
            log.error("harvester: UNRECOVERABLE: %d topic attempts failed in a row since %s and none succeeded "
                      "(reasons: %s); exiting so Docker restarts the container", st["total_fails"], st["total_fail_since"],
                      ", ".join(f"{k} {v}" for k, v in sorted((st.get("failure_counts") or {}).items())))
            st.update(total_fails=0, total_fail_since=stamp(now))
            what = "fatal"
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
        if what == "fatal":                              # the one hard exit: everything failed for HARD_EXIT_AFTER
            raise SystemExit(4)
        if what in ("idle", "waiting", "paused", "limited", "error"):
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
    """The topic's search budget: the Executor's estimate (`searches:`), DEFAULT_SEARCHES without one, 1..MAX."""
    try:
        n = int(t.get("searches") or DEFAULT_SEARCHES)
    except (TypeError, ValueError):
        n = DEFAULT_SEARCHES
    return max(1, min(MAX_SEARCHES, n))


ORDER = re.compile(r"^<!-- order: (\d+) -->")


def _order(p: Path) -> int:
    """The topic's place in the Executor's list (written by sync); a file without one goes after the rest."""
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


KNOWN_CAPS = {"drafts": 40, "failed": 120, "leads": 60, "sources": 60, "blocked": 30}   # ~300 lines at most
URL = re.compile(r"https?://[^\s)>\]|`'\"]+")


def sources_of(text: str) -> dict:
    """The URLs a result's **Source:** lines name and the sites its Searched line says were blocked or empty."""
    urls = []
    for ln in text.splitlines():
        if ln.lstrip().startswith("**Source:**"):
            urls += [u.rstrip(".,;:") for u in URL.findall(ln)]
    blocked = []
    for ln in text.splitlines():
        m = re.search(r"Blocked or empty sites:\s*(.+)$", ln)
        if m and m[1].strip().lower().strip(".") not in ("none", "-", "n/a", "<list>"):
            blocked += [b.strip(" .") for b in re.split(r"[;,]", m[1]) if b.strip(" .")]
    return {"sources": list(dict.fromkeys(urls)), "blocked": list(dict.fromkeys(blocked))}


def _site(url: str) -> str:
    m = re.match(r"https?://(?:www\.)?([^/]+)", url)
    return m[1] if m else url


def _known_md(root: Path, ledger: dict | None = None) -> str:
    """brief/known.md, the one file of what to skip (owner, 2026-10-09: "clean it up so they don't have to read so
    many files"): the agents' own failed drafts, failed.md's lines, our names, leads seen or dropped, and the
    sources and blocked sites earlier results used. Names and failed numbers only, nothing that works for us."""
    from . import intake
    root = Path(root)
    ledger = ledger or {}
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
    caps = KNOWN_CAPS
    drafts = [r for r in intake.latest(root).values()
              if r.get("state") == "archived" or str(r.get("why", "")).startswith("dry run:")][::-1][:caps["drafts"]]
    failed_p = root / "knowledge" / "failed.md"
    failed = [ln.strip() for ln in (failed_p.read_text(encoding="utf-8").splitlines() if failed_p.exists() else [])
              if ln.startswith("- ")][::-1][:caps["failed"]]
    titles = [t for t in titles if t][::-1][:caps["leads"]]
    by_site: dict[str, list[str]] = {}
    blocked: list[str] = []
    for tid in sorted(ledger, key=lambda k: ledger[k].get("at", ""), reverse=True):
        for u in ledger[tid].get("sources") or []:
            by_site.setdefault(_site(u), []).append(u)
        blocked += ledger[tid].get("blocked") or []
    sites = list(by_site.items())[:caps["sources"]]
    blocked = list(dict.fromkeys(blocked))[:caps["blocked"]]
    out = ["# What TradeLab already knows: skip it unless you bring new evidence", "",
           f"Our symbols: {' '.join(_symbols(root))} (CFDs: spread, commission, slippage, swaps).", "",
           "## Your drafts that failed our tests (newest first)", "",
           *([f"- `{r['name']}` (from {r.get('source', '?')}): {r.get('why') or 'archived'}" for r in drafts]
             or ["- none yet"]), "",
           "## Ideas that failed (newest first)", "", *(failed or ["- none yet"]), "",
           "## Names we use (a draft with one of them is renamed)", "",
           f"- strategies: {', '.join(fam + arch) or '-'}", f"- formations: {', '.join(forms + farch) or '-'}", "",
           "## Leads already seen or dropped (newest first)", "", *([f"- {t}" for t in titles] or ["- none yet"]), "",
           "## Sources already used (newest first, by site): find new ones", "",
           *([f"- {site}: {', '.join(dict.fromkeys(urls))[:400]}" for site, urls in sites] or ["- none yet"]), "",
           "## Sites that were blocked or empty", "", *([f"- {b}" for b in blocked] or ["- none yet"])]
    return "\n".join(out) + "\n"


def _brief_files(root: Path, ledger: dict | None = None) -> dict[str, str]:
    """WebHarvester/brief/: what the agents may see of TradeLab, as copies (the free models' providers may train
    on what they read, owner 2026-10-06), in three files (owner, 2026-10-09: fewer files to read): how.md (the
    format from research/brief/, the engine's vocabulary, the generic examples), known.md (what to skip, _known_md)
    and costs.md. Never the compendium, worked.md, under_test, strategies that work or results."""
    root = Path(root)
    src = root / "research" / "brief"
    out = {"known.md": _known_md(root, ledger)}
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
        vocab = "\n".join([
            "## The vocabulary: what TradeLab's strategy engine can express", "",
            "A draft strategy or formation may use only these. Anything else needs new code: write it "
            "as rules in words instead, and say what is missing.", "",
            "**Indicators** (`name: {fn: <fn>, <args>}`, outputs as `name.<output>`; `tf: H4` reads a higher timeframe):", "",
            *[f"- `{k}` → {', '.join(v[1])}" for k, v in LIBRARY.items()], "",
            "**Functions in conditions:** " + ", ".join(f"`{f}`" for f in FUNCS), "",
            "**Bars:** `open high low close` (bid), `x[1]` = one bar back, `x@H4` = the H4 value. Timeframes M1 to H4 trade; "
            "D1 is context. Sessions in any timezone (`session.timezone`).", "",
            "**Another symbol** (pairs, ratios, lead-lag): `close@XAGUSD` = XAGUSD's close on the same timeframe "
            "(unknown when it had no bar then), e.g. `zscore(close / close@XAGUSD, 100) < -2`; `symbol: XAGUSD` on an "
            "indicator computes it on that symbol."]) + "\n"
    except ImportError:
        vocab = ""
    parts = [(src / "format.md").read_text(encoding="utf-8") if (src / "format.md").exists() else "", vocab]
    for name, title in (("strategy_example.tsf.yaml", "A strategy draft (the shape to copy)"),
                        ("formation_example.yaml", "A formation draft (the shape to copy)")):
        if (src / name).exists():
            parts.append(f"## {title}\n\n```yaml\n{(src / name).read_text(encoding='utf-8').rstrip()}\n```\n")
    out["how.md"] = "\n".join(p.rstrip() + "\n" for p in parts if p)
    return out


def write_brief(root: Path, work: Path, ledger: dict | None = None) -> None:
    """Refresh WebHarvester/brief/ (only changed files are written; files no longer listed are removed)."""
    d = Path(work) / BRIEF
    d.mkdir(exist_ok=True)
    (Path(work) / "known.md").unlink(missing_ok=True)   # moved into brief/ (T-67)
    files = _brief_files(root, ledger)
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
                      "Executor checks that (EXECUTOR.md task 4).", "", *lines]) + "\n"


# ---------------- the idle topic (owner, 2026-10-07) ----------------
# With nothing waiting in the queue and no agent running, the Lab queues the one idle topic as `explore-<time>`,
# at most every EXPLORE_EVERY, so the agents never idle; the agent chooses the direction and the sources itself.
# Its result is reviewed like any (research/inbox/free/). At most EXPLORE_INBOX_MAX idle reports may wait there
# (owner, 2026-10-10; 12 since 2026-10-12): then the idle topic stops until the Executor has cleared them.
EXPLORE_EVERY = timedelta(minutes=10)
EXPLORE_SEARCHES = 15
EXPLORE_INBOX_MAX = 12
IDLE_TOPIC = ("Search for the strategies we haven't tested yet: search in a random direction, search random "
              "sources. Skip everything in brief/known.md.")


def _explore(root: Path, work: Path, st: dict, ledger: dict, now: datetime | None = None) -> str | None:
    """Queue the idle topic when nothing waits, no agent runs and fewer than EXPLORE_INBOX_MAX idle reports wait in
    the inbox (at most every EXPLORE_EVERY); its id or None."""
    now = now or datetime.now(UTC)
    if any((work / "queue").glob("*.md")) or st.get("running") or paused(work) or _convert_job(work) is not None:
        return None
    if len(list((root / "research" / "inbox" / "free").glob("explore-*.md"))) >= EXPLORE_INBOX_MAX:
        return None
    until = st.get("limited_until")
    if until and datetime.fromisoformat(until.replace("Z", "+00:00")) > now:
        return None
    last = max([v.get("at", "") for k, v in ledger.items() if k.startswith("explore-")]
               + [v.get("last", "") for k, v in (st.get("topics") or {}).items() if k.startswith("explore-")], default="")
    if last and now - datetime.fromisoformat(last.replace("Z", "+00:00")) < EXPLORE_EVERY:
        return None
    tid = f"explore-{now:%Y%m%d-%H%M}"
    (work / "queue" / f"{tid}.md").write_text(_topic_md({"id": tid, "searches": EXPLORE_SEARCHES, "topic": IDLE_TOPIC}),
                                              encoding="utf-8")
    ledger[tid] = {"status": "queued", "at": now_iso()}
    return tid


# ---------------- the daily news (owner, 2026-10-12) ----------------
# Every day from NEWS_AT Polish time the Lab queues `news-<yyyymmdd>` first in the queue: the last day's market news
# for our symbols. Its result goes to research/news/<yyyymmdd>.md, not the inbox (nothing to review, no drafts): the
# Researcher's source for the compendium's current market situation. The last NEWS_KEEP days stay.
# Off since 2026-10-28 (owner: the Researcher is gone, nobody reads the news): NEWS_ON = True brings it back.
# The crowd's mood (the Fear & Greed indexes) the Lab reads itself: research/sentiment.py (kept).
NEWS_ON = False
NEWS = "news-"
NEWS_AT = 5                      # the hour, Polish time
NEWS_SEARCHES = 15
NEWS_KEEP = 14
NEWS_TOPIC = ("NEWS, not a strategy search: write no draft files and no strategy items. The market news of the last "
              "24 hours for these markets: {symbols}. For each market that moved or has news: what moved it (central "
              "banks, economic data, earnings, geopolitics, flows, crypto events) and the move if a source gives it. "
              "Then the calendar of the next days (scheduled data, central bank meetings, auctions, expiries), and 3-5 "
              "lines on the whole picture: risk-on or risk-off, the dollar, rates, volatility. Only dated sources of "
              "the last 48 hours; every line names its source and date. Plain facts, no trading advice.")


def _news(root: Path, work: Path, ledger: dict, now: datetime | None = None) -> str | None:
    """Queue today's news topic (first in the queue) once the Polish clock reaches NEWS_AT; its id or None."""
    from zoneinfo import ZoneInfo
    local = (now or datetime.now(UTC)).astimezone(ZoneInfo("Europe/Warsaw"))
    tid = f"{NEWS}{local:%Y%m%d}"
    if local.hour < NEWS_AT or tid in ledger:
        return None
    topic = NEWS_TOPIC.format(symbols=", ".join(_symbols(root)))
    (work / "queue" / f"{tid}.md").write_text(_topic_md({"id": tid, "searches": NEWS_SEARCHES, "topic": topic}, 0),
                                              encoding="utf-8")
    ledger[tid] = {"status": "queued", "at": now_iso()}
    return tid


def _keep_news(news: Path) -> None:
    for old in sorted(news.glob("*.md"))[:-NEWS_KEEP]:
        old.unlink()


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
    """Topics -> queue, results -> research/inbox/free/ (their drafts imported), brief/, results/HARVESTER.md, and the `paused` flag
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
    from . import intake
    data_dir = Path(data or root / "data")
    try:
        intake.take_waiting(root, data_dir)              # drafts held while the Lab was busy
    except Exception as e:                               # noqa: BLE001  the sync goes on
        log.warning("harvester: waiting drafts: %s", e)
    for r in sorted((work / "results").glob("*.md")):
        tid = r.stem
        converted = tid.startswith(CONVERT)             # the one-time converter's answer (research/convert.py)
        if r.stat().st_size < (40 if converted else MIN_RESULT_BYTES) or time.time() - r.stat().st_mtime < 30 \
                or st.get("running") == tid:
            continue                                     # still being written, or its agent still runs
        inbox.mkdir(parents=True, exist_ok=True)
        if converted:                                    # its drafts imported; the import lines go under the
            orig = tid[len(CONVERT):].split("__")[0]     # original report, which stays whole (a catalogue's
            #                                              part <id>__<k> belongs to <id>: research/convert.py)
            text = r.read_text(encoding="utf-8", errors="replace")
            try:
                sect = intake.section(intake.take(root, work, orig, text, data_dir))
            except Exception as e:                       # noqa: BLE001  the sync goes on
                sect = ""
                log.warning("harvester: importing the converted drafts of %s failed: %s", orig, e)
            if not sect:                                 # no draft came out: once more, then say so (T-76)
                from . import convert
                if not convert.explained(text) and not ledger.get(tid, {}).get("retried") \
                        and convert.rebuild(root, work, tid[len(CONVERT):]):
                    ledger[tid] = {"status": "requeued", "at": now_iso(), "retried": 1, "converted": orig}
                    r.unlink()
                    collected.append(tid)
                    log.warning("harvester: %s made no draft: queued once more", tid)
                    continue
                why = ("the converter found nothing codable in it" if convert.explained(text)
                       else "the converter made no valid draft, also on its second try")
                sect = f"## TradeLab import\n\nNo draft: {why}. Review its items as usual.\n"
            target = inbox / f"{orig}.md"
            if target.exists():
                if sect:
                    target.write_text(target.read_text(encoding="utf-8", errors="replace").rstrip() + "\n\n" + sect,
                                      encoding="utf-8")
            else:
                (inbox / f"{tid}.md").write_text(text.rstrip() + ("\n\n" + sect if sect else "\n"), encoding="utf-8")
            ledger[tid] = {"status": "collected", "at": now_iso(), "converted": orig,
                           **({"no_draft": True} if "No draft:" in sect else {}),
                           **({"retried": 1} if ledger.get(tid, {}).get("retried") else {})}
            r.unlink()
            collected.append(tid)
            continue
        if tid.startswith(NEWS):                         # the daily news: for the Researcher, nothing to import
            news = root / "research" / "news"
            news.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(r, news / f"{tid[len(NEWS):]}.md")
            _keep_news(news)
            ledger[tid] = {"status": "collected", "at": now_iso()}
            r.unlink()
            collected.append(tid)
            continue
        shutil.copyfile(r, inbox / f"{tid}.md")
        try:
            drafts = intake.section(intake.take(root, work, tid, r.read_text(encoding="utf-8", errors="replace"),
                                                data_dir))
        except Exception as e:                           # noqa: BLE001  the result arrives anyway
            drafts = ""
            log.warning("harvester: importing the drafts of %s failed: %s", tid, e)
        if drafts:
            p = inbox / f"{tid}.md"
            p.write_text(p.read_text(encoding="utf-8", errors="replace").rstrip() + "\n\n" + drafts, encoding="utf-8")
        s = (st.get("topics") or {}).get(tid, {})
        text = r.read_text(encoding="utf-8", errors="replace")
        ledger[tid] = {"status": "collected", "at": now_iso(), **digest(text), **sources_of(text),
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
    news = _news(root, work, ledger) if NEWS_ON else None
    if news:
        queued.append(news)
    explored = _explore(root, work, st, ledger)
    if explored:
        queued.append(explored)
    write_brief(root, work, ledger)
    ledger_p.parent.mkdir(parents=True, exist_ok=True)
    ledger_p.write_text(json.dumps(ledger, indent=1), encoding="utf-8")
    converting = sorted(p.stem for p in (work / "convert").glob("*.md")) if (work / "convert").is_dir() else []
    _write_if_changed(root / "results" / "HARVESTER.md", report(topics, ledger, st, intake.report_rows(root), converting))
    snap = {"at": now_iso(), "running": st.get("running"), "started": st.get("started"),
            "live": read_live(work) if st.get("running") else None,
            "limited_until": st.get("limited_until"), "limited_message": st.get("limited_message"), "paused": paused or None,
            "waiting": sorted(p.stem for p in (work / "queue").glob("*.md")),
            "failure_counts": st.get("failure_counts") or {}, "last_failures": st.get("last_failures") or [],
            "topics": {k: {x: v[x] for x in ("status", "tries", "searches", "budget", "last", "model", "attempts", "retry_at") if x in v}
                       for k, v in (st.get("topics") or {}).items()}}
    _write_if_changed(ledger_p.with_name("harvester_status.json"), json.dumps(snap, indent=1))
    return {"ok": True, "collected": collected, "queued": queued}


def report(topics: list[dict], ledger: dict, st: dict, imports: list[str] | None = None,
           converting: list[str] | None = None) -> str:
    nodraft = sorted(k[len(CONVERT):] for k, v in ledger.items() if k.startswith(CONVERT) and v.get("no_draft"))
    agent = "idle"
    if st.get("running"):
        agent = f"running `{st['running']}` since {st.get('started', '?')}"
    elif st.get("limited_until"):
        why = f" ({st['limited_message']})" if st.get("limited_message") else ""
        agent = f"free limit hit{why}: waiting until {st['limited_until']}"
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
            when = f"runs again {s['retry_at'][:16].replace('T', ' ')} UTC (a day after it failed)" if s.get("retry_at") else \
                "runs again a day after it failed"
            what = f"failed ({s.get('tries')} tries): {when}, or `tradelab research harvester rerun` now"
        elif st.get("running") == tid:
            what = "running"
        else:
            what = "queued" + (f" (retry {s['tries']})" if s.get("tries") else "")
        rows.append(f"| `{tid}` | {what} |")
        for a in (s.get("attempts") or [])[-ATTEMPTS_KEPT:]:       # why each failed attempt failed (T-198)
            rows.append(f"| ↳ {a.get('start', '?')[:16]} | {a.get('reason', '?')} on `{a.get('model', '?')}`, "
                        f"{a.get('secs', 0) // 60} min, exit {a.get('exit')}, {a.get('searches', 0)} searches"
                        + (f": {a['tail'][-160:].replace('|', '/')}" if a.get("tail") else "") + " |")
    return "\n".join([
        "# HARVESTER: the free research agents", "",
        "The Lab runs one free agent at a time over research/topics.yaml (docs/FREE_RESEARCH.md). "
        "Results land in research/inbox/free/ for the Executor to review.", "",
        f"**Agent:** {agent}", "",
        *([f"**One-time converter:** {len(converting)} older report(s) waiting to become draft files "
           f"(research/convert.py): {', '.join(converting)}", ""] if converting else []),
        *([f"**Converter, no draft** (tried twice or nothing codable): {', '.join(nodraft)}", ""] if nodraft else []),
        "| topic | state |", "|---|---|", *(rows or ["| - | no topics in research/topics.yaml |"]), "",
        *(["## Imports", "",
           "The agents' drafts the Lab took into the library (research/intake.py, research/intake.jsonl): testing = in "
           "the backfill or the Formationer; the Executor reviews one only once it survives.", "",
           "| date | file | from | state |", "|---|---|---|---|", *imports, ""] if imports else [])])


if __name__ == "__main__":                              # the harvester service: python -m tradelab.research.harvester /work
    import sys
    if sys.argv[1:2] == ["rerun"]:                      # ... exec harvester python -m tradelab.research.harvester rerun [id ...]
        msg = ask_rerun(Path("/work"), sys.argv[2:])
        print(msg)
        sys.exit(0 if msg.startswith("asked") else 2)
    if sys.argv[1:] == ["ping"]:                        # docker compose exec harvester python -m tradelab.research.harvester ping
        ok, line = ping()
        print(line)
        sys.exit(0 if ok else 2)
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    run_forever(Path(sys.argv[1] if len(sys.argv) > 1 else "/work"))
