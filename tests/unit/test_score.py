"""The swing score (evolver/score.py, T-119): the daily series, its zero days, the paired gain, the cost guard."""
from __future__ import annotations

import math

import pytest

from tradelab.evolver import score as S

D0 = S.day_of("2024-01-01T00:00:00+00:00")


def _iso(day: int, hour: int = 12) -> str:
    return f"{S.to_date(day).isoformat()}T{hour:02d}:00:00+00:00"


def test_day_of_reads_iso_unix_and_dates():
    assert S.day_of("2024-01-01T23:59:00+00:00") == D0
    assert S.day_of("2024-01-02T01:00:00+02:00") == D0               # 23:00 UTC the day before
    assert S.day_of(86400 * D0 + 5) == D0 and S.day_of(S.to_date(D0)) == D0


def test_zero_days_are_counted_and_trades_sum_by_exit_day():
    trades = [[_iso(D0, 1), _iso(D0, 2), "long", 1.0], [_iso(D0, 3), _iso(D0, 4), "short", -0.5],
              [_iso(D0), _iso(D0 + 2), "long", 2.0]]
    s = S.daily_series(trades, range(D0, D0 + 5))
    assert s == {D0: 0.5, D0 + 1: 0.0, D0 + 2: 2.0, D0 + 3: 0.0, D0 + 4: 0.0}
    xs = list(s.values())
    m = sum(xs) / 5
    sd = math.sqrt(sum((x - m) ** 2 for x in xs) / 4)
    assert S.score(s) == pytest.approx(2.5 / (sd * math.sqrt(5)))
    assert S.score(S.daily_series(trades, range(D0, D0 + 3))) > S.score(s)   # fewer zero days: a smaller swing


def test_a_trade_outside_the_days_still_counts():
    assert S.daily_series([(_iso(D0 + 9), 1.0)], [D0]) == {D0: 0.0, D0 + 9: 1.0}


def test_cell_series_uses_recorded_days_or_weekdays():
    log = [[_iso(D0), _iso(D0), "long", 1.0]]
    cell = {"trade_log": log, "trade_fields": ["open", "exit", "side", "r"], "days": [D0, D0 + 1]}
    assert S.cell_series(cell) == {D0: 1.0, D0 + 1: 0.0}
    old = {"trade_log": log, "start": "2024-01-01T00:00:00+00:00", "end": "2024-01-08T00:00:00+00:00"}  # Mon .. next Mon
    assert len(S.cell_series(old)) == 5                                 # the weekdays
    assert S.cell_series({"trades_r": [1.0]}) is None


def test_bar_days_from_rows_and_bars():
    import numpy as np
    rows = np.array([[86400.0 * D0 + 60, 1, 1, 1, 1, 0], [86400.0 * D0 + 120, 1, 1, 1, 1, 0], [86400.0 * (D0 + 3), 1, 1, 1, 1, 0]])
    assert S.bar_days(rows) == {D0, D0 + 3} and S.bar_days([]) == set()


def _series(values: list[float]) -> dict[int, float]:
    return {D0 + i: v for i, v in enumerate(values)}


def test_a_quality_filter_wins_on_score_and_loses_on_total():
    # base: +1 on even days, -0.8 on odd days (total 40); the filter keeps a smaller, steadier part (total 32)
    n = 400
    base = _series([1.0 if i % 2 == 0 else -0.8 for i in range(n)])
    filt = _series([0.2 if i % 2 == 0 else (-0.2 if i % 10 == 1 else 0.0) for i in range(n)])
    assert sum(filt.values()) < sum(base.values()) and S.score(filt) > 3 * S.score(base)
    p = S.paired(base, filt)
    assert p["z"] > 1.0 and p["year_share"] == 1.0 and set(p["years"]) == {2024, 2025}


def test_paired_is_zero_for_the_same_series_scaled():
    a = _series([1.0, -1.0, 2.0, 0.0, -0.5, 1.5])
    p = S.paired(a, {k: 3 * v for k, v in a.items()})
    assert p["mean"] == pytest.approx(0.0, abs=1e-12) and p["z"] == 0.0
    assert S.paired(a, _series([0.0] * 6)) is None                       # no swing


def test_a_thin_edge_is_stopped_by_the_cost_guard():
    assert not S.cost_ok(0.03, 0.05)                                     # +0.03R after 0.05R of costs
    assert S.cost_ok(0.06, 0.05) and not S.cost_ok(0.06, 0.05, multiple=2.0)
    assert S.cost_ok(0.01, None) and not S.cost_ok(None, 0.05)


def test_stats_rounds_and_handles_empty():
    assert S.stats(None) == {} and S.stats({}) == {}
    got = S.stats(_series([1.0, 0.0, -0.5, 2.0]))
    assert set(got) == {"score", "sd_day", "score_days"} and got["score_days"] == 4


def _cell(sym, tf, log):
    return {"cell": f"fam@v1|{sym}|{tf}|10Y", "start": "2024-01-01", "end": "2024-01-31", "trades": len(log),
            "trade_log": log, "trades_r": [t[3] for t in log]}


def test_dedup_cells_counts_the_same_trade_on_two_tracks_once():
    a = ["2024-01-02T09:55:00+00:00", "2024-01-02T10:20:00+00:00", "short", 1.0]
    b = ["2024-01-03T09:55:00+00:00", "2024-01-03T10:20:00+00:00", "short", -1.0]
    m1, m5 = _cell("USDJPY", "M1", [a, b]), _cell("USDJPY", "M5", [a, b])
    eur = _cell("EURJPY", "M5", [a])                     # another symbol: a different bet
    out, dropped = S.dedup_cells([m1, m5, eur])
    assert dropped == 2
    assert [c["trades"] for c in out] == [2, 0, 1]
    assert m5["trades"] == 2                             # the input is not changed


def test_dedup_cells_never_merges_without_a_symbol_or_a_log():
    a = ["2024-01-02T09:55:00+00:00", "2024-01-02T10:20:00+00:00", "long", 1.0]
    nosym = {"trade_log": [a], "trades": 1}
    nolog = {"cell": "x|USDJPY|M1|10Y", "trades": 5}
    out, dropped = S.dedup_cells([nosym, dict(nosym), nolog])
    assert dropped == 0 and len(out) == 3
