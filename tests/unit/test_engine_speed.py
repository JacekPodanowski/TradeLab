"""The backtester's faster loop (2026-10-06): the shortcuts give exactly the old values. Real cells were compared
field by field against the old code (44 cells, 7,893 trades, no difference); these pin the pieces."""
from datetime import datetime, timezone

import numpy as np
import pytest

from tradelab.backtest.extra import Extra, spread_factor, spread_factors
from tradelab.backtest.fills import first_exit, _touches, _walk
from tradelab.execution.costs import Costs
from tradelab.strategy.series import BarSeries

UTC = timezone.utc


@pytest.mark.parametrize("tz", ["America/New_York", "Europe/London", "Asia/Kolkata", "Australia/Lord_Howe"])
def test_the_spread_factors_at_once_equal_one_by_one_across_dst(tz):
    e = Extra(0.0, 0.0, "none", tz, {h: 1.0 + h / 10 for h in range(24)})
    ts = []
    for a, b in ((datetime(2025, 3, 8, tzinfo=UTC), datetime(2025, 3, 12, tzinfo=UTC)),       # US spring forward
                 (datetime(2025, 3, 28, tzinfo=UTC), datetime(2025, 4, 8, tzinfo=UTC)),       # Europe, Lord Howe
                 (datetime(2025, 10, 3, tzinfo=UTC), datetime(2025, 11, 4, tzinfo=UTC))):     # the autumn ones
        ts += list(np.arange(a.timestamp(), b.timestamp(), 300.0) + 7.0)              # 5-min bars, odd seconds
    got = spread_factors(e, ts)
    assert got.tolist() == [spread_factor(e, t) for t in ts]
    assert spread_factors(Extra(0.0, 0.0, "none", tz, {}), ts[:5]).tolist() == [1.0] * 5


def test_close_time_is_computed_once_and_follows_a_new_time_array():
    s = BarSeries.from_arrays("M15", [0.0, 900.0], [1, 1], [1, 1], [1, 1], [1, 1])
    a = s.close_time
    assert a is s.close_time and a.tolist() == [900.0, 1800.0]
    with pytest.raises(ValueError):
        a[0] = 1.0                                                     # shared: read only
    s.time = np.array([60.0])
    assert s.close_time.tolist() == [960.0]


@pytest.mark.parametrize("side", ["long", "short"])
def test_the_bar_check_in_floats_equals_the_array_check(side):
    c = Costs("X", 0.0002, 0.0001, 0.0001)
    rng = np.random.default_rng(5)
    for _ in range(3000):
        o = 1.1 + rng.normal(0, 0.001)
        h, lo = o + abs(rng.normal(0, 0.001)), o - abs(rng.normal(0, 0.001))
        sl = o + rng.normal(0, 0.0015)
        tp = None if rng.random() < 0.2 else o + rng.normal(0, 0.0015)
        bar = (0.0, o, h, lo)
        one = (np.array([0.0]), np.array([o]), np.array([h]), np.array([lo]))
        sl_hit, tp_hit = _touches(side, sl, tp, one, c)
        old = None if not sl_hit[0] and not tp_hit[0] else _walk(side, sl, tp, one, c)
        assert first_exit(side, sl, tp, bar, None, c) == old


def test_may_enter_says_when_entry_can_give_a_decision():
    from tradelab.strategy.engine import Track
    from .test_backtest import real_like
    import yaml
    from pathlib import Path
    doc = yaml.safe_load((Path(__file__).resolve().parents[2] / "strategies" / "index_orb" / "v1.tsf.yaml").read_text())
    m1 = real_like(20, 3)
    rows = np.array([[b.time.timestamp(), b.open, b.high, b.low, b.close, b.volume] for b in m1])
    from tradelab.market.bar_cache import resample_rows
    data = {}
    t = Track(doc, "NAS100", "M5")
    for tf in t.needed_tfs():
        r = resample_rows(rows, tf, -np.inf, np.inf, np.inf)
        data[tf] = BarSeries.from_arrays(tf, r[:, 0], r[:, 1], r[:, 2], r[:, 3], r[:, 4], r[:, 5])
    t.prepare(data)
    for i in range(len(data["M5"])):
        if not t.may_enter(i):
            assert t.entry(i) == []
