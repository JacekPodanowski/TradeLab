"""One callable backtest (T-07): the numbers of a backfill cell, for any strategy file or document and any dates.

    from tradelab.backtest.run import backtest
    s = backtest("strategies/index_orb/v2.tsf.yaml", "NAS100", "M15", start, end)      # or a TSF dict (a variant)
    s["r"], s["trades"], s["pf"], s["max_dd_r"], s["sd_r"], s["trades_r"], s["exits"], s["skipped"]

It does what `Backfill.run_cell` does, in one go: the warm-up bars before `start` (research.backfill.warmup_plan),
then BackfillEngine month by month with every timeframe the track reads plus M1, then `finish()`. The result
is the engine's summary plus `start`, `end`, `data_warning` and `m1_bars` (bars per month).

The 6-month holdout is sealed: a period ending after it begins is refused (HoldoutError). Only the backfill's
recorded `tradelab research holdout` opens it. The evolver (T-06), the Formationer (T-08) and research jobs
all call this function; its signature stays as it is. `costs` (research jobs' cost stress, tools audit A-25) sets
some of a symbol's cost values ({"NAS100": {"slippage": 7}}) over config/costs.yaml for this backtest only; the
swaps and the hourly spread factors stay the symbol's own.
"""
from __future__ import annotations

import os
import tempfile
from datetime import datetime, timedelta, timezone
from pathlib import Path

import yaml

from ..research.backfill import data_warning, holdout_start, months, warmup_days, warmup_plan
from ..strategy.spec import load
from ..execution.costs import Costs, costs_for
from .engine import BackfillEngine
from .extra import extra_for

UTC = timezone.utc


class HoldoutError(ValueError):
    """The period reaches into the sealed last 6 months."""


class CacheOnly:
    """A bar source for a cache that must not download: every fetch is refused (the range isn't cached)."""

    def __init__(self, name: str):
        self.name = name

    def fetch(self, symbol, tf, start, end):
        raise LookupError(f"{symbol} M1 {start:%Y-%m-%d %H:%M} .. {end:%Y-%m-%d %H:%M} is not in the bar cache "
                          "(scripts/history_download.py fills it)")


def default_cache(root: Path | None = None, data: Path | None = None):
    """The Lab's bar cache: with its bar source when one is configured (research worker rules), else cache only."""
    from ..market.bar_cache import BarCache
    from ..paths import data_dir, repo_root
    from ..research.worker import make_cache_factory
    root, data = root or repo_root(), data or data_dir()
    try:
        cache = make_cache_factory(root, data)()
    except Exception:                                      # no Trader, no login: the cache on disk is enough
        cache = None
    if cache is not None:
        return cache
    name = os.environ.get("BROKER", "").strip()
    if not name:
        dirs = [p.name for p in (data / "bars").glob("*") if p.is_dir()]
        if len(dirs) != 1:
            raise LookupError(f"no bar cache to read: set BROKER (found {dirs or 'nothing'} in {data / 'bars'})")
        name = dirs[0]
    return BarCache(data / "bars", CacheOnly(name))


def backtest(strategy_path_or_doc, symbol: str, tf: str, start: datetime, end: datetime, cache=None,
             costs: dict[str, dict] | None = None) -> dict:
    """Backtest one track (symbol x timeframe) of a strategy over [start, end). `strategy_path_or_doc` is a TSF
    file or an already loaded document (e.g. an evolver variant). Returns the engine's summary
    ({r, trades, pf, max_dd_r, sd_r, trades_r, exits, skipped, ...}) plus start, end, data_warning, m1_bars."""
    start, end = _utc(start), _utc(end)
    if end <= start:
        raise ValueError(f"empty period: {start:%Y-%m-%d} .. {end:%Y-%m-%d}")
    sealed = holdout_start(datetime.now(UTC))
    if end > sealed:
        raise HoldoutError(f"the period ends {end:%Y-%m-%d}, after the holdout begins ({sealed:%Y-%m-%d}): "
                           "the last 6 full months are sealed (docs/EVOLUTION.md)")
    cache = cache if cache is not None else default_cache()
    if isinstance(strategy_path_or_doc, dict):
        doc = strategy_path_or_doc
        fd, name = tempfile.mkstemp(prefix="tl-bt-", suffix=".tsf.yaml")
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            yaml.safe_dump(doc, f, sort_keys=False)
        path, temp = Path(name), True
    else:
        path, temp = Path(strategy_path_or_doc), False
        doc = load(path)
    try:
        return _run(path, doc, symbol, tf, start, end, cache, (costs or {}).get(symbol))
    finally:
        if temp:
            path.unlink(missing_ok=True)


def _run(path: Path, doc: dict, symbol: str, tf: str, start: datetime, end: datetime, cache,
         stress: dict | None = None) -> dict:
    # the same steps as research.backfill.Backfill.run_cell (without its checkpoints)
    engine = BackfillEngine()
    if stress:                                  # the engine drops a symbol's extra when its costs are overridden
        c = costs_for(symbol)
        c = Costs(symbol, **{k: float(stress.get(k, getattr(c, k))) for k in ("spread", "commission", "slippage")})
        engine = BackfillEngine(costs={symbol: c}, extra={symbol: extra_for(symbol)})
    plan = warmup_plan(doc, symbol, tf)
    tfs = sorted(set(plan) | {"M1"})
    w0 = start - timedelta(days=warmup_days(plan))
    cache.ensure(symbol, tf, w0, start)
    warm = {x: cache.load(symbol, x, w0, start, until=end)[-n:] for x, n in plan.items()}
    state = engine.start(path, symbol, tf, start, end, warm)
    m1_bars = {}
    for m0, m1 in months(start, end):
        cache.ensure(symbol, tf, m0, min(m1 + timedelta(days=1), end))      # a D1 bar opening on the last evening
        m1_bars[f"{m0:%Y-%m}"] = len(cache.load(symbol, "M1", m0, m1))
        state = engine.run_month(state, {x: cache.load(symbol, x, m0, m1, until=end) for x in tfs})
    return {**engine.finish(state), "start": start.isoformat(), "end": end.isoformat(), **({"stress": stress} if stress else {}),
            "data_warning": data_warning(m1_bars), "m1_bars": m1_bars}


def _utc(t: datetime) -> datetime:
    return t.replace(tzinfo=UTC) if t.tzinfo is None else t.astimezone(UTC)
