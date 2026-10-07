"""Deterministic synthetic bars for validation runs and tests (no broker, no network).

A random walk per minute with a daily volatility cycle, built as M1 and resampled to every timeframe the
same way the bar cache does (D1 and H4 on the symbol's trading day), so indicators, sessions and context
timeframes all get realistic input. The week is the real one: FX, metals, indices and oil trade from Sunday
to Friday at the trading day's close (17:00 New York), so the Sunday-evening open is in the data (A-09);
crypto trades every day.
"""
from __future__ import annotations

from datetime import datetime, timezone

import numpy as np

from ..broker.base import TF_MINUTES
from ..symbols import trading_day
from .series import BarSeries, _offset, local_time

UTC = timezone.utc
# rough price level and digits per logical symbol (the broker's SymbolInfo replaces these in real runs)
LEVEL = {"XAUUSD": (2400.0, 2), "XAGUSD": (30.0, 3), "US30": (40000.0, 1), "NAS100": (19000.0, 1),
         "US500": (5500.0, 1), "GER40": (18500.0, 1), "UK100": (8200.0, 1), "EU50": (4900.0, 1),
         "BTCUSD": (60000.0, 2), "ETHUSD": (3000.0, 2), "XTIUSD": (75.0, 2),
         "XRPUSD": (2.5, 4), "SOLUSD": (150.0, 2), "XMRUSD": (300.0, 2)}
CRYPTO = {"BTCUSD", "ETHUSD", "XRPUSD", "SOLUSD", "XMRUSD"}


def units(symbol: str) -> tuple[float, int, float, float]:
    """(price level, digits, point, pip) for a logical symbol."""
    if symbol in LEVEL:
        level, digits = LEVEL[symbol]
        point = 10.0 ** -digits
        return level, digits, point, point * 10
    jpy = symbol.endswith("JPY")
    digits = 3 if jpy else 5
    point = 10.0 ** -digits
    return (150.0 if jpy else 1.1), digits, point, point * 10


def m1(symbol: str, days: int = 30, seed: int = 7, start: datetime | None = None) -> BarSeries:
    start = start or datetime(2026, 3, 2, tzinfo=UTC)                  # a Monday
    level, digits, point, _ = units(symbol)
    n = days * 1440
    t = start.timestamp() + 60.0 * np.arange(n)
    if symbol in CRYPTO:
        keep = np.ones(n, dtype=bool)
    else:                                                  # closed from Friday's day close to Sunday's
        close, tz = trading_day(symbol)
        lt = local_time(t, tz)
        keep = ~(((lt.weekday == 4) & (lt.minute >= close)) | (lt.weekday == 5) | ((lt.weekday == 6) & (lt.minute < close)))
    t = t[keep]
    rng = np.random.default_rng(seed)
    minute = (t % 86400) // 60
    vol = level * 0.00012 * (0.6 + 0.8 * np.exp(-((minute - 13 * 60) / 180.0) ** 2))   # busier around 13:00 UTC
    steps = rng.standard_normal(len(t)) * vol
    close = level + np.cumsum(steps)
    open_ = np.concatenate(([level], close[:-1]))
    wick = np.abs(rng.standard_normal((2, len(t)))) * vol * 0.5
    high = np.maximum(open_, close) + wick[0]
    low = np.minimum(open_, close) - wick[1]
    r = lambda x: np.round(x, digits)                                   # noqa: E731
    spread = np.full(len(t), level * 0.00005)
    return BarSeries.from_arrays("M1", t, r(open_), r(high), r(low), r(close), rng.integers(1, 30, len(t)), spread)


def resample(s: BarSeries, tf: str, day: tuple[int, str] | None = None) -> BarSeries:
    """`tf` bars from `s`; D1 and H4 follow the trading day `day` = (closing minute, time zone) when given."""
    if tf == s.tf:
        return s
    step = TF_MINUTES[tf] * 60
    if day is not None and tf in ("H4", "D1"):
        close, tz = day
        hours = (s.time // 3600).astype(np.int64)
        uniq, inv = np.unique(hours, return_inverse=True)
        off = np.array([_offset(tz, int(h)) for h in uniq], dtype=np.float64)[inv]
        shifted = s.time + off - close * 60
        k = shifted - shifted % step + close * 60 - off
    else:
        k = s.time - s.time % step
    starts = np.flatnonzero(np.concatenate(([True], k[1:] != k[:-1])))
    ends = np.concatenate((starts[1:], [len(k)])) - 1
    return BarSeries.from_arrays(tf, k[starts], s.open[starts], np.maximum.reduceat(s.high, starts),
                                 np.minimum.reduceat(s.low, starts), s.close[ends], np.add.reduceat(s.volume, starts),
                                 np.maximum.reduceat(s.spread, starts))


def data_for(symbol: str, tfs, days: int = 30, seed: int = 7) -> dict[str, BarSeries]:
    base = m1(symbol, days, seed)
    day = trading_day(symbol)
    return {tf: resample(base, tf, day) for tf in set(tfs)}
