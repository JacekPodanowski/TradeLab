"""research/baselines.py: buy-and-hold and the long-only trend rules per symbol (PLAN.md direction 9 part 1)."""
from __future__ import annotations

import csv
import json
from datetime import datetime, timedelta, timezone

import numpy as np
import pytest

from tradelab.backtest.extra import Extra
from tradelab.execution.costs import Costs
from tradelab.research import baselines as bl
from tradelab.research.backfill import holdout_start, period_range

UTC = timezone.utc
DAY = 86400
T0 = datetime(2020, 1, 1, tzinfo=UTC)                 # a Wednesday; crypto days (UTC, every day)
CRYPTO_DAY = (0, "UTC")


def rows(closes, t0=T0, opens=None):
    """D1 rows a day apart; each bar opens at the previous close unless `opens` says otherwise."""
    closes = np.asarray(closes, dtype=float)
    o = np.r_[closes[0], closes[:-1]] if opens is None else np.asarray(opens, dtype=float)
    t = t0.timestamp() + DAY * np.arange(len(closes))
    return np.column_stack([t, o, np.maximum(o, closes), np.minimum(o, closes), closes, np.ones(len(closes))])


def test_hold_earns_the_move_from_first_open_to_last_close():
    r = rows([100, 101, 103, 102, 110], opens=[99, 100, 101, 103, 102])
    got = bl.measure(r, "hold", T0)
    assert got["total_pct"] == pytest.approx(100 * (110 - 99) / 99, abs=0.01)
    assert got["entries"] == 1 and got["exposure"] == 1.0 and got["days"] == 5
    assert got["swaps_pct"] == 0 and got["costs_pct"] == 0


def test_rows_before_start_are_only_warm_up():
    r = rows([50, 60, 100, 110])
    got = bl.measure(r, "hold", T0 + timedelta(days=2))
    assert got["days"] == 2 and got["total_pct"] == pytest.approx(100 * (110 - 60) / 60, abs=0.01)   # from bar 2's open


def test_hold_pays_one_round_trip_of_costs():
    c = Costs("X", spread=1.0, commission=0.4, slippage=0.5, market_slip=0.5)
    got = bl.measure(rows([100, 100, 100]), "hold", T0, costs=c)
    # in: spread 1 + commission 0.2 + slip 0.25; out: commission 0.2 + slip 0.25
    assert got["costs_pct"] == pytest.approx(-1.9) and got["total_pct"] == pytest.approx(-1.9)


def test_swaps_every_rollover_held_but_not_after_the_last_close():
    e = Extra(swap_long=-0.5, triple="none")
    got = bl.measure(rows([100] * 5), "hold", T0, extra=e, day=CRYPTO_DAY)
    assert got["swaps_pct"] == pytest.approx(-0.5 * 4)          # 5 bars, 4 rollovers held


def test_triple_rollover_counts_three_times():
    ny = (17 * 60, "America/New_York")
    t0 = datetime(2020, 1, 5, 22, tzinfo=UTC)                   # Sunday 17:00 New York: Monday's bar
    got = bl.measure(rows([100] * 5, t0=t0), "hold", t0, extra=Extra(swap_long=-1.0, triple="wed"), day=ny)
    assert got["swaps_pct"] == pytest.approx(-(1 + 1 + 3 + 1))  # Mon, Tue, Wed x3, Thu; Friday's bar sells at its close


def test_a_swap_paid_to_us_counts_nothing():
    got = bl.measure(rows([100] * 5), "hold", T0, extra=Extra(swap_long=0.5, triple="none"), day=CRYPTO_DAY)
    assert got["swaps_pct"] == 0 and got["total_pct"] == 0


def test_sma200_trades_only_on_closes_it_has_seen():
    closes = [100.0] * (bl.WARMUP + 10) + [200.0] * 5            # the jump closes bar i
    i = bl.WARMUP + 10
    pos = bl.positions(np.asarray(closes), "sma200", bl.WARMUP)
    assert pos[i - bl.WARMUP] == 0                              # bar i opens before its close is known
    assert pos[i + 1 - bl.WARMUP] == 1                          # the next bar is long


def test_mom12_compares_with_the_close_a_year_before():
    c = np.r_[np.full(bl.WARMUP, 100.0), 90.0, 120.0, 120.0]
    pos = bl.positions(c, "mom12", bl.WARMUP)
    assert pos.tolist() == [0.0, 0.0, 1.0]                      # 100 vs 100: not above; 90: below; 120: above


def test_mom12v_needs_the_rise_to_beat_half_the_years_volatility():
    rng = np.random.default_rng(1)
    n = bl.WARMUP + 1
    steady = 100 + 0.1 * np.arange(n) + rng.normal(0, 0.1, n)     # up ~25 in a year, its yearly vol ~2
    noisy = 100 + rng.normal(0, 1.0, n)                            # yearly vol ~20
    noisy[-2] = noisy[-2 - bl.MOM_N] + 1.0                         # up 1 over the year: up, but far under half its vol
    for c, want in ((steady, 1.0), (noisy, 0.0)):
        assert bl.positions(c, "mom12", n - 1).tolist() == [1.0]
        assert bl.positions(c, "mom12v", n - 1).tolist() == [want]


def test_a_new_rule_makes_the_baselines_due(tmp_path):
    now = datetime(2026, 10, 18, tzinfo=UTC)
    p = bl.state_path(tmp_path)
    p.parent.mkdir(parents=True)
    p.write_text(json.dumps({"last_run": now.isoformat(), "end": holdout_start(now).date().isoformat(),
                             "rules": ["hold", "sma200", "mom12"]}))
    assert bl.due(tmp_path, now)
    p.write_text(json.dumps({"last_run": now.isoformat(), "end": holdout_start(now).date().isoformat(),
                             "rules": list(bl.RULES)}))
    assert not bl.due(tmp_path, now)


def test_trend_rule_without_warm_up_has_no_figure():
    r = rows([100.0] * 300)
    assert bl.measure(r, "sma200", T0 + timedelta(days=10)) is None
    assert bl.measure(r, "hold", T0 + timedelta(days=10)) is not None


def test_trend_rule_flat_in_a_fall_and_pays_per_entry():
    up = np.linspace(100, 200, bl.WARMUP + 20)
    closes = np.r_[up, np.linspace(199, 50, 60), np.linspace(52, 150, 300)]
    start = T0 + timedelta(days=bl.WARMUP)
    c = Costs("X", spread=0.1, commission=0.0, slippage=0.0)
    trend = bl.measure(rows(closes), "sma200", start, costs=c)
    hold = bl.measure(rows(closes), "hold", start, costs=c)
    assert trend["entries"] >= 2 and 0 < trend["exposure"] < 1
    assert trend["costs_pct"] == pytest.approx(-0.1 * trend["entries"] / closes[bl.WARMUP - 1] * 100, abs=0.01)
    assert trend["dd_pct"] > hold["dd_pct"]                     # stood aside in the fall


def test_drawdown_from_the_peak_in_days_of_swing():
    got = bl.measure(rows([100, 110, 90, 95]), "hold", T0)
    assert got["dd_pct"] == pytest.approx(-20.0)                # +10 then down to -10
    sd = np.std([0, 10, -20, 5], ddof=1)
    assert got["dd_sd"] == pytest.approx(round(-20 / sd, 1))
    assert got["worst_12m_end"] is None                         # under a year: no 12-month window


def test_worst_12_months_is_a_rolling_window():
    closes = np.r_[np.linspace(100, 200, 400), np.linspace(200, 120, 100), np.linspace(120, 160, 300)]
    got = bl.measure(rows(closes), "hold", T0)
    end = datetime.fromisoformat(got["worst_12m_end"]).replace(tzinfo=UTC)
    assert T0 + timedelta(days=762) <= end <= T0 + timedelta(days=766)    # from the peak (day 399), 365 days on
    assert -46 < got["worst_12m_pct"] < -44                     # 200 -> ~155, in % of the first price (100)


def test_score_is_the_swing_score_of_the_daily_results():
    from tradelab.evolver.score import score
    closes = [100, 101, 100.5, 102, 101.5, 103]
    got = bl.measure(rows(closes), "hold", T0)
    daily = {k: v for k, v in enumerate(np.diff(np.r_[100.0, closes]).tolist())}
    assert got["score"] == pytest.approx(round(score(daily), 3))


# ---------------- run(): the symbols, the periods, the holdout ----------------
class FakeCache:
    """D1 rows straight from memory; records every load's end."""

    def __init__(self, tmp, data: dict):
        self.root, self.data, self.loads = tmp, data, []
        self.source = bl._ReadOnly("broker")
        for s in data:
            (tmp / "broker" / s / "M1").mkdir(parents=True)

    def coverage(self, symbol):
        r = self.data[symbol]
        return [[float(r[0, 0]), float(r[-1, 0] + DAY)]]

    def load_rows(self, symbol, tf, start, end, until=None):
        self.loads.append((symbol, end, until))
        r = self.data[symbol]
        return r[(r[:, 0] >= start.timestamp()) & (r[:, 0] + DAY <= until.timestamp())]


@pytest.fixture
def root(tmp_path):
    (tmp_path / "control").mkdir()
    (tmp_path / "config").mkdir()
    (tmp_path / "control" / "symbols.yaml").write_text("active: [OLD, NEW]\n", encoding="utf-8")
    (tmp_path / "config" / "costs.yaml").write_text(
        "symbols:\n  OLD: {spread: 0.1, commission: 0, slippage: 0, swap: {long: -0.01, short: 0, triple: none}}\n"
        "  NEW: {spread: 0.1, commission: 0, slippage: 0}\n", encoding="utf-8")
    return tmp_path


def daily_rows(a: datetime, b: datetime, drift=0.05):
    n = int((b - a).total_seconds() // DAY)
    return rows(100 + drift * np.arange(n), t0=a)


def test_run_reads_nothing_past_the_holdout_and_marks_late_history(root, tmp_path):
    now = datetime(2026, 10, 12, tzinfo=UTC)
    sealed = holdout_start(now)
    a10, _ = period_range("10Y", now)
    a3, _ = period_range("3Y", now)
    cache = FakeCache(tmp_path / "bars", {"OLD": daily_rows(a10 - timedelta(days=500), now),
                                           "NEW": daily_rows(a3 - timedelta(days=30), now)})
    out = bl.run(root, tmp_path / "data", now, cache=cache)
    assert len(out) == 2 * len(bl.RULES) * len(bl.PERIODS)
    assert all(u <= sealed for _, _, u in cache.loads)
    by = {(r["symbol"], r["rule"], r["period"]): r for r in out}
    assert by[("OLD", "hold", "10Y")]["total_pct"] > 0 and by[("OLD", "hold", "10Y")]["swaps_pct"] < 0
    assert by[("OLD", "hold", "10Y")]["end"] == f"{sealed:%Y-%m-%d}"
    assert by[("NEW", "hold", "3Y")]["total_pct"] is not None
    assert by[("NEW", "sma200", "3Y")]["note"] == "too little warm-up"
    assert by[("NEW", "hold", "10Y")]["note"].startswith("history from")


def test_step_writes_the_report_once_a_week_and_when_the_periods_move(root, tmp_path, monkeypatch):
    now = datetime(2026, 10, 12, tzinfo=UTC)
    fake = [{"symbol": "OLD", "rule": r, "period": p, "start": "2016-04-01", "end": "2026-04-01", "total_pct": 12.5,
             "score": 1.234, "dd_sd": -40.0, "swaps_pct": -3.0, "worst_12m_end": "2022-09-30", "worst_12m_pct": -8.0,
             "note": ""}
            for r in bl.RULES for p in bl.PERIODS]
    monkeypatch.setattr(bl, "run", lambda root, data, now: fake)
    data = tmp_path / "data"
    assert bl.due(data, now)
    assert "results/BASELINES.md" in bl.step(root, data, now)
    md = (root / bl.MD).read_text(encoding="utf-8")
    assert "## 10Y" in md and "| OLD | +12% · 1.23 · -40 |" in md and "-8% to 2022-09-30" in md
    with (root / bl.CSV).open(encoding="utf-8") as f:
        got = list(csv.DictReader(f))
    assert len(got) == len(fake) and got[0]["score"] == "1.234"
    assert bl.step(root, data, now + timedelta(days=1)) is None
    assert bl.due(data, now + timedelta(days=7))
    assert bl.due(data, datetime(2026, 11, 1, tzinfo=UTC))       # a new month moves the holdout's start


def test_d1_rows_from_the_real_cache_stop_before_the_end(tmp_path):
    from tradelab.broker.base import Bar
    from tradelab.market.bar_cache import BarCache
    cache = BarCache(tmp_path, bl._ReadOnly("broker"))
    t0 = datetime(2024, 1, 1, tzinfo=UTC)                     # BTCUSD: UTC days
    bars = [Bar(t0 + timedelta(hours=h), 100 + h, 101 + h, 99 + h, 100.5 + h, 1) for h in range(24 * 5)]
    cache._write("BTCUSD", "M1", bars)
    cache._save_coverage("BTCUSD", "M1", [[t0.timestamp(), (t0 + timedelta(days=5)).timestamp()]])
    got = bl.d1_rows(cache, "BTCUSD", t0 - timedelta(days=30), t0 + timedelta(days=3, hours=6))
    assert [datetime.fromtimestamp(t, UTC).day for t in got[:, 0]] == [1, 2, 3]   # the 4th isn't over by the end
    assert got[0, 1] == 100 and got[0, 4] == 100.5 + 23


def test_d1_rows_in_chunks_lose_no_bar_across_a_boundary(tmp_path):
    from tradelab.broker.base import Bar
    from tradelab.market.bar_cache import BarCache
    cache = BarCache(tmp_path, bl._ReadOnly("broker"))
    t0 = datetime(2024, 1, 1, tzinfo=UTC)                     # EURUSD: days close 17:00 New York
    bars = [Bar(t0 + timedelta(hours=h), 1 + h / 1e4, 1 + h / 1e4, 1 + h / 1e4, 1 + h / 1e4, 1) for h in range(24 * 12)]
    cache._write("EURUSD", "M1", bars)
    cache._save_coverage("EURUSD", "M1", [[t0.timestamp(), (t0 + timedelta(days=12)).timestamp()]])
    end = t0 + timedelta(days=12)
    whole = bl.d1_rows(cache, "EURUSD", t0, end, chunk=timedelta(days=400))
    chunked = bl.d1_rows(cache, "EURUSD", t0, end, chunk=timedelta(days=2, hours=7))
    assert len(whole) >= 9 and np.array_equal(whole, chunked)


def test_the_knowledge_lane_queues_the_baselines_when_due(tmp_path, monkeypatch):
    from tradelab.research.planners import KnowledgePlanner
    data = tmp_path / "data"
    (data / "bars" / "broker" / "XAUUSD" / "M1").mkdir(parents=True)
    (data / "bars" / "broker" / "XAUUSD" / "M1" / "2024-01.csv.gz").write_bytes(b"")
    monkeypatch.setenv("BROKER", "broker")
    now = datetime(2026, 10, 12, tzinfo=UTC)
    assert bl.ready(data, now)
    p = KnowledgePlanner(tmp_path, data)
    p.refresh(now)
    t = next(t for t in p.tasks if t.kind == "baselines")
    assert t.exclusive and t.fn is bl.step
