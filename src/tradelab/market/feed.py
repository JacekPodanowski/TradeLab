"""Closed bars for the Trader's strategies, kept in memory and topped up at every bar close.

M1 ... H1 come from the broker. H4 and D1 are built from H1 on the symbol's TRADING DAY (I-003:
17:00 New York, UTC for crypto), exactly as the Lab's bar cache builds them, never the broker's own D1, so
the Trader and the backtest read the same bars. (The trading day closes on a whole hour, so H1 is enough.)

    feed = LiveBars(broker)
    bars = await feed.get("EURUSD", "D1", need=250, now=now)   # oldest first, only bars closed by `now`
"""
from __future__ import annotations

import math
from datetime import datetime, timedelta, timezone

from ..broker.base import TF_MINUTES, Bar, Broker
from ..symbols import trading_day
from .bar_cache import resample

UTC = timezone.utc
BUILT_FROM = {"H4": "H1", "D1": "H1"}
MARGIN = 1.3                       # fetch a little more than asked (holidays, thin hours)


def span(tf: str, count: int) -> timedelta:
    """Calendar time that holds `count` bars of `tf`, with weekends (5 trading days a week) and a margin."""
    return timedelta(minutes=math.ceil(count * TF_MINUTES[tf] * 7 / 5 * MARGIN) + 4 * 1440)


class LiveBars:
    def __init__(self, broker: Broker, keep_extra: int = 50):
        self.broker = broker
        self.keep_extra = keep_extra
        self.buf: dict[tuple[str, str], list[Bar]] = {}
        self.want: dict[tuple[str, str], int] = {}
        self.loaded: dict[tuple[str, str], int] = {}     # the count the last full load asked for

    async def _fetch(self, symbol: str, tf: str, need: int, now: datetime) -> list[Bar]:
        key = (symbol, tf)
        self.want[key] = max(self.want.get(key, 0), need)
        step = timedelta(minutes=TF_MINUTES[tf])
        have = self.buf.get(key) or []
        full = not have or self.loaded.get(key, 0) < self.want[key]
        start = now - span(tf, self.want[key]) if full else have[-1].time + step
        if start + step <= now:
            got = await self.broker.bars(symbol, tf, start, now)
            if full:
                have = []                                   # a fresh, longer history replaces the old one
                self.loaded[key] = self.want[key]
            seen = {b.time for b in have}
            have = have + [b for b in got if b.time not in seen and b.time + step <= now]
            have.sort(key=lambda b: b.time)
            self.buf[key] = have[-(self.want[key] + self.keep_extra):]
        return self.buf.get(key) or []

    async def get(self, symbol: str, tf: str, need: int, now: datetime | None = None) -> list[Bar]:
        now = (now or datetime.now(UTC)).replace(second=0, microsecond=0)
        src = BUILT_FROM.get(tf)
        if src is None:
            return (await self._fetch(symbol, tf, need, now))[-need - self.keep_extra:]
        ratio = TF_MINUTES[tf] // TF_MINUTES[src]
        base = await self._fetch(symbol, src, (need + 2) * ratio, now)
        return resample(base, tf, day=trading_day(symbol), covered=now)[-need - self.keep_extra:]
