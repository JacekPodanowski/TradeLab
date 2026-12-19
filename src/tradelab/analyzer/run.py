"""One analyzer run: journal -> clean -> metrics -> findings -> results/ and the panel's tables.

    run(root, engine, kind="brief")    every 4 h: results/BRIEF.md + the panel's tables
    run(root, engine, kind="nightly")  also SUMMARY, REVIEW, HEALTH, families/, data/*.csv, the weekly copy

NEEDS_ACTION is computed here, never guessed (docs/REPORTS.md): the run keeps the flags and review items it
reported in data/analyzer/state.json, so the next BRIEF knows what is new.
"""
from __future__ import annotations

import json
import logging
import os
import re
import shutil
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path


from . import charts, costs, evolution, invert, load, panel, reports, segments, shadow, twin
from . import evidence as evidence_report           # NOTE T-19
from . import jobs as jobs_report
from .clean import clean_trades, iso, open_positions
from .flags import flags as find_flags, review as find_review
from .health import GAP_E_MIN_S, health
from .metrics import build
from ..formations.report import brief as formations_brief                  # NOTE T-08

log = logging.getLogger("tradelab.analyzer")
UTC = timezone.utc
WINDOW = timedelta(hours=4)
BRIEF_KEEP_DAYS = 30
WINDOW_LOSS_R = -10.0


def _write(p: Path, text: str) -> None:
    p.parent.mkdir(parents=True, exist_ok=True)
    tmp = p.with_name(f".{p.name}.tmp")
    tmp.write_text(text, encoding="utf-8")
    os.replace(tmp, p)


def _state(p: Path) -> dict:
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}


def flag_key(f: dict) -> str:
    return f"{f['code']}:{f['item']}"


def jobs(root: Path, data: Path, a: datetime, b: datetime) -> dict:
    """Research jobs answered or refused in the window, waiting, what the research worker runs now, the backfill
    cells finished in the window, and the bar cache's freshness (analyzer/jobs.py, T-07)."""
    return jobs_report.status(root, data, a, b)


def needs_action(m, new_flags, open_items, state, window_trades, kill_dd, dd, job) -> list[str]:
    """The WHY lines; empty = NEEDS_ACTION no (the rules in docs/REPORTS.md)."""
    why = []
    for f in new_flags:
        if f["code"].startswith(("E-", "W-")):
            where = "HEALTH.md#gaps" if f["code"] == "E-GAP" else "SUMMARY.md#flags"
            why.append(f"new {f['code']} {f['item']}: {f['detail']} → {where}")
    hw = m.health.get("window") or {}
    long_gaps = [g for g in hw.get("gaps") or [] if g["duration_s"] > GAP_E_MIN_S]
    if long_gaps:
        why.append(f"{len(long_gaps)} gap(s) over 30 min in the window → HEALTH.md#gaps")
    errs = sum(e["count"] for e in hw.get("errors") or [])
    if errs:
        codes = ", ".join(e["code"] for e in (hw.get("errors") or [])[:3])
        why.append(f"{errs} errors in the window ({codes}) → HEALTH.md#errors")
    if kill_dd and dd is not None and dd > 0.5 * kill_dd:
        why.append(f"drawdown {dd:.1f}% is over half the kill limit {kill_dd:g}% → HEALTH.md")
    why += job.get("why") or [f"job done {j} → jobs/{j}.md" for j in job["done"]]    # NOTE T-07: + refused, stale bars
    known = set(state.get("review_ids") or [])
    for it in open_items:
        if it["id"] not in known:
            why.append(f"new review item {it['title']} → REVIEW.md")
    r = sum(t["r"] for t in window_trades)
    if r < WINDOW_LOSS_R:
        why.append(f"R {r:+.1f} in the window (below {WINDOW_LOSS_R:.0f}R) → SUMMARY.md#leaderboard")
    return why


def _peak_history(p: Path, now: datetime, kind: str, peak: int, keep: int = 90) -> None:
    """One line per run (time, kind, own peak MB), the last `keep` kept: a peak that grows from night to night is a leak."""
    try:
        old = p.read_text(encoding="utf-8").splitlines() if p.exists() else []
        line = json.dumps({"at": iso(now), "kind": kind, "peak_mb": peak})
        _write(p, "\n".join([*old, line][-keep:]) + "\n")
    except OSError:
        log.warning("analyzer: could not write the peak history", exc_info=True)


def _archive_brief(results: Path, now: datetime) -> None:
    """The previous BRIEF.md moves to history/brief/ (named after its own stamp); copies older than
    BRIEF_KEEP_DAYS are removed."""
    cur = results / "BRIEF.md"
    hist = results / "history" / "brief"
    if cur.exists():
        m = re.match(r"# BRIEF (\d{4}-\d{2}-\d{2})T(\d{2}):(\d{2})Z", cur.read_text(encoding="utf-8"))
        name = f"{m[1]}T{m[2]}{m[3]}Z.md" if m else f"{now:%Y-%m-%dT%H%M}Z-prev.md"
        hist.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(cur, hist / name)
    cutoff = (now - timedelta(days=BRIEF_KEEP_DAYS)).strftime("%Y-%m-%d")
    for p in hist.glob("*.md") if hist.is_dir() else []:
        if p.name[:10] < cutoff:
            p.unlink()


def backtest_tables(root: Path, data: Path, out: Path, fresh: bool = True) -> dict:
    """{rows, versions, invert, judged}: the backfill cells' tables (metrics.backtest_rows / backtest_versions) and
    the invert screen, worked out one version at a time so only one version's trade logs are held at once (T-162).
    The nightly run (`fresh`) works them out and keeps them in data/analyzer/backtests.json; a BRIEF reuses that copy
    (reading every cell every 4 h was the analyzer's biggest load), working them out only when there is none."""
    p = out / "backtests.json"
    if not fresh:
        try:
            got = json.loads(p.read_text(encoding="utf-8"))
            if all(k in got for k in ("rows", "versions", "invert", "judged")):
                return got
        except (OSError, ValueError, AttributeError):
            pass
    from ..backtest.engine import COSTS_V
    from ..evidence import gate
    from .metrics import backtest_rows, backtest_versions
    g = gate("screen.invert", root, data)
    rows, versions, inv, judged = [], [], [], []
    for cs in load.backtest_groups(data, costs_v=COSTS_V):     # old cost model: left out while it reruns
        rows += backtest_rows(cs)
        versions += backtest_versions(cs)
        inv += invert.strategy_candidates(root, data, cs, judged, g=g)
        del cs                                                 # this version's trade logs go before the next is read
    got = {"rows": rows, "versions": versions, "invert": sorted(inv, key=lambda x: -(x["flip_r"] or 0)),
           "judged": judged}
    _write(p, json.dumps(got, default=str))
    return got


def run(root: Path, engine, kind: str = "nightly", now: datetime | None = None, data: Path | None = None) -> dict:
    t0 = time.monotonic()
    from ..research.memory import own_peak_mb, reset_peak
    peak_reset = reset_peak()                                  # this run's own peak goes into run.json (T-162)
    now = (now or datetime.now(UTC)).astimezone(UTC).replace(microsecond=0)
    data = data or root / "data"
    results = root / "results"
    out = data / "analyzer"

    j = load.journal(engine, since=iso(now - timedelta(days=30)), signals_since=iso(now - timedelta(days=twin.TWIN_DAYS)))
    trades, dropped = clean_trades(j.trades)
    shadow.fill(trades, root, data)
    segments.tag(trades, data)                                # NOTE T-10: MFE/MAE, vol_reg, trend_reg per trade
    open_ = open_positions(j.opens, j.trades)
    lib, pf = load.library(root), load.portfolio(root)
    from ..botcfg import bot as read_bot
    bot = read_bot(root)
    risk = (bot or {}).get("risk") or {}
    cap = int(((load.evolution(root).get("limits") or {}).get("max_variants_per_family")) or 10)
    kill_dd = load.safety(root).get("kill_drawdown_pct")
    bt = backtest_tables(root, data, out, fresh=kind == "nightly")
    m = build(trades, dropped, open_, j.equity, lib, pf, load.model_costs(root), [], now,
              mode=str((bot or {}).get("mode") or "demo"), cap_max=cap,
              risk_per_trade=risk.get("per_trade") if risk.get("mode", "fixed_money") == "fixed_money" else None,
              bt=(bt["rows"], bt["versions"]))
    m.hash_changed, m.registry = j.hash_changed, j.variants
    m.health = health(j.events, j.equity, j.orders, trades, j.opens, start=now - timedelta(days=7))
    m.health["window"] = health(j.events, j.equity, j.orders, trades, j.opens, start=now - WINDOW)
    m.health["journal"] = {"versions": len({v["strategy"] for v in j.variants})}
    m.flags = find_flags(m, j.decisions, j.events, j.variants)
    m.review = find_review(m)
    m.evolution = evolution.load(data, now)                   # NOTE T-06: the evolver's events for BRIEF/SUMMARY
    m.findings = segments.findings(trades, segments.variants_tried(data, lib))    # NOTE T-10: segment findings

    state_p = out / "state.json"
    state = _state(state_p)
    known = set(state.get("flags") or [])
    new_flags = [f for f in m.flags if flag_key(f) not in known]
    open_items = [it for it in m.review if not it["decision"]]
    a = now - WINDOW
    job = jobs(root, data, a, now)
    m.health["bars"], m.health["topup"] = job.get("bars"), job.get("topup")        # NOTE T-07: HEALTH ## BAR DATA
    m.health["lab"] = job.get("lab")                                              # HEALTH ## LAB (VPS plan phase 4)
    dd = reports.drawdown_pct(j.equity)
    why = needs_action(m, new_flags, open_items, state, [t for t in trades if a < t["t_out"] <= now], kill_dd, dd, job)
    why += evolution.why_lines(m.evolution, a, now)          # NOTE T-06: new / promote / retire / cap
    job["forms"], forms_why = formations_brief(root, a, now)    # NOTE T-08: the FORMS line, a confirmed formation wakes the Executor
    why += forms_why
    m.evidence = evidence_report.load(root, data)              # NOTE T-19: the EVIDENCE line, a calibrator move wakes the Executor
    job["evidence"] = evidence_report.brief_line(m.evidence)
    why += evidence_report.why_lines(m.evidence, a, now)
    inv_s, inv_f = bt["invert"], invert.formation_candidates(root, data)   # NOTE T-22
    _write(results / "data" / "invert.csv", invert.judged_csv(bt["judged"]))    # every version judged, for cloud sessions (T-29)
    job["invert"] = invert.brief_line(inv_s, inv_f) if inv_s or inv_f else None
    inv_ids = sorted([c["variant"] for c in inv_s] + [f"formation:{f['formation']}" for f in inv_f])
    why += [f"invert candidate {x} → BRIEF INVERT line (I-012)" for x in inv_ids
            if x not in set(state.get("invert") or [])]         # a new candidate wakes the Executor once

    _archive_brief(results, now)
    _write(results / "BRIEF.md", reports.brief(m, (a, now), why, new_flags, j.equity, kill_dd, job))
    written = ["BRIEF.md"]
    if kind == "nightly":
        _write(results / "SUMMARY.md", reports.summary(m, j.equity))
        _write(results / "REVIEW.md", reports.review(m))
        _write(results / "HEALTH.md", reports.health(m))
        _write(results / "data" / "trades.csv", reports.trades_csv(m))
        _write(results / "data" / "variants.csv", reports.variants_csv(m))
        _write(results / "data" / "backtests.csv", reports.backtests_csv(m))
        _write(results / "data" / "findings.csv", reports.findings_csv(m))                  # NOTE T-10
        measured = costs.measure(j.opens, j.trades, root, j.drifts)                       # T-157, A-25: the measured costs
        _write(results / "COSTS.md", costs.report(measured, now))
        _write(results / "data" / "costs_measured.csv", costs.csv_text(measured))
        try:                                                           # T-155: each demo trade beside its twin
            t_rows, t_pairs = twin.run(root, data, trades, j.decisions, j.variants, now, versions=bt["versions"])
            _write(results / "TWIN.md", twin.report(t_rows, now))
            _write(results / "data" / "twin.csv", twin.csv_text(t_pairs))
        except Exception:                                              # the other reports still go out
            log.exception("analyzer: the twin check")
        adir = root / "strategies" / "archive"                         # archived families: their reports stay frozen
        arch = {d.name for d in adir.iterdir() if d.is_dir()} if adir.is_dir() else set()   # in archive/ (archive.py)
        charts.write(results, {f: [t for t in trades if t["family"] == f] for f in {t["family"] for t in trades} - arch})  # NOTE T-10
        fams = sorted(({s["family"] for s in m.variants.values()} | {b["family"] for b in m.backtests if b["n"]}) - arch)
        for fam in fams:
            _write(results / "families" / f"{fam}.md", reports.family(m, fam))
        for p in (results / "families").glob("*.md") if (results / "families").is_dir() else []:
            if p.stem not in fams:
                p.unlink()
        week = now.isocalendar()
        wk = results / "history" / f"{week[0]}-W{week[1]:02d}"
        wk.mkdir(parents=True, exist_ok=True)
        for name in ("SUMMARY.md", "REVIEW.md", "HEALTH.md"):
            shutil.copyfile(results / name, wk / name)
        written += ["SUMMARY.md", "REVIEW.md", "HEALTH.md", "COSTS.md", "TWIN.md", "data/*.csv", f"families/ ({len(fams)})"]

    info = {"at": iso(now), "kind": kind, "trades": len(trades), "open": len(open_), "flags": len(m.flags),
            "needs_action": bool(why), "written": written, "error": False, "duration_s": round(time.monotonic() - t0, 2)}
    if kind == "nightly":
        info["last_nightly"] = iso(now)
    if peak_reset and (peak := own_peak_mb()):
        info["peak_mb"] = peak                                 # the next run waits for this much free (service.py)
        _peak_history(out / "peaks.jsonl", now, kind, peak)   # night-to-night growth shows here (VPS report 2026-12-19)
    panel.write(m, out, {**_state(out / "run.json"), **info})
    _write(state_p, json.dumps({"at": iso(now), "flags": sorted(flag_key(f) for f in m.flags),
                                "review_ids": sorted(it["id"] for it in open_items), "invert": inv_ids}, indent=1))
    log.info("analyzer %s: %d trades, %d flags, needs_action=%s (%.1fs)", kind, len(trades), len(m.flags), bool(why),
             info["duration_s"])
    return {**info, "why": why}
