"""The research lanes and the core count (owner, 2026-10-06; docs/CORES.md).

All research moves forward at once, on at most `research.cores` of the Lab's cores (control/bot.yaml; 6 of 8, the
PC stays usable). The work comes in four lanes, each with its own queue (research/planners.py):

    backtests   the backfill grid: strategy backtests on 1Y / 3Y / 5Y / 10Y
    formations  the Formationer: one formation test after another
    evolver     the evolver's searches for better versions
    knowledge   tests of what we know and of our tools: research jobs (filters, placebos, cost stress, sweeps),
                the weekly evidence calibrator, the bar data check, the formation-discovery scans and the long-term
                baselines (research/baselines.py)

Core n (1-4) belongs to the n-th lane; the scheduler (research/scheduler.py) gives a free core its own lane's next
task, and another lane's only when its own queue is empty. Cores past 4 belong to no lane.
"""
from __future__ import annotations

import multiprocessing as mp
from pathlib import Path

LANES: dict[str, tuple[str, ...]] = {          # lane -> the kinds of task it runs
    "backtests": ("backfill",),
    "formations": ("formations",),
    "evolver": ("evolver",),
    "knowledge": ("jobs", "calibrate", "datacheck", "discover", "baselines"),
}
DEFAULTS = {"cores": 6}


def settings(root: Path) -> dict:
    """control/bot.yaml `research:` (cores) over the defaults."""
    from ..botcfg import bot                         # a broken file keeps the last good settings
    out = {**DEFAULTS, **(bot(root).get("research") or {})}
    out["cores"] = max(1, int(out["cores"]))
    return out


def home(n: int) -> str | None:
    """The lane core `n` (1-based) belongs to, or None for a core past the lanes."""
    names = list(LANES)
    return names[n - 1] if 1 <= n <= len(names) else None


def context():
    """forkserver on Linux (the coordinator has threads: a plain fork can deadlock), spawn elsewhere."""
    return mp.get_context("forkserver" if "forkserver" in mp.get_all_start_methods() else "spawn")
