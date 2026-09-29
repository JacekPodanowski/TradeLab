"""Historical bars, downloaded once and kept on the Lab's disk.

M1 is the base (decided 2026-09-29, TODO.md): only M1 is downloaded, and every other timeframe is built
from it, so all timeframes come from one source and the backtest can settle the SL/TP order inside a bar.

data/bars/<broker>/<symbol>/M1/<yyyy-mm>.csv.gz  time,open,high,low,close,volume (time = bar open, unix seconds)
data/bars/<broker>/<symbol>/M1/coverage.json    ranges already fetched, so weekends and holidays (no bars)
                                                 are never asked for twice

A built bar (M5 ... D1) is returned only when the fetched M1 range covers its whole period, so a bar is
never half-formed. M5 ... H1 are aligned to UTC hours; D1 and H4 follow the symbol's TRADING DAY
(src/tradelab/symbols.py, control/symbols.yaml: 17:00 New York for FX, metals, index and energy CFDs,
the UTC day for crypto), so the Sunday-evening open belongs to Monday and never becomes a 1-2 hour "day"
of its own, and H4 lines up with the broker's chart (I-003, tools audit A-06). `load()` returns bars that
OPEN in [start, end); a D1 bar opening on a month's last evening belongs to that month.

Only missing ranges are fetched. The source is the Trader (GET /bars, the default: the Lab needs no
broker login of its own) or the broker directly (LAB_BARS_SOURCE=broker). The cache is never put in
git and never goes to the Trader.
"""
from __future__ import annotations

import asyncio
import csv
import gzip
import io
import json
import os
from datetime import datetime, timedelta, timezone
from functools import lru_cache
from pathlib import Path
from typing import Protocol
from zoneinfo import ZoneInfo

from ..broker.base import TF_MINUTES, Bar

UTC = timezone.utc
BASE = "M1"
SLICE_DAYS = 28                                   # M1 days per fetch (~40k bars)
FLUSH_BARS = 200_000                               # bars kept in memory before writing to disk


class BarSource(Protocol):
    name: str

    def fetch(self, symbol: str, tf: str, start: datetime, end: datetime) -> list[Bar]: ...


class TraderBarSource:
    """Bars through the Trader's API (the Trader holds the broker login)."""

    def __init__(self, client, broker: str):
        self.client, self.name = client, broker

    def fetch(self, symbol, tf, start, end):
        rows = self.client.bars(symbol, tf, start, end)
        return [Bar(datetime.fromtimestamp(t, UTC), o, h, lo, c, v) for t, o, h, lo, c, v in rows]


class BrokerBarSource:
    """Bars straight from the broker with the Lab's own login (LAB_BARS_SOURCE=broker)."""

    def __init__(self, broker_name: str | None = None):
        from ..broker.registry import broker_name as main
        self.name = broker_name or main()

    def fetch(self, symbol, tf, start, end):
        from ..broker.registry import open_broker

        async def go():
            async with open_broker(self.name) as b:
                return await b.bars(symbol, tf, start, end)
        return asyncio.run(go())


def _merge(ranges: list[list[float]]) -> list[list[float]]:
    out: list[list[float]] = []
    for a, b in sorted(ranges):
        if out and a <= out[-1][1]:
            out[-1][1] = max(out[-1][1], b)
        else:
            out.append([a, b])
    return out


@lru_cache(maxsize=4096)
def _offset(tz: str, hour: int) -> int:
    """UTC offset in seconds of `tz` during this UTC hour."""
    return int(datetime.fromtimestamp(hour * 3600, UTC).astimezone(ZoneInfo(tz)).utcoffset().total_seconds())


def bucket(t: int, tf: str, day: tuple[int, str] | None = None) -> int:
    """The UTC open time of the `tf` bar that holds the minute starting at `t`. D1 and H4 follow the trading
    day `day` = (closing minute, time zone); without it, or for smaller timeframes, UTC-aligned buckets."""
    step = TF_MINUTES[tf] * 60
    if day is None or tf not in ("H4", "D1"):
        return t - t % step
    close, tz = day
    off = _offset(tz, t // 3600)
    shifted = t + off - close * 60                                     # local time, with the day starting at 00:00
    k = shifted - shifted % step + close * 60 - off                    # back to UTC
    return k


def resample(m1: list[Bar], tf: str, start: datetime | None = None, end: datetime | None = None,
             day: tuple[int, str] | None = None, covered: datetime | None = None) -> list[Bar]:
    """Build `tf` bars from M1 bars (oldest first): bars that open in [start, end) and end by `covered`
    (default `end`), so a bar is never half-formed."""
    a = start.timestamp() if start else float("-inf")
    z = end.timestamp() if end else float("inf")
    zc = covered.timestamp() if covered else z
    if tf == BASE:
        return [b for b in m1 if a <= b.time.timestamp() < z]
    step = TF_MINUTES[tf] * 60
    out: list[list] = []
    for b in m1:
        t = int(b.time.timestamp())
        k = bucket(t, tf, day)
        if out and out[-1][0] == k:
            cur = out[-1]
            cur[2], cur[3], cur[4], cur[5] = max(cur[2], b.high), min(cur[3], b.low), b.close, cur[5] + b.volume
        else:
            out.append([k, b.open, b.high, b.low, b.close, b.volume])
    return [Bar(datetime.fromtimestamp(k, UTC), o, h, lo, c, v) for k, o, h, lo, c, v in out if a <= k < z and k + step <= zc]


class BarCache:
    def __init__(self, root: Path, source: BarSource):
        self.root, self.source = Path(root), source
        self._month = lru_cache(maxsize=8)(self._read_month_uncached)

    def dir(self, symbol: str, tf: str = BASE) -> Path:
        return self.root / self.source.name / symbol / BASE

    def coverage(self, symbol: str, tf: str = BASE) -> list[list[float]]:
        try:
            return json.loads((self.dir(symbol, tf) / "coverage.json").read_text(encoding="utf-8"))
        except (OSError, ValueError):
            return []

    def _save_coverage(self, symbol, tf, ranges) -> None:
        p = self.dir(symbol, tf) / "coverage.json"
        p.parent.mkdir(parents=True, exist_ok=True)
        tmp = p.with_suffix(".tmp")
        tmp.write_text(json.dumps(_merge(ranges)), encoding="utf-8")
        os.replace(tmp, p)

    def missing(self, symbol: str, tf: str, start: datetime, end: datetime) -> list[tuple[datetime, datetime]]:
        a, b = start.timestamp(), end.timestamp()
        gaps, cur = [], a
        for s, e in self.coverage(symbol, tf):
            if e <= cur or s >= b:
                continue
            if s > cur:
                gaps.append((cur, min(s, b)))
            cur = max(cur, e)
        if cur < b:
            gaps.append((cur, b))
        return [(datetime.fromtimestamp(x, UTC), datetime.fromtimestamp(y, UTC)) for x, y in gaps if y - x > 0]

    def ensure(self, symbol: str, tf: str, start: datetime, end: datetime) -> int:
        """Fetch the M1 bars missing in [start, end), whatever `tf` the caller loads later. Returns the new bar count."""
        now = datetime.now(UTC).replace(second=0, microsecond=0)
        end = min(end, now - timedelta(minutes=1))                          # the forming minute isn't history yet
        added = 0
        for g0, g1 in self.missing(symbol, BASE, start, end):
            t = done = g0
            buf: list[Bar] = []
            while t < g1:
                t2 = min(t + timedelta(days=SLICE_DAYS), g1)
                buf += self.source.fetch(symbol, BASE, t, t2)
                t = t2
                if len(buf) >= FLUSH_BARS or t >= g1:
                    added += self._write(symbol, BASE, buf)
                    self._save_coverage(symbol, BASE, self.coverage(symbol) + [[done.timestamp(), t.timestamp()]])
                    buf, done = [], t
        return added

    def _month_file(self, symbol, year, month) -> Path:
        return self.dir(symbol) / f"{year:04d}-{month:02d}.csv.gz"

    def _read_month(self, symbol, year, month) -> dict[int, tuple]:
        return self._month(symbol, year, month)

    def _read_month_uncached(self, symbol, year, month) -> dict[int, tuple]:
        p = self._month_file(symbol, year, month)
        if not p.exists():
            return {}
        with gzip.open(p, "rt", newline="") as f:
            return {int(r[0]): tuple(float(x) for x in r[1:]) for r in csv.reader(f) if r and r[0] != "time"}

    def _write(self, symbol, tf, bars: list[Bar]) -> int:
        by_month: dict[tuple[int, int], list[Bar]] = {}
        for b in bars:
            by_month.setdefault((b.time.year, b.time.month), []).append(b)
        added = 0
        for (year, month), items in by_month.items():
            rows = dict(self._read_month(symbol, year, month))
            before = len(rows)
            for b in items:
                rows[int(b.time.timestamp())] = (b.open, b.high, b.low, b.close, b.volume)
            added += len(rows) - before
            buf = io.StringIO()
            w = csv.writer(buf)
            w.writerow(["time", "open", "high", "low", "close", "volume"])
            for t in sorted(rows):
                w.writerow([t, *rows[t]])
            p = self._month_file(symbol, year, month)
            p.parent.mkdir(parents=True, exist_ok=True)
            tmp = p.with_suffix(".tmp")
            with gzip.open(tmp, "wt", newline="") as f:
                f.write(buf.getvalue())
            os.replace(tmp, p)
        self._month.cache_clear()
        return added

    def covered_until(self, symbol: str, at: datetime) -> datetime:
        """The end of the fetched M1 range that contains `at` (`at` itself when it isn't covered)."""
        x = at.timestamp()
        for s, e in self.coverage(symbol):
            if s <= x < e:
                return datetime.fromtimestamp(e, UTC)
        return at

    def load(self, symbol: str, tf: str, start: datetime, end: datetime, until: datetime | None = None) -> list[Bar]:
        """`tf` bars with open time in [start, end), built from M1; only bars the fetched data fully covers
        (a bar opening before `end` may close after it: its M1 minutes are read up to one bar past `end`, but
        never past `until`, e.g. a backtest period's end, which the holdout follows)."""
        from ..symbols import trading_day
        covered = self.covered_until(symbol, start)
        end = min(end, covered)
        stop = min(end + timedelta(minutes=TF_MINUTES[tf]), covered, until or covered)
        m1, a, z = [], start.timestamp(), stop.timestamp()
        y, m = start.year, start.month
        while (y, m) <= (stop.year, stop.month):
            for t, (o, h, lo, c, v) in sorted(self._read_month(symbol, y, m).items()):
                if a <= t < z:
                    m1.append(Bar(datetime.fromtimestamp(t, UTC), o, h, lo, c, v))
            y, m = (y + 1, 1) if m == 12 else (y, m + 1)
        return resample(m1, tf, start, end, day=trading_day(symbol), covered=stop)
