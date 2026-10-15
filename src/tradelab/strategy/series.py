"""Bar series for the engine: numpy float64 arrays, one per field, plus local-time helpers.

Everything numeric is float64 (the partner project's finding #2: one numeric type, no numpy.bool_ or
Python bool mixing). A condition is a float64 array of 1.0 / 0.0; NaN means "not known yet" and counts
as false.

`time` is the bar OPEN time (UTC, unix seconds), as the broker and the bar cache give it. TSF talks
about the bar CLOSE time in the strategy's timezone (STRATEGY_FORMAT.md §2); `close_local()` gives it.
"""
from __future__ import annotations

import re
from dataclasses import dataclass, field
from datetime import datetime, timezone
from functools import lru_cache
from zoneinfo import ZoneInfo

import numpy as np

from ..broker.base import TF_MINUTES, Bar

UTC = timezone.utc
FIELDS = ("open", "high", "low", "close", "volume")
DAYS = ("mon", "tue", "wed", "thu", "fri", "sat", "sun")


@dataclass
class BarSeries:
    tf: str
    time: np.ndarray                 # open time, unix seconds
    open: np.ndarray
    high: np.ndarray
    low: np.ndarray
    close: np.ndarray
    volume: np.ndarray
    spread: np.ndarray               # price units; NaN = unknown (a spread filter then blocks)
    _local: dict = field(default_factory=dict, repr=False)

    def __len__(self) -> int:
        return len(self.time)

    def __getitem__(self, name: str) -> np.ndarray:
        """df["close"] in python-block indicators."""
        if name not in FIELDS + ("time", "spread"):
            raise KeyError(name)
        return getattr(self, name)

    @classmethod
    def from_bars(cls, bars: list[Bar], tf: str, spread: float | np.ndarray | None = None) -> "BarSeries":
        n = len(bars)
        a = {f: np.fromiter((getattr(b, f) for b in bars), dtype=np.float64, count=n) for f in FIELDS}
        t = np.fromiter((b.time.timestamp() for b in bars), dtype=np.float64, count=n)
        return cls(tf, t, a["open"], a["high"], a["low"], a["close"], a["volume"], _spread(spread, n))

    @classmethod
    def from_arrays(cls, tf: str, time, open, high, low, close, volume=None, spread=None) -> "BarSeries":
        t = np.asarray(time, dtype=np.float64)
        n = len(t)
        f = lambda x: np.asarray(x, dtype=np.float64)                              # noqa: E731
        return cls(tf, t, f(open), f(high), f(low), f(close), f(volume) if volume is not None else np.zeros(n),
                   _spread(spread, n))

    def slice(self, stop: int) -> "BarSeries":
        """The first `stop` bars (used by the no-lookahead tests)."""
        return BarSeries(self.tf, self.time[:stop], self.open[:stop], self.high[:stop], self.low[:stop],
                         self.close[:stop], self.volume[:stop], self.spread[:stop])

    @property
    def close_time(self) -> np.ndarray:
        """The bar close times, computed once per `time` array (the backtester reads it on every bar)."""
        hit = self._local.get("close_time")
        if hit is None or hit[0] is not self.time:
            ct = self.time + TF_MINUTES[self.tf] * 60
            ct.setflags(write=False)
            hit = self._local["close_time"] = (self.time, ct)
        return hit[1]

    def close_local(self, tz: str) -> "LocalTime":
        """The bar close time in `tz`: minute of day, weekday, and a day number (local date)."""
        if tz not in self._local:
            self._local[tz] = local_time(self.close_time, tz)
        return self._local[tz]

    def open_local(self, tz: str) -> "LocalTime":
        key = "open:" + tz
        if key not in self._local:
            self._local[key] = local_time(self.time, tz)
        return self._local[key]


def _spread(spread, n) -> np.ndarray:
    if spread is None:
        return np.full(n, np.nan)
    if np.isscalar(spread):
        return np.full(n, float(spread))
    return np.asarray(spread, dtype=np.float64)


@dataclass
class LocalTime:
    minute: np.ndarray               # minute of the local day, 0..1439
    weekday: np.ndarray              # 0 = Monday
    day: np.ndarray                  # local date as a day number (days since 1970-01-01, local)


@lru_cache(maxsize=64)
def _offset(tz: str, hour: int) -> int:
    """UTC offset in seconds of `tz` at the start of this UTC hour (offsets change on whole hours)."""
    return int(datetime.fromtimestamp(hour * 3600, UTC).astimezone(ZoneInfo(tz)).utcoffset().total_seconds())


def local_time(t: np.ndarray, tz: str) -> LocalTime:
    if len(t) == 0:
        e = np.array([], dtype=np.int64)
        return LocalTime(e, e, e)
    hours = (t // 3600).astype(np.int64)
    uniq, inv = np.unique(hours, return_inverse=True)
    off = np.array([_offset(tz, int(h)) for h in uniq], dtype=np.int64)[inv]
    local = t.astype(np.int64) + off
    day = local // 86400
    return LocalTime(minute=(local % 86400) // 60, weekday=(day + 3) % 7, day=day)   # 1970-01-01 was a Thursday


# ---------------- small parsers shared by the validator and the engine ----------------
HM = re.compile(r"^([01]\d|2[0-3]):([0-5]\d)$|^24:00$")
DURATION = re.compile(r"^(\d+(?:\.\d+)?)\s*([mhd])$")


def parse_hm(s: str) -> int:
    """'HH:MM' -> minutes of the day. Raises ValueError."""
    if not isinstance(s, str) or not HM.match(s.strip()):
        raise ValueError(f"not a HH:MM time: {s!r}")
    h, m = s.strip().split(":")
    return int(h) * 60 + int(m)


def parse_duration(s) -> float:
    """'30m' / '3h' / '2d' -> minutes. Raises ValueError."""
    m = DURATION.match(str(s).strip()) if isinstance(s, str) else None
    if not m:
        raise ValueError(f"not a duration like '30m', '3h' or '2d': {s!r}")
    return float(m.group(1)) * {"m": 1, "h": 60, "d": 1440}[m.group(2)]


# ---------------- another symbol's bars (STRATEGY_FORMAT.md §3.5: `symbol:`, `close@XAGUSD`) ----------------
def data_key(symbol: str | None, tf: str) -> str:
    """The key of a timeframe's bars in a track's data: "H1" for the track's own symbol, "XAGUSD:H1" for another's."""
    return f"{symbol}:{tf}" if symbol else tf


def split_key(key: str) -> tuple[str | None, str]:
    """data_key() undone: "XAGUSD:H1" -> ("XAGUSD", "H1"), "H1" -> (None, "H1")."""
    sym, _, tf = key.rpartition(":")
    return (sym or None), tf
