"""Shadow outcomes of the live trades (TODO.md §3 contracts): what the first bracket alone, and the strategy
without stop or target moves, would have made, from the Lab's M1 bar cache (Part 2's backtest.shadow).

A result is only final once the cache holds the minutes it needs (the bracket filled inside the cached bars,
and they reach past the trade's exit); until then the trade has no shadow numbers, never a guessed one. Final
results are kept in data/analyzer/shadow.json, so each trade is computed once.
"""
from __future__ import annotations

import json
import logging
import os
from datetime import datetime, timedelta, timezone
from pathlib import Path

log = logging.getLogger("tradelab.analyzer")
UTC = timezone.utc
HORIZON = timedelta(days=30)             # how long the untouched bracket is followed at most
OWN_EXITS = ("TIME", "FLATTEN", "SIGNAL")  # the strategy's own exits: the no-manage position closes then too


class _CacheOnly:
    def __init__(self, name: str):
        self.name = name

    def fetch(self, symbol, tf, start, end):
        return []


def _cache(bars_root: Path):
    from ..market.bar_cache import BarCache
    names = [os.environ.get("BROKER", "").strip().lower()] + sorted(p.name for p in bars_root.glob("*") if p.is_dir())
    name = next((n for n in names if n and (bars_root / n).is_dir()), None)
    return BarCache(bars_root, _CacheOnly(name)) if name else None


def one(t: dict, cache, root: Path) -> dict | None:
    """The shadow outcomes of one clean trade, or None while the cache can't settle them."""
    from ..backtest.shadow import outcomes
    from ..execution.costs import NoCosts, costs_for
    if t["px_in"] is None or t["sl0"] is None or t["px_in"] == t["sl0"] or t["side"] not in ("long", "short"):
        return None
    start = datetime.fromtimestamp((t["t_in"].timestamp() // 60 + 1) * 60, UTC)   # the first whole minute after the fill
    covered = cache.covered_until(t["symbol"], start)
    if covered <= t["t_out"]:
        return None                                         # the cache doesn't reach the exit yet
    bars = cache.load(t["symbol"], "M1", start, min(covered, start + HORIZON))
    try:
        costs = costs_for(t["symbol"], root)
    except NoCosts:
        costs = None
    exit_ = t["exit"].removeprefix("OFFLINE_")
    got = outcomes(t["side"], t["px_in"], t["sl0"], t["tp0"], bars, t["t_out"] if exit_ in OWN_EXITS else None, costs=costs)
    if got["static_bracket_r"] is None or (got["static_bracket_exit"] == "OPEN" and covered < start + HORIZON):
        return None                                         # the bracket hasn't filled inside the cached minutes
    return {k: got[k] for k in ("static_bracket_r", "static_bracket_exit", "no_manage_r", "no_manage_exit", "stop_first")}


def fill(trades: list[dict], root: Path, data: Path) -> int:
    """Set static_bracket_r / no_manage_r on the trades that don't carry them; returns how many are known."""
    p = data / "analyzer" / "shadow.json"
    try:
        known = json.loads(p.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        known = {}
    cache = _cache(data / "bars")
    added = 0
    for t in trades:
        if t["static_bracket_r"] is not None:
            continue
        got = known.get(t["id"])
        if got is None and cache is not None:
            try:
                got = one(t, cache, root)
            except Exception:                                # one odd trade must not stop the reports
                log.exception("shadow outcomes of %s", t["id"])
                got = None
            if got is not None:
                known[t["id"]] = got
                added += 1
        if got is not None:
            t["static_bracket_r"], t["no_manage_r"] = got["static_bracket_r"], got["no_manage_r"]
    if added:
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps(known), encoding="utf-8")
    return sum(1 for t in trades if t["static_bracket_r"] is not None)
