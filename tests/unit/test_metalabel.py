"""T-79: the meta-label model (research.metalabel): features known at the entry, the shallow model, the purged
out-of-sample test."""
from datetime import datetime, timedelta, timezone

import numpy as np
import pytest

from tradelab.evolver.cpcv import groups, purged
from tradelab.research import metalabel as ML

UTC = timezone.utc
T0 = datetime(2026, 1, 5, tzinfo=UTC)


def bars(n=200, step=15, seed=1):
    """n M15 bars from T0 as rows [time, o, h, l, c, v], a random walk."""
    rng = np.random.default_rng(seed)
    c = 100 + np.cumsum(rng.normal(0, 0.1, n))
    o = np.insert(c[:-1], 0, 100.0)
    t = np.array([(T0 + timedelta(minutes=step * i)).timestamp() for i in range(n)])
    return np.column_stack([t, o, np.maximum(o, c) + 0.05, np.minimum(o, c) - 0.05, c, np.ones(n)])


def iso(i, step=15, plus=0):
    return (T0 + timedelta(minutes=step * i + plus)).isoformat()


def test_features_need_history_and_never_read_the_bar_still_open():
    b = bars()
    trades = [[iso(50), iso(52), "long", 1.0],             # before ATR 100 exists: no features
              [iso(150), iso(152), "long", 1.0],           # a market entry at bar 150's open: reads bars to 149
              [iso(150, plus=7), iso(153), "long", 1.0]]   # a stop entry inside bar 150: the same bars
    f = ML.features(b, 15, trades)
    assert f[0] is None and len(f[1]) == len(ML.FEATURES) and f[2][1] == pytest.approx(f[1][1] + 7 / 60)
    assert f[1][2:] == f[2][2:]                             # only the entry's clock moved
    b2 = b.copy()
    b2[150:, 1:5] *= 3                                      # the bar in progress and later ones changed
    assert ML.features(b2, 15, trades)[1:] == f[1:]         # nothing seen
    b2[149, 4] *= 3                                         # the last closed bar changed: seen
    assert ML.features(b2, 15, trades)[1] != f[1]


def test_features_turn_to_the_side_and_read_only_closed_trades():
    b = bars()
    i = ML.FEATURES.index
    long_, short = ML.features(b, 15, [[iso(150), iso(151), "long", 1.0]])[0], \
        ML.features(b, 15, [[iso(150), iso(151), "short", 1.0]])[0]
    assert long_[i("side")] == 1 and short[i("side")] == -1
    assert long_[i("range20")] + short[i("range20")] == pytest.approx(1.0)
    assert long_[i("trend")] == pytest.approx(-short[i("trend")])
    trades = [[iso(120), iso(130), "long", 2.0], [iso(125), iso(170), "long", -1.0],   # the second still open
              [iso(140), iso(141), "long", 0.5]]
    f = ML.features(b, 15, trades)
    assert f[0][i("recent")] == 0.0 and f[1][i("recent")] == 0.0
    assert f[2][i("recent")] == 2.0                          # only the first had closed at bar 140


def test_the_model_finds_a_planted_rule():
    rng = np.random.default_rng(3)
    X = rng.uniform(0, 1, (600, len(ML.FEATURES)))
    y = np.where(X[:, 4] > 0.5, 1.0, -1.0) + rng.normal(0, 0.5, 600)
    m = ML.Model.fit(X, y)
    assert next(iter(m.splits())) == "range20"
    test = rng.uniform(0, 1, (200, len(ML.FEATURES)))
    assert np.mean((m.predict(test) >= 0) == (test[:, 4] > 0.5)) > 0.95
    assert np.array_equal(ML.Model.fit(X, y).predict(test), m.predict(test))   # a fixed seed: the same model


def test_purged_drops_trades_touching_the_test_group_and_its_embargo():
    gs = groups("2020-01-01T00:00:00+00:00", "2020-07-01T00:00:00+00:00", 6)
    a, b = gs[2]
    d = lambda x: datetime.fromisoformat(x).replace(tzinfo=UTC)       # noqa: E731
    spans = [(d("2020-01-10"), d("2020-01-11")),         # far before: trains
             (a - timedelta(days=1), a + timedelta(hours=1)),        # its span reaches into group 2: purged
             (b + timedelta(days=2), b + timedelta(days=3)),          # in the embargo after it: purged
             (b + timedelta(days=9), b + timedelta(days=10)),         # after the embargo: trains
             (a + timedelta(days=3), a + timedelta(days=4))]          # inside the test group: not training
    assert purged(spans, gs, {2}, timedelta(days=5)) == [0, 3]


def synthetic(n=900, edge=True, seed=5):
    """Trades over 6 years; with `edge` the ones opened before 12:00 (feature hour) win and the rest lose."""
    rng = np.random.default_rng(seed)
    out = []
    for k in range(n):
        t = datetime(2018, 1, 1, tzinfo=UTC) + timedelta(days=6 * 365 * k / n, hours=float(rng.integers(0, 24)))
        x = list(rng.uniform(0, 1, len(ML.FEATURES)))
        x[1] = float(t.hour)
        r = ((0.6 if t.hour < 12 else -0.6) if edge else 0.0) + float(rng.normal(0, 1))
        out.append({"open": t.isoformat(), "exit": (t + timedelta(hours=5)).isoformat(), "r": r, "x": x})
    return out


def test_evaluate_keeps_the_winners_out_of_sample():
    e = ML.evaluate(synthetic(), "2018-01-01T00:00:00+00:00", "2024-01-01T00:00:00+00:00")
    assert e["n"] == 900 and len(e["kept"]) + len(e["skipped"]) == 900 and e["unjudged"] == 0
    assert np.mean([t["r"] for t in e["kept"]]) > 0.4 > -0.4 > np.mean([t["r"] for t in e["skipped"]])
    assert np.mean([t["x"][1] >= 12 for t in e["skipped"]]) > 0.9           # the afternoon trades are the skipped
    assert e["paths"] == 5 and e["share"] == 1.0 and e["mean_d"] > 0 and next(iter(e["splits"])) == "hour"


def test_evaluate_finds_nothing_in_noise():
    e = ML.evaluate(synthetic(edge=False), "2018-01-01T00:00:00+00:00", "2024-01-01T00:00:00+00:00")
    m, half = ML.mean_ci([t["r"] for t in e["skipped"]], 1.645)
    assert not e["skipped"] or m + half > 0                  # the skipped trades don't clearly lose


def test_too_few_training_trades_judge_nothing():
    e = ML.evaluate(synthetic(n=90), "2018-01-01T00:00:00+00:00", "2024-01-01T00:00:00+00:00")
    assert e["unjudged"] == 90 and not e["skipped"] and e["mean_d"] == 0 and e["splits"] == {}
    trades = synthetic(n=30) + [{"open": "2019-01-01T00:00:00+00:00", "exit": "2019-01-02T00:00:00+00:00", "r": 1.0, "x": None}]
    assert ML.evaluate(trades, "2018-01-01T00:00:00+00:00", "2024-01-01T00:00:00+00:00")["no_features"] == 1
    assert ML.evaluate([], "2018-01-01T00:00:00+00:00", "2024-01-01T00:00:00+00:00")["n"] == 0
