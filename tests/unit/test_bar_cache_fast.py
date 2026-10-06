"""The bar cache's fast path (market/bar_cache.py, 2026-10-06): numpy months, the .npy beside each month file,
vectorized resampling and one read for several timeframes give exactly the bars of the per-minute path."""
import os
import time
from datetime import datetime, timedelta, timezone

import numpy as np
import pytest

from tradelab.broker.base import Bar
from tradelab.market.bar_cache import BarCache, resample
from tradelab.symbols import trading_day

UTC = timezone.utc


class Walk:
    """A random walk of M1 bars (weekdays), with fractional prices and volumes."""
    name = "fake"

    def __init__(self, seed=7):
        self.rng = np.random.default_rng(seed)

    def fetch(self, symbol, tf, start, end):
        out, t, px = [], start, 1.1
        while t < end:
            if t.weekday() < 5:
                o = px
                px = round(px + float(self.rng.normal(0, 0.0004)), 5)
                hi, lo = round(max(o, px) + 0.0002, 5), round(min(o, px) - 0.0002, 5)
                out.append(Bar(t, o, hi, lo, px, float(self.rng.integers(1, 40))))
            t += timedelta(minutes=1)
        return out


@pytest.fixture(scope="module")
def cache(tmp_path_factory):
    c = BarCache(tmp_path_factory.mktemp("bars"), Walk())
    a, b = datetime(2025, 10, 20, tzinfo=UTC), datetime(2025, 11, 12, tzinfo=UTC)    # US DST ends 2 Nov
    c.ensure("EURUSD", "M1", a, b)
    c.ensure("BTCUSD", "M1", a, b)
    return c


def _old(cache, symbol, tf, start, end, until=None):
    """The per-minute path as it was before the fast one (a Bar per minute, then resample)."""
    from tradelab.broker.base import TF_MINUTES
    covered = cache.covered_until(symbol, start)
    end = min(end, covered)
    stop = min(end + timedelta(minutes=TF_MINUTES[tf]), covered, until or covered)
    m1, a, z = [], start.timestamp(), stop.timestamp()
    y, m = start.year, start.month
    while (y, m) <= (stop.year, stop.month):
        for t, (o, h, lo, c, v) in sorted(cache._read_month(symbol, y, m).items()):
            if a <= t < z:
                m1.append(Bar(datetime.fromtimestamp(t, UTC), o, h, lo, c, v))
        y, m = (y + 1, 1) if m == 12 else (y, m + 1)
    return resample(m1, tf, start, end, day=trading_day(symbol), covered=stop)


@pytest.mark.parametrize("symbol", ["EURUSD", "BTCUSD"])
@pytest.mark.parametrize("tf", ["M1", "M5", "M15", "H1", "H4", "D1"])
def test_the_fast_path_gives_exactly_the_per_minute_bars(cache, symbol, tf):
    start, end = datetime(2025, 10, 22, 7, 13, tzinfo=UTC), datetime(2025, 11, 10, 3, tzinfo=UTC)
    until = datetime(2025, 11, 10, 5, tzinfo=UTC)
    old, new = _old(cache, symbol, tf, start, end, until), cache.load(symbol, tf, start, end, until=until)
    assert old and new == old                                         # every bar, every value, every time
    rows = cache.load_rows(symbol, tf, start, end, until=until)
    assert rows.shape == (len(old), 6) and rows[:, 0].tolist() == [b.time.timestamp() for b in old]


def test_one_read_for_several_timeframes_gives_each_ones_bars(cache):
    start, end = datetime(2025, 10, 21, tzinfo=UTC), datetime(2025, 11, 7, tzinfo=UTC)
    multi = cache.load_rows_multi("EURUSD", ["M1", "M15", "H4", "D1"], start, end, until=end)
    for tf, rows in multi.items():
        assert np.array_equal(rows, cache.load_rows("EURUSD", tf, start, end, until=end)), tf


def test_a_month_is_kept_as_npy_and_parsed_again_when_it_changes(tmp_path):
    c = BarCache(tmp_path, Walk(3))
    c.ensure("EURUSD", "M1", datetime(2025, 3, 3, tzinfo=UTC), datetime(2025, 3, 5, tzinfo=UTC))
    first = c.load("EURUSD", "H1", datetime(2025, 3, 3, tzinfo=UTC), datetime(2025, 3, 5, tzinfo=UTC))
    npy = c.dir("EURUSD") / "2025-03.npy"
    assert npy.exists()
    fresh = BarCache(tmp_path, Walk(3))                                # another process: reads the .npy
    assert fresh.load("EURUSD", "H1", datetime(2025, 3, 3, tzinfo=UTC), datetime(2025, 3, 5, tzinfo=UTC)) == first
    old = npy.stat().st_mtime_ns
    time.sleep(0.05)
    fresh.ensure("EURUSD", "M1", datetime(2025, 3, 5, tzinfo=UTC), datetime(2025, 3, 6, tzinfo=UTC))   # the month grows
    more = fresh.load("EURUSD", "H1", datetime(2025, 3, 3, tzinfo=UTC), datetime(2025, 3, 6, tzinfo=UTC))
    assert len(more) > len(first) and npy.stat().st_mtime_ns > old  # parsed again and kept again
    os.utime(npy, ns=(1, 1))                                           # a stale .npy is never trusted
    again = BarCache(tmp_path, Walk(3)).load("EURUSD", "H1", datetime(2025, 3, 3, tzinfo=UTC), datetime(2025, 3, 6, tzinfo=UTC))
    assert again == more
    npy.write_bytes(b"broken")                                         # nor a broken one
    os.utime(npy, None)
    assert BarCache(tmp_path, Walk(3)).load("EURUSD", "H1", datetime(2025, 3, 3, tzinfo=UTC),
                                            datetime(2025, 3, 6, tzinfo=UTC)) == more
