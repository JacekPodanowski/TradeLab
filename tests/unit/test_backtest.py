"""The backtester (README Phase 3, TODO.md §3 Part 2): fills, costs, stops and targets inside a bar, exits,
month checkpoints, no lookahead, and the shadow outcomes, on bar sequences with hand-computed R."""
import copy
import json
import threading
from datetime import datetime, timedelta, timezone
from pathlib import Path

import pytest
import yaml

from tradelab.backtest.engine import BackfillEngine
from tradelab.backtest.shadow import outcomes
from tradelab.broker.base import Bar
from tradelab.execution.costs import Costs
from tradelab.market.bar_cache import BarCache, resample
from tradelab.research.backfill import Backfill, Cell, add_months, months
from tradelab.strategy import synthetic
from tradelab.symbols import trading_day

ROOT = Path(__file__).resolve().parents[2]
UTC = timezone.utc
T0 = datetime(2026, 3, 2, tzinfo=UTC)                  # a Monday
FREE = {"EURUSD": Costs("EURUSD", 0.0, 0.0, 0.0)}
DAYS = ["mon", "tue", "wed", "thu", "fri", "sat", "sun"]


def strategy(tmp_path, **close):
    """Long when an M15 bar's volume is 7, short when it is 8; stop 10 pips (0.0010) from the signal close, 2R target."""
    doc = {"tsf": "1.1", "meta": {"id": "bt", "version": 1},
           "market": {"symbols": ["EURUSD"], "timeframes": ["M15"]},
           "session": {"timezone": "UTC", "days": DAYS, **close.pop("session", {})},
           "open": {"long": {"trigger": "volume == 7"}, "short": {"trigger": "volume == 8"}, "one_position": True},
           "close": {"stop_loss": {"pips": 10}, "take_profit": {"r": 2}, **close}}
    p = tmp_path / "bt.tsf.yaml"
    p.write_text(yaml.safe_dump(doc), encoding="utf-8")
    return p


def m15(t, o, c, vol=0, path=()):
    """One M15 bar as 15 M1 bars: opens at o, visits the prices in `path` one minute each (in order), ends at c."""
    pts = [o, *path, c]
    out, px = [], o
    for k in range(15):
        target = pts[min(k + 1, len(pts) - 1)] if k < len(pts) - 1 else c
        hi, lo = max(px, target), min(px, target)
        out.append(Bar(t + timedelta(minutes=k), px, hi, lo, target, vol if k == 0 else 0))
        px = target
    return out


def run(path, bars15, costs=FREE, split=None):
    """Backtest the M15 bars given as [(o, c, vol, path)] from T0 on; returns the summary."""
    m1 = []
    for k, (o, c, vol, pth) in enumerate(bars15):
        m1 += m15(T0 + timedelta(minutes=15 * k), o, c, vol, pth)
    end = T0 + timedelta(minutes=15 * len(bars15))
    eng = BackfillEngine(costs=costs)
    st = eng.start(path, "EURUSD", "M15", T0, end, {"M15": []})
    st = eng.run_month(st, {"M15": resample(m1, "M15"), "M1": m1})
    return eng.finish(st)


def flat(px, n, vol=0):
    return [(px, px, vol, ())] * n


# ---------------- fills and exits, by hand ----------------
def test_long_fills_at_the_next_open_and_takes_profit(tmp_path):
    # signal at 1.1000 (sl 1.0990, tp 1.1020); the next bar opens at 1.1002: R from the fill = 0.0018 / 0.0012
    s = run(strategy(tmp_path), [(1.1, 1.1, 7, ()), (1.1002, 1.1021, 0, (1.1021,))] + flat(1.1021, 2))
    assert s["trades"] == 1 and s["exits"] == {"TP": 1}
    assert s["r"] == pytest.approx(1.5, abs=1e-4) and s["trade_log"][0][0].endswith("00:15:00+00:00")


def test_the_signal_bar_close_never_fills(tmp_path):
    # the close is 1.1000, the next open 1.1005: the fill is 1.1005, so a stop at 1.0990 is 0.0015 away -> -1R
    s = run(strategy(tmp_path), [(1.1, 1.1, 7, ()), (1.1005, 1.0985, 0, (1.0985,))] + flat(1.0985, 2))
    assert s["r"] == pytest.approx(-1.0, abs=1e-4) and s["exits"] == {"SL": 1}


def test_short_pays_the_spread_and_its_stop_triggers_on_the_ask(tmp_path):
    c = {"EURUSD": Costs("EURUSD", spread=0.0002, commission=0.0001, slippage=0.0001)}
    # short at market: the bid 1.1000 - half the slippage = 1.09995; stop 1.1010 (ask); the bid high 1.1008 + spread
    # touches it; a stop pays the full slippage: exit 1.1011: R = (1.09995 - 1.1011 - 0.0001) / (1.1010 - 1.09995) = -25/21
    s = run(strategy(tmp_path), [(1.1, 1.1, 8, ()), (1.1, 1.1, 0, (1.1008,))] + flat(1.1, 2), costs=c)
    assert s["exits"] == {"SL": 1} and s["r"] == pytest.approx(-25 / 21, abs=1e-4)
    # without costs the same bar doesn't reach the stop (bid 1.1008 < 1.1010)
    assert run(strategy(tmp_path), [(1.1, 1.1, 8, ()), (1.1, 1.1, 0, (1.1008,))] + flat(1.1, 2))["exits"] == {"END": 1}


def test_long_costs_in_r(tmp_path):
    c = {"EURUSD": Costs("EURUSD", spread=0.0002, commission=0.0001, slippage=0.0001)}
    # a market fill: 1.1000 + 0.0002 + half the slippage 0.00005 = 1.10025, risk 0.00125; the target 1.1020 is a
    # limit on the bid (no slippage)
    s = run(strategy(tmp_path), [(1.1, 1.1, 7, ()), (1.1, 1.1021, 0, (1.1021,))] + flat(1.1021, 2), costs=c)
    assert s["r"] == pytest.approx((1.1020 - 1.10025 - 0.0001) / 0.00125, abs=1e-4)
    assert s["costs"] == {"spread": 0.0002, "commission": 0.0001, "slippage": 0.0001, "market_slip": 0.5}


def test_each_trade_says_how_far_it_went_and_how_far_price_went_after_it(tmp_path):
    # T-69: filled at 1.1000 (risk 0.0010); minute 0 rises to 1.1015 (+1.5R), minute 1 falls through the stop to
    # 1.0989 (-1.1R: the minutes up to the exit), minute 2 comes back to 1.1004: held one minute, so the minute
    # after the exit counts: post_r = (1.1004 - 1.0990) / 0.0010 = 1.4
    s = run(strategy(tmp_path), [(1.1, 1.1, 7, ()), (1.1, 1.1004, 0, (1.1015, 1.0989))] + flat(1.0985, 3))
    from tradelab.backtest.engine import TRADE_FIELDS
    assert TRADE_FIELDS[-4:] == ["mfe_r", "mae_r", "post_r", "risk"] and s["exits"] == {"SL": 1}
    row = dict(zip(TRADE_FIELDS, s["trade_log"][0]))
    assert row["mfe_r"] == pytest.approx(1.5) and row["mae_r"] == pytest.approx(-1.1) and row["post_r"] == pytest.approx(1.4)
    assert row["risk"] == pytest.approx(0.001)
    # a target at 1.1020 in minute 1 (held one minute): the next minute reaches 1.1024, the one after doesn't count
    s = run(strategy(tmp_path), [(1.1, 1.1, 7, ()), (1.1, 1.1026, 0, (1.1005, 1.1021, 1.1024, 1.1030))] + flat(1.1, 2))
    row = dict(zip(TRADE_FIELDS, s["trade_log"][0]))
    assert row["exit_reason"] == "TP" and row["mfe_r"] == pytest.approx(2.1) and row["post_r"] == pytest.approx(0.4)


def test_a_gap_through_the_stop_fills_at_the_open(tmp_path):
    # filled at 1.1000 (risk 0.0010); the next bar opens at 1.0980, below the stop: out at 1.0980 = -2R
    s = run(strategy(tmp_path), [(1.1, 1.1, 7, ()), (1.1, 1.1, 0, ()), (1.098, 1.098, 0, ())] + flat(1.098, 1))
    assert s["r"] == pytest.approx(-2.0, abs=1e-4) and s["exits"] == {"SL": 1}


@pytest.mark.parametrize("path,exit_,r", [((1.1021, 1.0989), "TP", 2.0), ((1.0989, 1.1021), "SL", -1.0)])
def test_both_levels_in_one_bar_are_settled_on_m1(tmp_path, path, exit_, r):
    s = run(strategy(tmp_path), [(1.1, 1.1, 7, ()), (1.1, 1.1, 0, path)] + flat(1.1, 2))
    assert s["exits"] == {exit_: 1} and s["r"] == pytest.approx(r, abs=1e-4)
    assert s["both_in_bar"] == 1 and s["stop_first"] == 0


def test_one_minute_touching_both_takes_the_stop_and_is_counted(tmp_path):
    m1 = m15(T0, 1.1, 1.1, 7) + [Bar(T0 + timedelta(minutes=15), 1.1, 1.1025, 1.0985, 1.1)] + \
        [Bar(T0 + timedelta(minutes=16 + k), 1.1, 1.1, 1.1, 1.1) for k in range(44)]
    eng = BackfillEngine(costs=FREE)
    st = eng.start(strategy(tmp_path), "EURUSD", "M15", T0, T0 + timedelta(hours=1), {"M15": []})
    s = eng.finish(eng.run_month(st, {"M15": resample(m1, "M15"), "M1": m1}))
    assert s["exits"] == {"SL": 1} and s["r"] == pytest.approx(-1.0) and s["stop_first"] == 1 and s["both_in_bar"] == 1


def test_time_exit_closes_at_the_next_open(tmp_path):
    # held 30 min from the signal close (00:15) at the 00:45 close -> out at the 00:45 open of the next bar: 1.1005
    s = run(strategy(tmp_path, time_exit="30m"), [(1.1, 1.1, 7, ()), (1.1, 1.1, 0, ()), (1.1, 1.1003, 0, ()),
                                                  (1.1005, 1.1005, 0, ())] + flat(1.1005, 2))
    assert s["exits"] == {"TIME": 1} and s["r"] == pytest.approx(0.5, abs=1e-4)


def test_time_exit_bars_reads_a_param(tmp_path):
    # `time_exit_bars: $n` (and `session.max_hold_bars`) resolve from params, as every other number does
    p = strategy(tmp_path, time_exit_bars="$n")
    doc = yaml.safe_load(p.read_text(encoding="utf-8"))
    doc["params"] = {"n": 2}
    p.write_text(yaml.safe_dump(doc), encoding="utf-8")
    s = run(p, [(1.1, 1.1, 7, ()), (1.1, 1.1, 0, ()), (1.1, 1.1003, 0, ()), (1.1005, 1.1005, 0, ())] + flat(1.1005, 2))
    assert s["exits"] == {"TIME": 1} and s["r"] == pytest.approx(0.5, abs=1e-4)


def test_flatten_closes_at_the_next_open(tmp_path):
    p = strategy(tmp_path, session={"flatten": {"at": "00:45"}, "entry_windows": [["00:00", "00:20"]]})
    s = run(p, [(1.1, 1.1, 7, ()), (1.1, 1.1, 0, ()), (1.1, 1.1, 0, ()), (1.0996, 1.0996, 0, ())] + flat(1.0996, 2))
    assert s["exits"] == {"FLATTEN": 1} and s["r"] == pytest.approx(-0.4, abs=1e-4)


def test_a_fill_already_beyond_the_stop_is_skipped_and_counted(tmp_path):
    s = run(strategy(tmp_path), [(1.1, 1.1, 7, ()), (1.0985, 1.0985, 0, ())] + flat(1.0985, 2))
    assert s["trades"] == 0 and s["skipped"] == 1 and s["skipped_why"] == {"SL_PASSED": 1}


def test_break_even_moves_the_stop_and_the_shadows_show_what_it_cost(tmp_path):
    # BE at 1R (lock 0): the stop goes to the entry; price then drops to 1.0989 (the first stop) and rises to
    # the target. Real: BE exit at 0R. static_bracket (the first bracket untouched) and no_manage (the same, with
    # the strategy's own exits, which don't fire here) both run on after the real exit to the first stop: -1R.
    p = strategy(tmp_path, break_even={"at_r": 1.0, "lock_r": 0.0})
    s = run(p, [(1.1, 1.1, 7, ()), (1.1, 1.1011, 0, (1.1011,)), (1.1011, 1.0989, 0, (1.0989,)),
                (1.0989, 1.1021, 0, (1.1021,))] + flat(1.1021, 1))
    assert s["exits"] == {"BE": 1} and s["r"] == pytest.approx(0.0, abs=1e-4)
    assert s["trade_log"][0][5:7] == [pytest.approx(-1.0), pytest.approx(-1.0)]
    # the price comes back up to the target before the first stop: both shadows +2R after the BE exit
    s = run(p, [(1.1, 1.1, 7, ()), (1.1, 1.1011, 0, (1.1011,)), (1.1011, 1.0995, 0, (1.0995,)),
                (1.0995, 1.1021, 0, (1.1021,))] + flat(1.1021, 1))
    assert s["r"] == pytest.approx(0.0, abs=1e-4) and s["trade_log"][0][5:7] == [pytest.approx(2.0), pytest.approx(2.0)]
    assert s["shadow"]["static_bracket_r"] == pytest.approx(2.0)
    # with a 45 min time exit: no_manage leaves on it (the 01:00 close -> the next open, 1.0997 = -0.3R), while
    # static_bracket (no exits but its levels) runs on to the target
    p = strategy(tmp_path, break_even={"at_r": 1.0, "lock_r": 0.0}, time_exit="45m")
    s = run(p, [(1.1, 1.1, 7, ()), (1.1, 1.1011, 0, (1.1011,)), (1.1011, 1.0995, 0, (1.0995,)),
                (1.0995, 1.0995, 0, ()), (1.0997, 1.1021, 0, (1.1021,))] + flat(1.1021, 1))
    assert s["exits"] == {"BE": 1} and s["trade_log"][0][5:7] == [pytest.approx(2.0), pytest.approx(-0.3)]


def test_one_position_and_the_summary(tmp_path):
    # a second long signal while the first is open is rejected (one_position); then TP +2, SL -1, TP +2
    up, down = (1.1, 1.1021, 0, (1.1021,)), (1.1, 1.0989, 0, (1.0989,))
    s = run(strategy(tmp_path), [(1.1, 1.1, 7, ()), (1.1, 1.1, 7, ()), up, (1.1, 1.1, 7, ()), down,
                                 (1.1, 1.1, 7, ()), up] + flat(1.1, 1))
    assert s["trades_r"] == [pytest.approx(2.0), pytest.approx(-1.0), pytest.approx(2.0)]
    assert s["trades"] == 3 and s["r"] == pytest.approx(3.0) and s["pf"] == pytest.approx(4.0)
    assert s["max_dd_r"] == pytest.approx(1.0) and s["sd_r"] == pytest.approx(3 ** 0.5, abs=1e-3)
    assert json.loads(json.dumps(s)) == s                                   # the summary is plain JSON


# ---------------- months, checkpoints, lookahead ----------------
def real_like(days=75, seed=3):
    s = synthetic.m1("EURUSD", days, seed, start=datetime(2026, 1, 5, tzinfo=UTC))
    return [Bar(datetime.fromtimestamp(t, UTC), o, h, lo, c, v)
            for t, o, h, lo, c, v in zip(s.time, s.open, s.high, s.low, s.close, s.volume)]


def breakout(tmp_path, tf):
    doc = {"tsf": "1.1", "meta": {"id": "brk", "version": 1}, "market": {"symbols": ["EURUSD"], "timeframes": [tf]},
           "session": {"timezone": "UTC", "days": DAYS[:5]},
           "indicators": {"atr": {"fn": "atr", "length": 5}},
           "open": {"long": {"trigger": "close > highest(high, 3)[1]"}, "short": {"trigger": "close < lowest(low, 3)[1]"},
                    "one_position": True},
           "close": {"stop_loss": {"atr": 1.0}, "take_profit": {"r": 1.5}, "time_exit": "1d",
                     "break_even": {"at_r": 1.0, "lock_r": 0.1}}}
    p = tmp_path / f"brk_{tf}.tsf.yaml"
    p.write_text(yaml.safe_dump(doc), encoding="utf-8")
    return p


def backtest_months(path, tf, m1, start, end, roundtrip=True, one_chunk=False):
    """What run_cell does: warm-up bars first, then every month's bars (M1 too); `roundtrip` = JSON between months."""
    day = trading_day("EURUSD")
    all_tf = resample(m1, tf, day=day)
    eng = BackfillEngine(costs={"EURUSD": Costs("EURUSD", 0.00002, 0.00007, 0.00002)})
    st = eng.start(path, "EURUSD", tf, start, end, {tf: [b for b in all_tf if b.time < start][-200:]})
    chunks = [(start, end)] if one_chunk else months(start, end)
    for m0, m1_ in chunks:
        bars = {tf: [b for b in all_tf if m0 <= b.time < m1_ and b.time + timedelta(minutes={"M15": 15, "H4": 240}[tf]) <= end],
                "M1": [b for b in m1 if m0 <= b.time < m1_]}
        st = eng.run_month(st, bars)
        if roundtrip:
            st = json.loads(json.dumps(st))
    return eng.finish(st)


@pytest.mark.parametrize("tf", ["M15", "H4"])
def test_month_checkpoints_give_the_same_result_as_one_run(tmp_path, tf):
    m1 = real_like()
    start, end = datetime(2026, 1, 20, tzinfo=UTC), datetime(2026, 3, 18, tzinfo=UTC)
    p = breakout(tmp_path, tf)
    one = backtest_months(p, tf, m1, start, end, roundtrip=False, one_chunk=True)
    split = backtest_months(p, tf, m1, start, end)
    assert one["trades"] >= 10
    assert split["trade_log"] == one["trade_log"] and split == one


def test_no_lookahead_future_bars_never_change_the_past(tmp_path):
    m1 = real_like(40)
    start = datetime(2026, 1, 12, tzinfo=UTC)
    p = breakout(tmp_path, "M15")
    short = backtest_months(p, "M15", m1, start, datetime(2026, 1, 30, tzinfo=UTC))
    long_ = backtest_months(p, "M15", m1, start, datetime(2026, 2, 12, tzinfo=UTC))
    closed = [t for t in short["trade_log"] if t[4] != "END"]
    assert closed and long_["trade_log"][:len(closed)] == [t[:5] + long_["trade_log"][i][5:] for i, t in enumerate(closed)]


def test_the_library_runs_on_synthetic_bars():
    """Every library strategy's first track backtests a month of synthetic M1 without an error."""
    from tradelab.research.backfill import warmup_plan
    from tradelab.strategy.series import split_key
    from tradelab.strategy.spec import load, tracks
    eng = BackfillEngine()
    for p in sorted((ROOT / "strategies").glob("*/v*.tsf.yaml")):
        doc = load(p)
        trs = tracks(doc)                                    # a familiar symbol first, else its own first track
        sym, tf = next(((s, t) for s, t in trs if s in ("EURUSD", "XAUUSD", "NAS100", "BTCUSD", "XTIUSD")), trs[0])
        def bars(s):                                         # another symbol's key ("US500:D1") gets its own bars
            base = synthetic.m1(s, 45, 11, start=datetime(2026, 1, 5, tzinfo=UTC))
            return [Bar(datetime.fromtimestamp(t, UTC), o, h, lo, c, v)
                    for t, o, h, lo, c, v in zip(base.time, base.open, base.high, base.low, base.close, base.volume)]
        m1 = bars(sym)
        start, end = datetime(2026, 2, 1, tzinfo=UTC), datetime(2026, 2, 18, tzinfo=UTC)
        plan = warmup_plan(doc, sym, tf)

        def frame(key, a=None, z=None):
            other, x = split_key(key)
            s = other or sym
            return resample(m1 if s == sym else bars(s), x, a, z, day=trading_day(s))
        warm = {x: [b for b in frame(x) if b.time < start][-n:] for x, n in plan.items()}
        st = eng.start(p, sym, tf, start, end, warm)
        st = eng.run_month(st, {**{x: frame(x, start, end) for x in plan},
                                "M1": [b for b in m1 if start <= b.time < end]})
        s = eng.finish(json.loads(json.dumps(st)))
        assert s["trades"] == len(s["trades_r"]), p


def test_months_before_the_symbols_first_bar_are_skipped():
    """A 10Y cell starts before BTC's first bar: empty months must not reach the indicators (adx on [] failed)."""
    from tradelab.research.backfill import warmup_plan
    from tradelab.strategy.spec import load
    p = ROOT / "strategies" / "archive" / "donchian_trend" / "v1.tsf.yaml"
    eng = BackfillEngine()
    plan = warmup_plan(load(p), "BTCUSD", "H1")
    st = eng.start(p, "BTCUSD", "H1", datetime(2016, 3, 1, tzinfo=UTC), datetime(2016, 6, 1, tzinfo=UTC),
                   {x: [] for x in plan})
    for _ in range(3):
        st = eng.run_month(st, {x: [] for x in {*plan, "M1"}})
    assert eng.finish(st)["trades"] == 0


# ---------------- through the backfill ----------------
class Source:
    name = "fake"

    def __init__(self, m1):
        self.m1 = m1

    def fetch(self, symbol, tf, start, end):
        return [b for b in self.m1 if start <= b.time < end]


def test_the_backfill_runs_a_cell_and_writes_the_result(tmp_path):
    root = tmp_path / "repo"
    (root / "strategies" / "brk").mkdir(parents=True)
    doc = yaml.safe_load(breakout(tmp_path, "M15").read_text())
    (root / "strategies" / "brk" / "v1.tsf.yaml").write_text(yaml.safe_dump(doc))
    now = datetime(2026, 9, 29, tzinfo=UTC)                  # 1Y = 2025-03 .. 2026-02; bars from 2026-01-05 on
    m1 = real_like(55, 5)
    bf = Backfill(root, tmp_path / "data", lambda: BarCache(tmp_path / "bars", Source(m1)), BackfillEngine(root=ROOT),
                  results_dir=tmp_path / "results")
    cell = Cell("brk", 1, "EURUSD", "M15", "1Y", "strategies/brk/v1.tsf.yaml")
    assert bf.run_cell(cell, threading.Event(), now=now) == "done", bf.state["cells"][cell.key].get("error")
    out = json.loads((tmp_path / "data/research/backfill/brk/v1/EURUSD_M15_1Y.json").read_text())
    assert {"r", "trades", "pf", "max_dd_r", "sd_r", "trades_r", "exits", "skipped"} <= set(out)
    assert out["trades"] == len(out["trades_r"]) > 0
    summary = bf.state["cells"][cell.key]["summary"]
    assert "trades_r" not in summary and summary["trades"] == out["trades"]          # the state stays small
    assert summary["score"] is not None and summary["sd_day"] > 0 and summary["score_days"] > 20   # T-119
    from tradelab.backtest.run import backtest
    one = backtest(root / "strategies/brk/v1.tsf.yaml", "EURUSD", "M15", datetime(2026, 1, 5, tzinfo=UTC),
                   datetime(2026, 2, 1, tzinfo=UTC), cache=BarCache(tmp_path / "bars", Source(m1)))
    assert len(one["days"]) >= 19 and all(isinstance(d, int) for d in one["days"])      # the days with bars
    assert f"{out['trades']}tr" in bf.write_summary(now).read_text()
    # a cell that only cached its bars while the engine didn't exist (blocked) runs every month once it does
    bf0 = Backfill(root, tmp_path / "data0", lambda: BarCache(tmp_path / "bars", Source(m1)), None,
                   results_dir=tmp_path / "results0")
    assert bf0.run_cell(cell, threading.Event(), now=now) == "blocked"
    bf0.engine = BackfillEngine(root=ROOT)
    assert bf0.run_cell(cell, threading.Event(), now=now) == "done"
    assert bf0.state["cells"][cell.key]["summary"]["trades"] == out["trades"]


# ---------------- shadow outcomes ----------------
def bars(prices, t=T0):
    """M1 bars from (open, high, low, close) tuples."""
    return [Bar(t + timedelta(minutes=k), *p) for k, p in enumerate(prices)]


def test_shadow_static_bracket_and_no_manage():
    m1 = bars([(1.1, 1.1005, 1.0995, 1.1), (1.1, 1.1011, 1.1, 1.101), (1.101, 1.1021, 1.101, 1.102)])
    # the real trade left at minute 1 (until): no_manage closes at that minute's open, the bracket runs on to TP
    o = outcomes("long", 1.1, 1.099, 1.102, m1, T0 + timedelta(minutes=1))
    assert o["static_bracket_r"] == pytest.approx(2.0) and o["static_bracket_exit"] == "TP"
    assert o["no_manage_r"] == pytest.approx(0.0) and o["no_manage_exit"] == "UNTIL"
    # the bracket filled before the real exit: both are that fill
    o = outcomes("long", 1.1, 1.099, 1.102, m1, T0 + timedelta(minutes=10))
    assert o["no_manage_r"] == o["static_bracket_r"] == pytest.approx(2.0)


def test_shadow_short_on_the_ask_with_costs_and_stop_first():
    c = Costs("EURUSD", spread=0.0002, commission=0.0, slippage=0.0001)
    # the ask (bid high 1.1009 + 0.0002) passes the stop 1.1010: out at 1.1011, risk 0.0010 -> -1.1R
    o = outcomes("short", 1.1, 1.101, 1.098, bars([(1.1, 1.1009, 1.0999, 1.1)]), None, costs=c)
    assert o["static_bracket_r"] == pytest.approx(-1.1) and o["static_bracket_exit"] == "SL"
    o = outcomes("short", 1.1, 1.101, 1.098, bars([(1.1, 1.1015, 1.097, 1.1)]), None)
    assert o["static_bracket_exit"] == "SL" and o["stop_first"]
    o = outcomes("short", 1.1, 1.101, 1.098, bars([(1.1, 1.1005, 1.0995, 1.0996)]), None)
    assert o["static_bracket_exit"] == "OPEN" and o["static_bracket_r"] == pytest.approx(0.4)
    with pytest.raises(ValueError):
        outcomes("long", 1.1, 1.1, 1.2, [], None)


def test_without_a_first_target_there_is_no_static_bracket(tmp_path):
    # no take-profit: "held until the stop" would be buy-and-hold, not a measure of management -> None, counted
    p = strategy(tmp_path, take_profit=None, time_exit="30m")
    s = run(p, [(1.1, 1.1, 7, ()), (1.1, 1.1, 0, ()), (1.1, 1.1003, 0, ()), (1.1005, 1.1005, 0, ())] + flat(1.1005, 2))
    assert s["exits"] == {"TIME": 1} and s["trade_log"][0][5:7] == [None, pytest.approx(0.5)]
    assert s["shadow"]["static_no_tp"] == 1 and s["shadow"]["static_bracket_r"] == 0
    o = outcomes("long", 1.1, 1.099, None, bars([(1.1, 1.1005, 1.0989, 1.0995)]), None)
    assert o["static_bracket_r"] is None and o["static_bracket_exit"] == "NO_TP"
    assert o["no_manage_r"] == pytest.approx(-1.0) and o["no_manage_exit"] == "SL"


def test_a_batch_gives_a_cells_numbers_and_a_cell_from_an_older_cost_model_runs_again(tmp_path):
    root = tmp_path / "repo"
    (root / "strategies" / "brk").mkdir(parents=True)
    (root / "strategies" / "brk" / "v1.tsf.yaml").write_text(breakout(tmp_path, "M15").read_text())
    now = datetime(2026, 9, 29, tzinfo=UTC)
    m1 = real_like(55, 5)
    cell = Cell("brk", 1, "EURUSD", "M15", "1Y", "strategies/brk/v1.tsf.yaml")
    one = Backfill(root, tmp_path / "one", lambda: BarCache(tmp_path / "bars", Source(m1)), BackfillEngine(root=ROOT))
    assert one.run_cell(cell, threading.Event(), now=now) == "done"
    many = Backfill(root, tmp_path / "many", None, BackfillEngine(root=ROOT))
    many.batch_cache = BarCache(tmp_path / "bars", Source(m1))
    assert many.run_batch([cell], 1, now=now) == {cell.key: "done"}
    name = "research/backfill/brk/v1/EURUSD_M15_1Y.json"
    a, b = (json.loads((tmp_path / d / name).read_text()) for d in ("one", "many"))
    assert a == b and a["costs_v"] == BackfillEngine.costs_v                     # the same numbers, trade by trade
    assert one.state["cells"][cell.key]["summary"] == many.state["cells"][cell.key]["summary"]
    one.state["cells"][cell.key]["summary"].pop("costs_v")                       # as if measured under cost model 1
    assert one.status(cell, now) == "stale"
    one.batch_cache = BarCache(tmp_path / "bars", Source(m1))
    assert one.run_batch([cell], 1, now=now) == {cell.key: "done"}             # a rerun in a batch
    assert (tmp_path / "one" / name.replace(".json", ".costs_v1.json")).exists()
    assert one.state["cells"][cell.key]["summary"]["costs_v"] == BackfillEngine.costs_v and one.status(cell, now) == "done"
