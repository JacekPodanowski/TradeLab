"""Ten years of bars for the event study, fast: the M1 month files read straight into arrays, then every
timeframe built from them the same way the bar cache builds it (strategy.synthetic.resample: D1 and H4 on the
symbol's trading day; only bars whose whole period is in the data).

BarCache.load makes a Python object per minute, which is fine for a backfill month but slow for 3.5 M
minutes per symbol. This reads the same files (data/bars/<broker>/<symbol>/M1/<yyyy-mm>.csv.gz); a cache
without them (a test double) is read through its own `load()`. Nothing is ever fetched: the Formationer
uses the history already on disk. The last few (symbol, timeframe, period) results stay in memory, because
formations share symbols and timeframes and the research worker lives long.
"""
from __future__ import annotations

import gzip
from collections import OrderedDict
from datetime import datetime, timezone

import numpy as np

from ..broker.base import TF_MINUTES
from ..strategy.series import BarSeries, data_key, split_key
from ..strategy.synthetic import resample
from ..symbols import trading_day

UTC = timezone.utc
KEEP = 16                                          # (symbol, tf, period) series kept in memory
_memo: OrderedDict = OrderedDict()


def _months(start: datetime, end: datetime):
    y, m = start.year, start.month
    while (y, m) <= (end.year, end.month):
        yield y, m
        y, m = (y + 1, 1) if m == 12 else (y, m + 1)


def m1(cache, symbol: str, start: datetime, end: datetime) -> np.ndarray:
    """M1 rows (time, open, high, low, close, volume) with open time in [start, end), oldest first."""
    a, z = start.timestamp(), end.timestamp()
    if hasattr(cache, "_arrays"):                                          # the Lab's BarCache: its parsed months
        parts = [cache._arrays(symbol, y, m) for y, m in _months(start, end)]
        rows = np.concatenate([p for p in parts if len(p)]) if any(len(p) for p in parts) else np.zeros((0, 6))
        return rows[(rows[:, 0] >= a) & (rows[:, 0] < z)]
    folder = cache.dir(symbol) if hasattr(cache, "dir") else None
    if folder is not None and folder.is_dir() and any(folder.glob("*.csv.gz")):
        parts = []
        for y, m in _months(start, end):
            p = folder / f"{y:04d}-{m:02d}.csv.gz"
            if not p.exists():
                continue
            with gzip.open(p, "rt") as fh:
                fh.readline()                                              # the header
                arr = np.fromstring(fh.read().strip().replace("\n", ","), sep=",")
            parts.append(arr.reshape(-1, 6))
        rows = np.concatenate(parts) if parts else np.zeros((0, 6))
        rows = rows[np.argsort(rows[:, 0], kind="stable")]
    else:
        bars = cache.load(symbol, "M1", start, end)
        rows = np.array([[b.time.timestamp(), b.open, b.high, b.low, b.close, b.volume] for b in bars],
                        dtype=np.float64).reshape(-1, 6)
    return rows[(rows[:, 0] >= a) & (rows[:, 0] < z)]


def series(cache, symbol: str, tfs, start: datetime, end: datetime) -> dict[str, BarSeries]:
    """{tf: BarSeries} of bars that open in [start, end) and close by `end` (never a bar reaching past it,
    so nothing after `end`, e.g. the holdout, is ever seen). Another symbol's keys ("XAGUSD:H1", a strategy that
    reads its bars: strategy/engine.py) get that symbol's bars, the same way."""
    others: dict[str, list[str]] = {}
    for k in set(tfs):
        sym, tf = split_key(k)
        if sym:
            others.setdefault(sym, []).append(tf)
    out = _series(cache, symbol, [k for k in set(tfs) if not split_key(k)[0]], start, end)
    for sym, x in sorted(others.items()):
        out.update({data_key(sym, tf): v for tf, v in _series(cache, sym, x, start, end).items()})
    return out


def _series(cache, symbol: str, tfs, start: datetime, end: datetime) -> dict[str, BarSeries]:
    tfs = sorted(set(tfs), key=lambda x: TF_MINUTES[x])
    src = str(cache.dir(symbol)) if hasattr(cache, "dir") else id(cache)
    key = lambda tf: (src, symbol, tf, start.timestamp(), end.timestamp())       # noqa: E731
    out = {tf: _memo[key(tf)] for tf in tfs if key(tf) in _memo}
    todo = [tf for tf in tfs if tf not in out]
    if todo:
        rows = m1(cache, symbol, start, end)
        base = BarSeries.from_arrays("M1", rows[:, 0], rows[:, 1], rows[:, 2], rows[:, 3], rows[:, 4], rows[:, 5])
        day = trading_day(symbol)
        z = end.timestamp()
        for tf in todo:
            s = resample(base, tf, day) if len(base) else base
            if tf != "M1" and len(s):
                ok = (s.time >= start.timestamp()) & (s.time + TF_MINUTES[tf] * 60 <= z)
                s = BarSeries.from_arrays(tf, s.time[ok], s.open[ok], s.high[ok], s.low[ok], s.close[ok], s.volume[ok])
            elif tf != "M1":
                s = BarSeries.from_arrays(tf, [], [], [], [], [], [])
            out[tf] = s
            _memo[key(tf)] = s
            while len(_memo) > KEEP:
                _memo.popitem(last=False)
    return out


def clear() -> None:
    _memo.clear()
