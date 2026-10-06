"""Candidates (owner, 2026-10-06): a strategy version profitable in every backfill period is a candidate for a good
strategy, so it gets its two tests at once, without waiting for an agent:

    auto-placebo-<family>-v<N>.yaml   job: placebo, 5Y and 10Y: does its direction beat a coin at the same moments?
    auto-stress-<family>-v<N>.yaml    job: backtest, 5Y and 10Y, at STRESS_X times the model's slippage on every
                                      symbol it trades (tools audit A-25: real fills were worse than modelled)

A candidate (results/BACKFILL.md, its first table): all four periods 1Y / 3Y / 5Y / 10Y finished with a total R
above 0, and at least archive.rule's min_trades from 3Y on. The research worker writes the two job files into
control/jobs/ (every 10 minutes, beside the knowledge results); the jobs lane runs them on the next free cores and
the Lab publishes the files with their answers (results/jobs/). A version already covered is skipped: an auto file
of that name, or any job of the same kind naming it (placebo; a backtest with `costs:`), so an agent's own job
counts. Nothing is ever rewritten: a job file stays as the record of what was asked.
"""
from __future__ import annotations

import logging
from pathlib import Path

import yaml

from ..archive import CELL, PERIODS, ROW, rule

log = logging.getLogger("tradelab.candidates")
STRESS_X = 3                     # the stress multiplies the model's slippage (index_orb's break-even was ~3-4x)
JOB_PERIODS = ["5Y", "10Y"]


def candidates(root: Path) -> list[str]:
    """family@vN of every version profitable in all four backfill periods (results/BACKFILL.md)."""
    root = Path(root)
    bf = root / "results" / "BACKFILL.md"
    mt = rule(root)["min_trades"]
    out, seen = [], False
    for line in (bf.read_text(encoding="utf-8").splitlines() if bf.exists() else []):
        m = ROW.match(line)
        if not m:
            if line.startswith("## ") and seen:
                break                                    # only the first table
            continue
        seen = True
        cells = [CELL.search(c) for c in m["cells"].split("|")]
        if len(cells) < len(PERIODS) or not all(cells[:len(PERIODS)]):
            continue                                     # a period not finished
        ok = all(float(c["t"]) > 0 and (p == "1Y" or int(c["n"]) >= mt) for p, c in zip(PERIODS, cells))
        if ok and (root / "strategies" / m["fam"] / f"v{m['v']}.tsf.yaml").exists():
            out.append(f"{m['fam']}@v{m['v']}")
    return out


def _covered(root: Path) -> dict[str, set[str]]:
    """{"placebo": versions with a placebo job, "stress": versions with a cost-stressed backtest}."""
    out = {"placebo": set(), "stress": set()}
    for p in sorted((Path(root) / "control" / "jobs").glob("*.yaml")):
        try:
            doc = yaml.safe_load(p.read_text(encoding="utf-8")) or {}
        except (OSError, yaml.YAMLError):
            continue
        names = doc.get("strategies") or doc.get("target") or []
        names = {names} if isinstance(names, str) else set(names)
        if doc.get("job") == "placebo":
            out["placebo"] |= names
        elif doc.get("job") == "backtest" and doc.get("costs"):
            out["stress"] |= names
    return out


def _stressed(root: Path, symbols: list[str]) -> dict[str, dict]:
    costs = (yaml.safe_load((Path(root) / "config" / "costs.yaml").read_text(encoding="utf-8")) or {}).get("symbols") or {}
    out = {}
    for s in symbols:
        slip = float((costs.get(s) or {}).get("slippage") or 0)
        if slip > 0:
            out[s] = {"slippage": round(slip * STRESS_X, 10)}
    return out


def write_jobs(root: Path) -> list[str]:
    """Write the missing placebo and stress jobs of every candidate; returns the job ids written."""
    from ..symbols import active_symbols, is_active
    root = Path(root)
    jdir = root / "control" / "jobs"
    covered = _covered(root)
    active = active_symbols(root)
    written = []
    for name in candidates(root):
        fam, ver = name.split("@v")
        sdoc = yaml.safe_load((root / "strategies" / fam / f"v{ver}.tsf.yaml").read_text(encoding="utf-8")) or {}
        syms = [s for s in (sdoc.get("market") or {}).get("symbols") or [] if is_active(s, active)]
        why = (f"# Written by the Lab (research/candidates.py; owner, 2026-10-06): {name} is profitable in every\n"
               f"# backfill period (results/BACKFILL.md), a candidate for a good strategy, so it is tested at once.\n")
        jobs = []
        if name not in covered["placebo"]:
            jobs.append((f"auto-placebo-{fam}-v{ver}", {
                "job": "placebo", "question": f"Does {name}'s direction beat a random direction at the same moments "
                                              f"and distances?",
                "strategies": [name], "periods": JOB_PERIODS, "draws": 2000}))
        stress = _stressed(root, syms)
        if name not in covered["stress"] and stress:
            jobs.append((f"auto-stress-{fam}-v{ver}", {
                "job": "backtest", "question": f"Does {name} keep its result at {STRESS_X} times the model's slippage?",
                "strategies": [name], "periods": JOB_PERIODS, "costs": stress}))
        for jid, doc in jobs:
            p = jdir / f"{jid}.yaml"
            if p.exists():
                continue
            jdir.mkdir(parents=True, exist_ok=True)
            p.write_text(why + yaml.safe_dump(doc, sort_keys=False, allow_unicode=True), encoding="utf-8")
            written.append(jid)
    if written:
        log.info("candidates: jobs written %s", written)
    return written
