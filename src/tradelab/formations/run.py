"""The Formationer (docs/AI_TEAM.md): tests one formation per call, honestly and on our own history.

    from tradelab.formations import step
    step(root, data, cache, stop)          # -> "pdh_sweep_reversal: rejected (...)", or None = nothing to test

1. The event study (study.py: each event as the claim's trade in R, against the same trade on baseline bars) on every track of the formation (its symbols x timeframes), over the 10 years
   before the holdout (research.backfill.period_range("10Y")): never the last 6 months.
2. FDR: the event study's p-value is a trial in the evidence ledger (pool "formations": every test ever run,
   including data/formations/tests.jsonl from before the ledger); the gate decide.formation runs
   Benjamini-Hochberg over that total, where formations never tested yet count as p = 1.
3. The mini-backtest (backtest.run.backtest, after costs): the claim as a trade (spec.trade_doc), every track,
   the trades pooled. It judges an edge that passed step 2; for every other formation with enough events it is a
   screen (owner 2026-10-06): its numbers go in the results, so each formation shows what it earns after costs,
   and an inconclusive one whose trade loses for sure (decide.verdict_avoid) is rejected.
4. The verdict, written into the formation's `status` and `results` (spec.write_verdict), and the reports
   results/formations/<id>.md and INDEX.md (report.py). The gates are in control/evidence.yaml:
     decide.formation fails on its floor (too few events)             -> needs_more_data
     decide.formation fails otherwise (no edge after BH, or excess <= 0):
         decide.formation_no_edge passes (the 90% CI's top < 0.1 R)  -> rejected (no useful edge)
         the screen's trade: decide.verdict_avoid passes (CI below 0) -> rejected (doesn't pay)
         otherwise                                                    -> needs_more_data (inconclusive)
     an edge, then the mini-backtest through decide.formation_trade:
         its floor fails (too few trades)                             -> needs_more_data
         its mean fails (E <= 0 after costs)                          -> rejected (doesn't pay)
         its CI fails (spans 0)                                       -> needs_more_data
         passes                                                       -> confirmed
     a move AGAINST the claim (the excess below 0 and the same events traded the other way above their own
     baseline, study 4: decide.formation passes on that inverse sample, under the same BH trial, so no new test
     is counted; study 3 negated the excess, wrong for a bracket whose target isn't its stop): the original is rejected ("moves the other way") and its INVERSE,
     the claim reversed, goes through the mini-backtest and decide.formation_trade like an edge; it is written
     as formations/<id>_inverse.yaml (source type `inverted`), never picked on its own and rewritten whenever
     the original is tested.
MIN_EFFECT (0.1 R) is the smallest edge worth trading.
"""
from __future__ import annotations

import copy
import hashlib
import json
import logging
import os
import socket
import threading
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

import yaml

from ..analyzer.stats import MIN_TRADES, summarize
from ..evidence import Ledger, Sample, gate
from ..research import progress
from ..research.backfill import period_range, warmup_days, warmup_plan
from . import data as bars
from .report import write_index, write_report
from .spec import claim_warnings, detect_doc, excess, files, load, path_of, trade_doc, write_verdict
from .study import STUDY_V, Events, bh_qvalues, pooled, study_track

log = logging.getLogger("tradelab.formations")
UTC = timezone.utc
PERIOD = "10Y"
MIN_EVENTS = MIN_TRADES          # 100 (docs/EVOLUTION.md)
MIN_EFFECT = 0.1                 # R (the same bound as decide.formation_no_edge in control/evidence.yaml)
WARMUP_DAYS = 400                # loaded before the period for every track (one memo key per symbol)
LOCK_STALE_S = 6 * 3600          # a lock older than this was left by a dead process
# The cost-aware bracket (I-015, owner 2026-10-02): an edge that passed decide.formation but whose 1-ATR trade
# doesn't pay is traded once more with a stop of BRACKET_COST_X x its round-trip costs (in ATR), between
# BRACKET_MIN_ATR and BRACKET_MAX_ATR: fixed in advance, one extra test (counted), never a sweep.
BRACKET_COST_X = 5.0
BRACKET_MIN_ATR = 1.5            # narrower than this is the same test as the 1-ATR one: not run
BRACKET_MAX_ATR = 4.0
RANK = {"rejected": 0, "needs_more_data": 1, "confirmed": 2}


class Stopped(Exception):
    pass


POOL = "formations"


def registry(data: Path) -> Path:
    """The Formationer's test log from before the evidence ledger (imported into it; no longer written)."""
    return Path(data) / "formations" / "tests.jsonl"


def read_tests(data: Path) -> list[dict]:
    """Every formation test ever run, in order: the ledger's pool "formations" (`id` = the formation)."""
    return [{**r, "id": r.get("subject")} for r in Ledger(data).pool(POOL)]


def fingerprint(f: dict) -> str:
    """What the test is about: detect, claim, market, session, params, indicators (not the text around it)."""
    keys = ("detect", "claim", "market", "session", "params", "indicators")
    return hashlib.sha1(json.dumps({k: f.get(k) for k in keys}, sort_keys=True, default=str).encode()).hexdigest()[:12]


def qvalues(root: Path, data: Path) -> dict[int, float]:
    """{index in the registry: BH q} over every test ever run, plus one p = 1 per formation never tested."""
    tests = read_tests(data)
    done = {t["id"] for t in tests}
    never = sum(1 for p in library(root) if p.stem not in done)
    ps = [(i, t["p"]) for i, t in enumerate(tests) if t.get("p") is not None]
    no_p = sum(1 for t in tests if t.get("p") is None)                  # a test without a p-value still counts
    q = bh_qvalues([p for _, p in ps], m=len(ps) + no_p + never)
    return {i: qi for (i, _), qi in zip(ps, q)}


def outdated(f: dict) -> bool:
    """A verdict the Formationer gave under an older study (results without `study_v` are study 1): it is tested
    again under the current one, after every untested formation. A status set by hand (no results) stays."""
    res = f.get("results") or {}
    return f.get("status") not in ("untested", "testing") and bool(res) and int(res.get("study_v") or 1) < STUDY_V


def errored(f: dict, today: date | None = None) -> bool:
    """A test that failed before any number (results.error, e.g. a detector the Lab's code didn't have yet): tried
    again once a day, after everything else, so new code reaches it without a hand reset."""
    res = f.get("results") or {}
    return bool(res.get("error")) and f.get("status") not in ("untested", "testing") \
        and str(res.get("tested") or "") < f"{today or date.today()}"


def needs_bracket(f: dict) -> bool:
    """A verdict whose 1-ATR trade was tested before the cost-aware bracket (I-015): it gets that one extra
    backtest, not a new event study (which would add a test to the FDR count for nothing)."""
    bt = (f.get("results") or {}).get("backtest") or {}
    return bool(bt) and "bracket" not in bt and f.get("status") not in ("untested", "testing", "confirmed")


def inverted(f: dict) -> bool:
    """A formation the Formationer wrote as another's inverse: tested only with its original."""
    return (f.get("source") or {}).get("type") == "inverted"


def library(root: Path) -> list[Path]:
    """The formations tested on their own (every file but the written inverses)."""
    return [p for p in files(root) if not inverted(load(p))]


def queue(root: Path) -> list[tuple[Path, str]]:
    """Every formation test due, in order, with a short title: one left `testing` (an interrupted run) first, then
    the untested, then one whose verdict is from an older study (I-013), in file order; then a wider-stop bracket
    (inverses too); last, one whose test errored on an earlier day. A written inverse is never tested on its own
    (its original's test is its). The research service runs several side by side (research/planners.py)."""
    items = [(load(p), p) for p in library(root)]
    out: list[tuple[Path, str]] = []
    for want in ("testing", "untested"):
        out += [(p, f"test {f['id']}") for f, p in items if f.get("status") == want]
    out += [(p, f"re-test {f['id']} (new study)") for f, p in items if outdated(f)]
    out += [(p, f"wider-stop test {load(p)['id']}") for p in files(root) if needs_bracket(load(p))]
    out += [(p, f"retry {f['id']} (errored)") for f, p in items if errored(f)]
    seen: dict[Path, str] = {}
    for p, t in out:
        seen.setdefault(p, t)
    return list(seen.items())


def base_id(fid: str) -> str:
    """A formation and its written inverse share this: never tested side by side (one rewrites the other)."""
    return fid[:-len("_inverse")] if fid.endswith("_inverse") else fid


def pick(root: Path) -> Path | None:
    """The next formation to test (queue()'s first)."""
    q = queue(root)
    return q[0][0] if q else None


def upcoming(root: Path, n: int = 4) -> list[str]:
    """The next `n` formation tests in queue()'s order, as short titles."""
    return [t for _, t in queue(root)[:n]]


def step(root: Path, data: Path, cache=None, stop: threading.Event | None = None, now: datetime | None = None,
         period: str = PERIOD, backtest=None) -> str | None:
    """Test the next formation in this process (a shell's `tradelab formations step`); None when every formation
    has a verdict. `backtest` defaults to tradelab.backtest.run.backtest; `cache` to the Lab's bar cache. The
    Lab's research service runs the same halves as one task (research/planners.py): begin, compute in a worker,
    apply in the coordinator."""
    root, data = Path(root), Path(data)
    if pick(root) is None:
        return None
    if not take_lock(data):
        return "busy: another Formationer step is running"
    try:
        return _step(root, data, cache, stop, now, period, backtest)
    finally:
        release_lock(data)


def _lock(data: Path) -> Path:
    return Path(data) / "formations" / "step.lock"


def take_lock(data: Path) -> bool:
    """One Formationer at a time (the research service + a shell). False while another holds it."""
    lock = _lock(data)
    lock.parent.mkdir(parents=True, exist_ok=True)
    try:
        if lock.exists() and lock_stale(lock):
            lock.unlink(missing_ok=True)
        with lock.open("x", encoding="utf-8") as fh:
            fh.write(f"{datetime.now(UTC).isoformat(timespec='seconds')} {os.getpid()} {socket.gethostname()}\n")
        return True
    except FileExistsError:
        return False


def release_lock(data: Path) -> None:
    _lock(data).unlink(missing_ok=True)


def _alive(pid: int) -> bool:
    if os.name == "nt":                                                # no safe signal-0 check on Windows
        return True
    try:
        os.kill(pid, 0)
    except ProcessLookupError:
        return False
    except PermissionError:
        return True
    return True


def lock_stale(lock: Path) -> bool:
    """A lock left by a dead step (2026-10-06: the Lab restarts its workers on new code, and a step killed
    mid-way kept the lock for 6 hours): older than LOCK_STALE_S, or from this host with its process gone or
    with our own pid (a restarted worker reusing its predecessor's id never holds the lock between steps)."""
    try:
        if datetime.now(UTC).timestamp() - lock.stat().st_mtime > LOCK_STALE_S:
            return True
        parts = lock.read_text(encoding="utf-8").split()
    except OSError:
        return False
    if len(parts) < 3 or parts[2] != socket.gethostname():
        return False                                                   # an old-format lock, or another host's
    pid = int(parts[1]) if parts[1].isdigit() else -1
    return pid == os.getpid() or not _alive(pid)


def bracket_due(f: dict) -> bool:
    """The test is only the cost-aware bracket for an older verdict (I-015), not a new event study."""
    return f["status"] not in ("testing", "untested") and not outdated(f) and needs_bracket(f)


def begin(path: Path) -> str | None:
    """Before a test: the formation is marked `testing`. Returns the status to put back if it is stopped (None for
    a bracket, which changes nothing before its verdict)."""
    f = load(path)
    if bracket_due(f):
        return None
    prev = "untested" if f["status"] == "testing" else f["status"]
    write_verdict(path, "testing", f.get("results"))
    return prev


def restore(path: Path, prev: str | None) -> None:
    """A stopped test: the formation's status as it was."""
    if prev is not None and Path(path).exists():
        f = load(path)
        write_verdict(path, prev, f.get("results"))


def compute(root: Path, data: Path, path: Path, cache=None, stop: threading.Event | None = None,
            now: datetime | None = None, period: str = PERIOD, backtest=None, resume: dict | None = None) -> dict:
    """The CPU half of a test (a scheduler worker runs it): the numbers and the verdict, nothing written but the
    evidence ledger's rows (safe from any process). {"kind": "test", status, results, extra} | {"kind": "bracket",
    ...} | {"kind": "error", "error"}. Stopped (Stopped here, progress.Cancelled in a worker) it raises; a worker's
    Cancelled carries the event study's tracks done so far, which `resume` takes up again."""
    root, data, path = Path(root), Path(data), Path(path)
    stop = stop or threading.Event()
    now = now or datetime.now(UTC)
    f = load(path)
    if bracket_due(f):
        if cache is None:
            from ..backtest.run import default_cache
            cache = default_cache(root, data)
        return _bracket_compute(root, data, f, cache, stop, now, period, backtest)
    try:
        if cache is None:
            from ..backtest.run import default_cache
            cache = default_cache(root, data)
        status, results, extra = evaluate(root, data, f, cache, stop, now, period, backtest, resume)
    except Stopped:
        raise
    except Exception as err:                                           # one bad formation must not stop the rest
        log.exception("formation %s failed", f["id"])
        return {"kind": "error", "error": f"{type(err).__name__}: {err}"[:300]}
    return {"kind": "test", "status": status, "results": results, "extra": extra}


def task(root: str, data: str, path: str, now: str, period: str = PERIOD, resume: dict | None = None) -> dict:
    """A formation test as a research scheduler task (research/planners.py): compute() in a worker."""
    return compute(Path(root), Path(data), Path(path), now=datetime.fromisoformat(now), period=period, resume=resume)


def apply(root: Path, data: Path, path: Path, out: dict, now: datetime | None = None) -> str:
    """The writing half (the research coordinator, or the shell): the verdict into formations/<id>.yaml, the
    reports, the inverse, the index, and the result line in every knowledge rule the formation tests."""
    root, path = Path(root), Path(path)
    now = now or datetime.now(UTC)
    f = load(path)
    if out["kind"] == "bracket":
        return _bracket_apply(root, data, path, f, out)
    if out["kind"] == "error":
        results = {"tested": f"{date.today()}", "study_v": STUDY_V, "error": out["error"],
                   "report": f"results/formations/{f['id']}.md"}
        write_verdict(path, "needs_more_data", results)
        write_report(root, f, "needs_more_data", results, None)
        write_index(root, data)
        _discover_index(root, data, f)
        return f"{f['id']}: error ({out['error'].split(':')[0]})"
    status, results, extra = out["status"], out["results"], out["extra"]
    write_verdict(path, status, results)
    write_report(root, load(path), status, results, extra)
    write_inverse(root, f, extra, now)
    write_index(root, data)
    _discover_index(root, data, f)
    _knowledge(root, f["id"], status, results)
    _strategy(root, f["id"])
    return f"{f['id']}: {status} ({results['why']})"


def _discover_index(root: Path, data: Path, f: dict) -> None:
    """A verdict on a discovered formation: results/formations/discover/INDEX.md reads it back (discover.py step 9)."""
    if (f.get("source") or {}).get("type") != "discovered":
        return
    from .discover import write_index as discover_index
    try:
        discover_index(root, data)
    except Exception:                                             # noqa: BLE001  a report, never the verdict
        log.exception("results/formations/discover/INDEX.md not written")


def _strategy(root: Path, fid: str) -> None:
    """A verdict that earns a strategy writes it now (formations/to_strategy.py, EXECUTOR.md task 4's recipe)."""
    try:
        from .to_strategy import write_for
        got = write_for(root, fid)
        if got:
            log.info("formation %s: %s", fid, got if got.startswith("not written") else f"strategy {got}")
    except Exception as e:                                             # noqa: BLE001  the verdict stands without it
        log.warning("formation %s: strategy: %s", fid, e)


def _knowledge(root: Path, fid: str, status: str, results: dict) -> None:
    try:
        from ..knowledge import record_result
        record_result(root, "formation", fid, f"{status}: {results.get('why', '')}", link=f"results/formations/{fid}.md")
    except Exception as e:                                             # noqa: BLE001  the verdict stands without it
        log.warning("formation %s: knowledge result line: %s", fid, e)


def _step(root: Path, data: Path, cache, stop, now, period, backtest) -> str | None:
    path = pick(root)
    if path is None:
        return None
    prev = begin(path)
    try:
        out = compute(root, data, path, cache, stop, now, period, backtest)
    except Stopped:
        restore(path, prev)
        return f"{path.stem}: paused"
    return apply(root, data, path, out, now)


def _bracket_compute(root: Path, data: Path, f: dict, cache, stop, now: datetime, period: str, backtest) -> dict:
    """The cost-aware bracket for a verdict from before it (I-015): the 1-ATR trade again (for its costs, not
    judged again), then the bracket's trade, judged; the better verdict counts."""
    res = dict(f.get("results") or {})
    start, end = period_range(period, now)
    tracks = [(s, tf) for s in f["market"]["symbols"] for tf in f["market"]["timeframes"]]
    bt = mini_backtest(f, tracks, start, end, cache, stop, backtest)
    w = bracket_atr(bt.get("cost_atr"))
    status, why, br = f["status"], res.get("why", ""), None
    if w is not None:
        head = f"edge {_f(excess(res))} R (q {_f(res.get('q'), 3)})"
        wbt = mini_backtest(f, tracks, start, end, cache, stop, backtest, stop_atr=w)
        wstatus, wwhy = trade_verdict(root, data, wbt, f"{head}, with a {w:g}-ATR stop", f"{f['id']}~bracket")
        s = wbt["summary"]
        br = {"stop_atr": w, "cost_atr": _r(bt["cost_atr"], 3), "trades": s["n"], "e_r": _r(s["e"], 3),
              "ci": [_r(s["ci_lo"], 3), _r(s["ci_hi"], 3)], "pf": _r(s["pf"], 2), "total_r": _r(s["total_r"], 1),
              "status": wstatus}
        if RANK[wstatus] > RANK.get(status, 0):
            status, why = wstatus, wwhy
        else:
            why = f"{why}; with a {w:g}-ATR stop {_f(s['e'])}R"
    return {"kind": "bracket", "status": status, "why": why, "br": br,
            "cost_atr": _r(bt["cost_atr"], 3) if bt.get("cost_atr") else None}


def _bracket_apply(root: Path, data: Path, path: Path, f: dict, out: dict) -> str:
    status, why, br = out["status"], out["why"], out["br"]
    res = dict(f.get("results") or {})
    res["backtest"] = {**res.get("backtest", {}), "cost_atr": out["cost_atr"], "bracket": br or "not needed"}
    res["why"] = why
    write_verdict(path, status, res)
    orig = res.get("inverted_from")
    if inverted(f) and orig and path_of(root, orig).exists():
        op = path_of(root, orig)
        o = load(op)
        ores = dict(o.get("results") or {})
        if isinstance(ores.get("inverse"), dict) and ores["inverse"].get("status") != status:
            ores["inverse"] = {**ores["inverse"], "status": status}
            write_verdict(op, o["status"], ores)
    write_index(root, data)
    return f"{f['id']}: bracket {br['stop_atr'] if br else '-'} ATR → {status} ({why})"


def evaluate(root: Path, data: Path, f: dict, cache, stop: threading.Event, now: datetime, period: str,
             backtest=None, resume: dict | None = None) -> tuple[str, dict, dict]:
    """(status, results for the file, extra for the report). The event study's tracks report the first half of
    the progress, the mini-backtest's the second (research/progress.py). Stopped during the study, a worker saves
    the tracks done (`resume` goes on from them); once the FDR trial is recorded the test runs to its end, so the
    trial is never counted twice."""
    started = datetime.now(UTC)
    start, end = period_range(period, now)
    doc = detect_doc(f)
    tracks = [(s, tf) for s in f["market"]["symbols"] for tf in f["market"]["timeframes"]]
    mine = {"fingerprint": fingerprint(f), "period": f"{start:%Y-%m}..{end:%Y-%m}", "study_v": STUDY_V}
    same = bool(resume) and all(resume.get(k) == v for k, v in mine.items())
    per_track: list[Events] = list(resume.get("study") or []) if same else []
    for k, (sym, tf) in enumerate(tracks):
        if k < len(per_track):
            continue
        if stop.is_set():
            raise Stopped()
        try:
            progress.part(k, 2 * len(tracks), outer=True)
        except progress.Cancelled:                                    # save the tracks done, then stop
            raise progress.Cancelled({**mine, "study": per_track}) from None
        plan = warmup_plan(doc, sym, tf)
        w0 = start - timedelta(days=max(WARMUP_DAYS, warmup_days(plan)))
        series = bars.series(cache, sym, set(plan) | {tf}, w0, end)
        m1 = bars.m1(cache, sym, start, end) if tf != "M1" else None    # settles bars touching stop and target
        per_track.append(study_track(f, sym, tf, series, start.timestamp(), m1))
        del m1
    with progress.shielded():                                         # the trial is recorded next: run to the end
        progress.part(len(tracks), 2 * len(tracks), outer=True)
        return _judge(root, data, f, tracks, per_track, cache, stop, now, period, backtest, start, end, started)


def _judge(root: Path, data: Path, f: dict, tracks: list, per_track: list[Events], cache, stop, now: datetime,
           period: str, backtest, start: datetime, end: datetime, started: datetime) -> tuple[str, dict, dict]:
    """The study's verdict through the gates, then the mini-backtest: evaluate()'s second half."""

    ev = _concat(per_track)
    main = pooled(ev.excess, ev.day)
    hits = pooled([h - b for h, b in zip(ev.hit, ev.base_hit)], ev.day)
    led = Ledger(data)
    tests = read_tests(data)
    trial = led.trial(POOL, f["id"], main["p"], n=main["n"], fingerprint=fingerprint(f), date=f"{now:%Y-%m-%d}",
                      period=period, days=main["days"], mean=_r(main["mean"], 5), se=_r(main["se"], 5))
    tested = {t["id"] for t in tests} | {f["id"]}
    never = sum(1 for p in library(root) if p.stem not in tested)
    m_total = len(tests) + 1 + never
    sample = Sample(values=list(ev.excess), days=list(ev.day))
    ver = gate("decide.formation", root, data).test(sample, family=POOL, subject=f["id"], pool=POOL,
                                                   trial_id=trial["id"], extra_m=never)
    q = ver.num.get("q")

    bt = inverse = br = None
    failed = ver.steps[-1]["method"] if not ver else None
    against = None
    inv = pooled(ev.inv_excess, ev.day)                             # the inverse's own sample (study 4)
    if failed == "mean" and main["mean"] < 0 and inv["n"] and inv["mean"] > 0:   # does it move the other way?
        against = gate("decide.formation", root, data).test(                     # (the same events: the same trial)
            Sample(values=list(ev.inv_excess), days=list(ev.day)), family=POOL, subject=f"{f['id']}~inverse",
            pool=POOL, trial_id=trial["id"], extra_m=never)
        q = against.num.get("q", q)
    if failed == "floor":
        status, why = "needs_more_data", f"{main['n']} events < {MIN_EVENTS}"
    elif against:
        idoc = inverse_doc(f, now)
        ibt, istatus, iwhy, ibr = trade_test(root, data, idoc, tracks, start, end, cache, stop, backtest,
                                             f"edge {_f(inv['mean'])} R (q {_f(q, 3)})", idoc["id"])
        ibt["bracket"] = ibr
        status = "rejected"
        why = f"moves the other way: excess {_f(main['mean'])} R (q {_f(q, 3)}); the inverse {idoc['id']}: {istatus}"
        inverse = (idoc, istatus, {
            "tested": f"{now:%Y-%m-%d}", "study_v": STUDY_V, "inverted_from": f["id"],
            "period": f"{start:%Y-%m} .. {end:%Y-%m}", "events": inv["n"], "excess_r": _r(inv["mean"], 3),
            "ci": [_r(inv["ci_lo"], 3), _r(inv["ci_hi"], 3)], "p": _r(inv["p"], 5), "q": _r(q, 4),
            "backtest": _bt_results(ibt, ibr),
            "why": iwhy, "report": f"results/formations/{idoc['id']}.md"}, ibt)
    elif not ver:
        bt = mini_backtest(f, tracks, start, end, cache, stop, backtest)   # the screen: numbers, no FDR trial
        s_ = bt["summary"]
        pays = f"; as a trade {_f(s_['e'])}R after costs on {s_['n']}"
        if gate("decide.formation_no_edge", root, data).test(sample, family=POOL, subject=f["id"], record=False):
            status, why = "rejected", f"no edge: excess {_f(main['mean'])} R, 90% CI top {_f(main['ci_hi'])} < {MIN_EFFECT}{pays}"
        elif gate("decide.verdict_avoid", root, data).test(Sample(values=bt["rs"], days=bt["days"]), family=POOL,
                                                          subject=f"{f['id']}~screen", record=False):
            status, why = "rejected", (f"doesn't pay: excess {_f(main['mean'])} R (q {_f(q, 3)}), but as a trade "
                                       f"{_f(s_['e'])}R after costs, 90% CI top {_f(s_['ci_hi'])} < 0 on {s_['n']}")
        else:
            status, why = "needs_more_data", f"inconclusive: excess {_f(main['mean'])} R, q {_f(q, 3)}{pays}"
        bt["screen"] = True
    else:
        bt, status, why, br = trade_test(root, data, f, tracks, start, end, cache, stop, backtest,
                                         f"edge {_f(main['mean'])} R (q {_f(q, 3)})", f["id"])

    claim = f["claim"]
    results = {"tested": f"{now:%Y-%m-%d}", "study_v": STUDY_V, "period": f"{start:%Y-%m} .. {end:%Y-%m}", "events": main["n"],
               "excess_r": _r(main["mean"], 3), "ci": [_r(main["ci_lo"], 3), _r(main["ci_hi"], 3)],
               "p": _r(main["p"], 5), "q": _r(q, 4),
               "hit": _r(sum(ev.hit) / len(ev.hit), 3) if ev.hit else None,
               "baseline_hit": _r(sum(ev.base_hit) / len(ev.base_hit), 3) if ev.base_hit else None}
    if claim.get("probability") is not None:
        results["claimed_hit"] = claim["probability"]
    warn = claim_warnings(f, results.get("baseline_hit"))
    if warn:
        results["warnings"] = warn
    if bt is not None:
        results["backtest"] = _bt_results(bt, br)
        if bt.get("screen"):
            results["backtest"]["screen"] = True
        bt["bracket"] = br
    results["why"] = why
    results["report"] = f"results/formations/{f['id']}.md"
    extra = {"main": main, "hits": hits, "q": q, "m": m_total, "tracks": per_track, "events": ev,
             "by_regime": _groups(ev, ev.regime), "by_side": _groups(ev, ev.side), "by_track": _groups(ev, _tracks(ev, per_track)),
             "by_half": _groups(ev, _halves(ev)), "backtest": bt, "start": start, "end": end,
             "seconds": (datetime.now(UTC) - started).total_seconds(), "inverse": inverse}
    if inverse:
        results["inverse"] = {"id": inverse[0]["id"], "status": inverse[1], "file": f"formations/{inverse[0]['id']}.yaml"}
    return status, results, extra


def trade_verdict(root: Path, data: Path, bt: dict, head: str, subject: str) -> tuple[str, str]:
    """The claim as a trade through decide.formation_trade: (status, why)."""
    s = bt["summary"]
    tv = gate("decide.formation_trade", root, data).test(Sample(values=bt["rs"], days=bt["days"]), family=POOL,
                                                        subject=subject)
    miss = tv.steps[-1]["method"] if not tv else None
    if miss == "floor":
        return "needs_more_data", f"{head}, but {s['n']} backtest trades"
    if miss == "mean":
        return "rejected", f"{head} doesn't pay: {_f(s['e'])}R after costs"
    if tv:
        return "confirmed", f"{head}, {_f(s['e'])}R/trade after costs"
    return "needs_more_data", f"{head}, {_f(s['e'])}R/trade, CI spans 0"


def inverse_doc(f: dict, now: datetime) -> dict:
    """The formation with its claim reversed: the same detection and horizon, the opposite direction."""
    inv = copy.deepcopy({k: v for k, v in f.items() if k not in ("status", "results")})
    inv["id"], inv["name"] = f"{f['id']}_inverse", f"{f['name']} (inverse)"
    claim = dict(inv["claim"])
    claim["direction"] = "against" if claim.get("direction", "with") == "with" else "with"
    claim.pop("probability", None)                                  # the source claimed the other direction
    inv["claim"] = claim
    inv["source"] = {"type": "inverted", "ref": f["id"],
                     "summary": f"The opposite of {f['id']}: its event study moved against its claim ({now:%Y-%m-%d}). "
                                "Written and tested by the Formationer together with it, never on its own."}
    return inv


def write_inverse(root: Path, f: dict, extra: dict | None, now: datetime) -> None:
    """Write (or retire) formations/<id>_inverse.yaml after `f` was tested."""
    path = Path(root) / "formations" / f"{f['id']}_inverse.yaml"
    if extra and extra.get("inverse"):
        inv, status, results, bt = extra["inverse"]
        head = (f"# Written by the Formationer: the inverse of {f['id']} (its event study moved against its claim).\n"
                f"# Rewritten whenever {f['id']} is tested; change {f['id']}, not this file.\n")
        path.write_text(head + yaml.safe_dump({**inv, "status": status, "results": results}, sort_keys=False,
                                              default_flow_style=None, width=110, allow_unicode=True), encoding="utf-8")
        write_report(root, {**inv, "status": status}, status, results, {"inverse_of": f["id"], "backtest": bt})
    elif path.exists() and inverted(load(path)):                    # a re-test no longer points the other way
        results = {**(load(path).get("results") or {}), "tested": f"{now:%Y-%m-%d}", "study_v": STUDY_V,
                   "why": f"retired: {f['id']} no longer moves the other way (tested {now:%Y-%m-%d})"}
        write_verdict(path, "rejected", results)


def mini_backtest(f: dict, tracks, start: datetime, end: datetime, cache, stop: threading.Event, backtest=None,
                  stop_atr: float = 1.0) -> dict:
    """The claim as a trade on every track, after costs; the trades pooled and clustered by their exit day.
    `cost_atr` = the round-trip costs per trade in ATR (cost in R x the stop in ATR), for the bracket (I-015).
    The tracks run one after another (a formation test is one task on one core, docs/CORES.md); each reports the
    second half of the test's progress."""
    doc = trade_doc(f, stop_atr)
    if stop.is_set():
        raise Stopped()
    if backtest is None:
        from ..backtest.run import backtest
    rs, days, cells = [], [], []
    cost, n_cost = 0.0, 0
    for k, (sym, tf) in enumerate(tracks):
        if stop.is_set():
            raise Stopped()
        out = backtest(doc, sym, tf, start, end, cache=cache)
        progress.part(len(tracks) + k + 1, 2 * len(tracks), outer=True)
        log_ = out.get("trade_log")
        rs += list(out.get("trades_r") or [])
        if log_:
            fields = out.get("trade_fields") or ["open", "exit"]
            k = fields.index("exit")
            days += [row[k][:10] for row in log_]
        else:
            days += [f"{sym}{tf}{i}" for i in range(len(out.get("trades_r") or []))]
        cells.append({"track": f"{sym}@{tf}", "trades": out.get("trades"), "r": out.get("r"), "pf": out.get("pf"),
                      "skipped": out.get("skipped"), "data_warning": out.get("data_warning")})
        if out.get("cost_r") is not None and out.get("trades"):
            cost += float(out["cost_r"]) * int(out["trades"])
            n_cost += int(out["trades"])
    return {"summary": summarize(rs, days), "cells": cells, "rs": rs, "days": days, "stop_atr": stop_atr,
            "cost_atr": cost / n_cost * stop_atr if n_cost else None}


def bracket_atr(cost_atr: float | None) -> float | None:
    """The cost-aware stop in ATR (I-015), or None when it wouldn't differ from the 1-ATR test."""
    if not cost_atr:
        return None
    w = min(BRACKET_MAX_ATR, BRACKET_COST_X * cost_atr)
    return round(w, 2) if w >= BRACKET_MIN_ATR else None


def trade_test(root: Path, data: Path, f: dict, tracks, start: datetime, end: datetime, cache, stop, backtest,
               head: str, subject: str) -> tuple[dict, str, str, dict | None]:
    """The claim as a trade (1-ATR stop) and, when that doesn't confirm it, once more with the cost-aware stop.
    Returns (the 1-ATR backtest, status, why, the bracket's numbers or None). The better verdict counts."""
    bt = mini_backtest(f, tracks, start, end, cache, stop, backtest)
    status, why = trade_verdict(root, data, bt, head, subject)
    if status == "confirmed":
        return bt, status, why, None
    w = bracket_atr(bt.get("cost_atr"))
    if w is None:
        return bt, status, why, None
    wbt = mini_backtest(f, tracks, start, end, cache, stop, backtest, stop_atr=w)
    wstatus, wwhy = trade_verdict(root, data, wbt, f"{head}, with a {w:g}-ATR stop", f"{subject}~bracket")
    s = wbt["summary"]
    br = {"stop_atr": w, "cost_atr": _r(bt["cost_atr"], 3), "trades": s["n"], "e_r": _r(s["e"], 3),
          "ci": [_r(s["ci_lo"], 3), _r(s["ci_hi"], 3)], "pf": _r(s["pf"], 2), "total_r": _r(s["total_r"], 1),
          "status": wstatus}
    if RANK[wstatus] > RANK[status]:
        return bt, wstatus, wwhy, br
    return bt, status, f"{why}; with a {w:g}-ATR stop {_f(s['e'])}R", br


def _bt_results(bt: dict, bracket: dict | None) -> dict:
    s = bt["summary"]
    out = {"trades": s["n"], "e_r": _r(s["e"], 3), "ci": [_r(s["ci_lo"], 3), _r(s["ci_hi"], 3)],
           "pf": _r(s["pf"], 2), "total_r": _r(s["total_r"], 1)}
    if bt.get("cost_atr") is not None:
        out["cost_atr"] = _r(bt["cost_atr"], 3)
    out["bracket"] = bracket or "not needed"
    return out


# ---------------- helpers ----------------
def _concat(parts: list[Events]) -> Events:
    ev = Events("all")
    for p in parts:
        for k in ("excess", "inv_excess", "fwd", "hit", "base_hit", "day", "time", "side", "regime"):
            getattr(ev, k).extend(getattr(p, k))
        ev.signals += p.signals
        ev.no_base += p.no_base
        ev.bars += p.bars
    return ev


def _tracks(ev: Events, parts: list[Events]) -> list[str]:
    return [p.track for p in parts for _ in p.excess]


def _halves(ev: Events) -> list[str]:
    """The first and the second half of the period by event time: does the edge hold in both?"""
    if not ev.time:
        return []
    mid = sorted(ev.time)[len(ev.time) // 2]
    return ["1st half" if t < mid else "2nd half" for t in ev.time]


def _groups(ev: Events, keys: list[str]) -> dict[str, dict]:
    out: dict[str, tuple[list, list]] = {}
    for k, x, d in zip(keys, ev.excess, ev.day):
        a = out.setdefault(k, ([], []))
        a[0].append(x)
        a[1].append(d)
    return {k: pooled(xs, ds) for k, (xs, ds) in out.items()}


def _r(x, d: int):
    return None if x is None else round(float(x), d)


def _f(x, d: int = 2) -> str:
    return "-" if x is None else f"{x:+.{d}f}" if d <= 2 else f"{x:.{d}f}"
