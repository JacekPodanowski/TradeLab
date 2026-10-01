"""L6 The evolver (README Phase 3; docs/EVOLUTION.md is the spec): new versions of a strategy inside its
`evolution` limits, tested walk-forward on the Lab's history, and promote / retire on the live demo results.

    step(root, data, stop) -> str | None     one unit of work (one backtest, or one decision); None = nothing to do

The research worker calls `step` in its rotation. Modules:
    search.py     the search: parent → candidates → combo → neighbours → out of sample → deploy
    variants.py   the changes the evolver may make (tune params, optional filters) and applying them
    stats.py      the evidence rule, the day-clustered difference, Benjamini-Hochberg, the bootstrap
    lifecycle.py  promote / retire on the live trades (results/data/trades.csv)
    portfolio.py  the one writer of control/portfolio.yaml
    deploy.py     strategies/<family>/v<N+1>.tsf.yaml with its lineage, validated
    store.py      data/evolver/: state, the registry of every variant tried, events, backtest results
    report.py     results/EVOLVER.md: what it did, for cloud sessions (T-43)
"""
from __future__ import annotations

from pathlib import Path


def step(root: Path, data: Path, stop=None, *, now=None, backtest_fn=None, cache=None) -> str | None:
    from .search import Evolver
    return Evolver(root, data, now=now, backtest_fn=backtest_fn, cache=cache).step(stop)


__all__ = ["step"]
