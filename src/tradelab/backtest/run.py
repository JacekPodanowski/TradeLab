"""One callable backtest (T-07): the numbers of a backfill cell, for any strategy file or document and any dates.

    from tradelab.backtest.run import backtest
    s = backtest("strategies/index_orb/v2.tsf.yaml", "NAS100", "M15", start, end)      # or a TSF dict (a variant)
    s["r"], s["trades"], s["pf"], s["max_dd_r"], s["sd_r"], s["trades_r"], s["exits"], s["skipped"]

It does what `Backfill.run_cell` does, in one go: the warm-up bars before `start` (research.backfill.warmup_plan),
then BackfillEngine month by month with every timeframe the track reads plus M1, then `finish()`. The result
is the engine's summary plus `start`, `end`, `data_warning`, `m1_bars` (bars per month) and `days` (the UTC days
with M1 bars, as days since 1970: the swing score's zero days, evolver/score.py). Another symbol's bars a strategy
reads (`close@XAGUSD`, `symbol:`) come with the same `until`, so the holdout stays sealed for them too; a gap there
is no error (those values are unknown).

The 6-month holdout is sealed: a period ending after it begins is refused (HoldoutError). Only the backfill's
recorded `tradelab research holdout` opens it. The evolver (T-06), the Formationer (T-08) and research jobs
all call this function; its signature stays as it is. `costs` (research jobs' cost stress, tools audit A-25) sets
some of a symbol's cost values ({"NAS100": {"slippage": 7}}) over config/costs.yaml for this backtest only; the
swaps and the hourly spread factors stay the symbol's own. `noise` ({seed, block_days, until}: the climb's noise
test, T-82) runs it on a shuffled price path of the symbol instead of its real bars (evolver/noise.py).

The cached-bars rule (owner, 2026-10-06): when the bar source is away (the Trader offline, the broker disconnected
or rate limiting: 502-504) or the cache may not download (CacheOnly: a scheduler worker without a source), a gap is
not an error: the warm-up runs on the bars that are cached (a warm-up reaching before the broker's history, 2015,
has no more to give), and a month of the period runs on its cached bars; only a month with no cached M1 bar at all
raises. Each finished month is reported to research/progress.py (a scheduler worker's 10% steps and cancel point).
"""
from __future__ import annotations

import os
import tempfile
from dataclasses import replace
from datetime import datetime, timedelta, timezone
from pathlib import Path

import yaml

from ..research import progress
from ..research.backfill import (data_warning, ensure_others, holdout_start, load_plan, months, other_keys, warmup_days,
                                 warmup_plan)
from ..sync.client import TraderError, TraderUnreachable
from ..strategy.spec import load
from ..execution.costs import costs_for
from ..evolver.score import bar_days
from .engine import COSTS_V, BackfillEngine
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
             costs: dict[str, dict] | None = None, resume: dict | None = None, features: bool = False,
             noise: dict | None = None, context: bool = False, twin: bool = False) -> dict:
    """Backtest one track (symbol x timeframe) of a strategy over [start, end). `strategy_path_or_doc` is a TSF
    file or an already loaded document (e.g. an evolver variant). Returns the engine's summary
    ({r, trades, pf, max_dd_r, sd_r, trades_r, exits, skipped, ...}) plus start, end, data_warning, m1_bars, days.
    Stopped by a scheduler worker (research/progress.py) it raises Cancelled with its checkpoint (the engine state
    after the last whole month); `resume` = that checkpoint goes on from there, with the same numbers. `features`
    adds `trade_features`: per trade the meta-label features known when it opened (research/metalabel.py);
    `context` adds `trade_context`: per trade the file's `learn.context` values at its signal bar (the climb's
    invented filters, evolver/features.py); `twin` adds each trade's fill price and signal bar (TWIN_FIELDS: the
    execution job pairs a version's trades with its limit-entry variants' by signal, research/execution.py)."""
    start, end = _utc(start), _utc(end)
    if end <= start:
        raise ValueError(f"empty period: {start:%Y-%m-%d} .. {end:%Y-%m-%d}")
    sealed = holdout_start(datetime.now(UTC))
    if end > sealed:
        raise HoldoutError(f"the period ends {end:%Y-%m-%d}, after the holdout begins ({sealed:%Y-%m-%d}): "
                           "the last 6 full months are sealed (docs/EVOLUTION.md)")
    cache = cache if cache is not None else default_cache()
    if noise:
        from ..evolver.noise import noise_cache
        cache = noise_cache(cache, symbol, noise)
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
        out = _run(path, doc, symbol, tf, start, end, cache, (costs or {}).get(symbol), resume, context, twin)
        if features:
            from ..research.metalabel import trade_features
            out["trade_features"] = trade_features(cache, symbol, tf, start, end, out["trade_log"])
        return out
    finally:
        if temp:
            path.unlink(missing_ok=True)


def replay(strategy_path: Path, symbol: str, tf: str, start: datetime, end: datetime, cache) -> dict:
    """The demo Trader's own days backtested, to compare its trades with their backtest twins (analyzer/twin.py,
    T-155). The same steps as backtest(), but the days are inside the sealed holdout, which only this execution check
    may read: it is never a trial, never a strategy's score and never recorded; its report shows only how far the
    demo's trades are from their twins. Each trade row also carries its fill price and signal bar (TWIN_FIELDS)."""
    start, end = _utc(start), _utc(end)
    if end <= start:
        raise ValueError(f"empty period: {start:%Y-%m-%d} .. {end:%Y-%m-%d}")
    path = Path(strategy_path)
    return _run(path, load(path), symbol, tf, start, end, cache, twin=True)


def _run(path: Path, doc: dict, symbol: str, tf: str, start: datetime, end: datetime, cache,
         stress: dict | None = None, resume: dict | None = None, context: bool = False, twin: bool = False) -> dict:
    # the same steps as research.backfill.Backfill.run_cell; its checkpoint only when a scheduler worker stops it
    engine = BackfillEngine()
    if stress:                                  # the engine drops a symbol's extra when its costs are overridden
        c = costs_for(symbol)
        c = replace(c, **{k: float(stress.get(k, getattr(c, k))) for k in ("spread", "commission", "slippage")})
        engine = BackfillEngine(costs={symbol: c}, extra={symbol: extra_for(symbol)})
    engine.twin = twin
    plan = warmup_plan(doc, symbol, tf)
    others = other_keys(plan)                                 # another symbol's bars ("XAGUSD:H1"), same `until`
    tfs = sorted((set(plan) - set(others)) | {"M1"})
    chunks = months(start, end)
    if resume and resume.get("costs_v") == COSTS_V and resume.get("months") == len(chunks):
        state, m1_bars, first = resume["state"], dict(resume["m1_bars"]), int(resume["month"])
        days = set(resume.get("days") or [])
        state["path"] = str(path)                          # a variant's document is written to a new temp file
        engine._track(str(path), symbol, tf, doc)
    else:
        w0 = start - timedelta(days=warmup_days(plan))
        ensure(cache, symbol, tf, w0, start, warmup=True)
        multi = getattr(cache, "load_rows_multi", None)       # the warm-up's months read once for every timeframe
        got = multi(symbol, [x for x in plan if x not in others], w0, start, until=end) if multi else \
            {x: _load(cache, symbol, x, w0, start, until=end) for x in plan if x not in others}
        if others:
            ensure_others(cache, plan, w0, start)
            got.update(load_plan(cache, symbol, others, w0, start, until=end))
        warm = {x: got[x][-n:] for x, n in plan.items()}
        state, m1_bars, first = engine.start(path, symbol, tf, start, end, warm, context=context), {}, 0
        days = set()
    for i in range(first, len(chunks)):
        m0, m1 = chunks[i]
        ensure(cache, symbol, tf, m0, min(m1 + timedelta(days=1), end))     # a D1 bar opening on the last evening
        multi = getattr(cache, "load_rows_multi", None)
        month = multi(symbol, tfs, m0, m1, until=end) if multi else {x: _load(cache, symbol, x, m0, m1, until=end) for x in tfs}
        if others:
            ensure_others(cache, plan, m0, min(m1 + timedelta(days=1), end))
            month.update(load_plan(cache, symbol, others, m0, m1, until=end))
        m1_bars[f"{m0:%Y-%m}"] = len(month["M1"])                          # the same minutes as before
        days |= bar_days(month["M1"])                                      # the swing score's days (T-119)
        state = engine.run_month(state, month)
        if i + 1 < len(chunks):
            try:
                progress.part(i + 1, len(chunks))
            except progress.Cancelled:                    # stopped: save the place, the next run goes on from it
                raise progress.Cancelled({"month": i + 1, "months": len(chunks), "state": state, "m1_bars": m1_bars,
                                          "days": sorted(days), "costs_v": COSTS_V}) from None
        else:
            with progress.shielded():
                progress.part(i + 1, len(chunks))
    return {**engine.finish(state), "start": start.isoformat(), "end": end.isoformat(), **({"stress": stress} if stress else {}),
            "data_warning": data_warning(m1_bars), "m1_bars": m1_bars, "days": sorted(days)}


def _load(cache, symbol: str, tf: str, a: datetime, b: datetime, until: datetime | None = None):
    """The bars as rows (BarCache.load_rows, the fast path) when the cache has them, else as Bars."""
    rows = getattr(cache, "load_rows", None)
    return rows(symbol, tf, a, b, until=until) if rows else cache.load(symbol, tf, a, b, until=until)


def ensure(cache, symbol: str, tf: str, a: datetime, b: datetime, warmup: bool = False) -> None:
    """Fill the cache's gaps in [a, b) from its source; the cached-bars rule (above) when it can't."""
    try:
        cache.ensure(symbol, tf, a, b)
    except (TraderUnreachable, TraderError, LookupError) as err:
        if isinstance(err, TraderError) and err.status not in (502, 503, 504):
            raise
        if not warmup and not cache.load(symbol, "M1", a, b):
            raise


def _utc(t: datetime) -> datetime:
    return t.replace(tzinfo=UTC) if t.tzinfo is None else t.astimezone(UTC)
