"""analyzer/costs.py (T-157): the demo's fills measured per symbol x order type x hour against config/costs.yaml,
the median's interval, the >= 30 fills rule for a proposal, and the analyzer's nightly COSTS.md."""
import csv
import io
from datetime import datetime, timedelta, timezone

import pytest

from tradelab.analyzer import costs
from tradelab.analyzer.costs import MIN_FILLS, measure, median_ci, report, samples

UTC = timezone.utc
NOW = datetime(2026, 10, 20, 15, 45, tzinfo=UTC)
# 2026-10-20 14:00 UTC = 10:00 New York (factor 1); 21:00 UTC = 17:00 New York (factor 6 for NAS100)
T_CASH = datetime(2026, 10, 20, 14, 0, tzinfo=UTC).timestamp()
T_ROLL = datetime(2026, 10, 20, 21, 0, tzinfo=UTC).timestamp()

COSTS = """market_slippage: 0.5
symbols:
  NAS100: {spread: 1.0, commission: 0.0, slippage: 0.5, market_slippage: 1.0,
           spread_by_hour: {timezone: America/New_York, factors: {17: 6.0}}}
  EURUSD: {spread: 0.00002, commission: 0.00007, slippage: 0.00002}
  XAUUSD: {spread: 0.15, commission: 0.07, slippage: 0.10, swap: {long: -0.45, short: 0.0, triple: wed}}
"""


@pytest.fixture
def root(tmp_path):
    (tmp_path / "config").mkdir()
    (tmp_path / "config" / "costs.yaml").write_text(COSTS)
    return tmp_path


def op(pid, slip=None, spread=None, t=T_CASH, symbol="NAS100", order_type=None, tf="M5"):
    """An `open` row as execution/trading.py writes it: the signal bar opened a bar before the fill."""
    o = {"position_id": pid, "symbol": symbol, "tf": tf, "side": "long", "open_bar": t - 300, "slippage": slip,
         "spread": spread, "opened_at": datetime.fromtimestamp(t, UTC).isoformat()}
    return o | ({"order_type": order_type} if order_type else {})


def tr(pid, reason, exit_px, sl=100.0, tp=110.0, side="long", t=T_CASH, symbol="NAS100"):
    return {"position_id": pid, "symbol": symbol, "side": side, "exit": exit_px, "sl": sl, "tp": tp,
            "exit_reason": reason, "exit_time": datetime.fromtimestamp(t, UTC).isoformat()}


def row(rows, typ, hour="all", symbol="NAS100"):
    return next(r for r in rows if r["type"] == typ and r["hour"] == hour and r["symbol"] == symbol)


# ---------------- the interval ----------------
def test_median_interval_from_order_statistics():
    assert median_ci([]) == (None, None)
    assert median_ci([1.0, 2.0, 3.0, 4.0]) == (None, None)           # P(all on one side) = 1/16 > 5%: no interval
    assert median_ci([float(i) for i in range(1, 6)]) == (1.0, 5.0)   # n 5: 1/32 <= 5%, the extremes
    lo, hi = median_ci([float(i) for i in range(1, 31)])
    assert (lo, hi) == (11.0, 20.0)                                   # n 30: k 11 (P(Bin < 11) = 0.049)


# ---------------- the samples ----------------
def test_samples_by_order_type_and_side():
    opens = [op("a", slip=4.0, spread=1.5), op("b", slip=0.2, order_type="stop"), op("c", slip=-0.1, order_type="limit"),
             op("a", slip=99.0)]                                          # a second Trader's copy: counted once
    trades = [tr("a", "SL", 99.0), tr("b", "TP", 110.5), tr("c", "SL", 101.0, sl=100.0, side="short"),
              tr("d", "OFFLINE_SL", 90.0), tr("e", "MANUAL", 105.0)]
    got = {(s["kind"], s["type"]): s["value"] for s in samples(opens, trades)}
    assert got[("slippage", "market")] == 4.0 and got[("slippage", "stop")] == 0.2 and got[("slippage", "limit")] == -0.1
    assert got[("spread", "spread")] == 1.5
    sl = [s["value"] for s in samples([], trades) if s["type"] == "sl_exit"]
    assert sorted(sl) == [1.0, 1.0]            # long out at 99 below its 100 stop: 1 worse; short at 101 above 100: 1 worse
    assert [s["value"] for s in samples([], trades) if s["type"] == "tp_exit"] == [-0.5]   # a target filled 0.5 better
    assert len(samples([], trades)) == 3       # the offline close and the manual one are no fills


def test_a_market_entry_pays_its_drift_from_the_bar_close():
    """A-25: the backtest fills at the bar close's quote, so a market entry costs the Trader's slippage against its
    fresh quote + the drift to that quote; from the open row or, as the Trader writes it, the order row."""
    opens = [op("a", slip=0.5), op("b", slip=0.5) | {"drift": -0.25}, op("c", slip=0.5), op("s", slip=0.2, order_type="stop")]
    orders = [{"position_id": "a", "drift": 3.0}, {"position_id": "s", "drift": 9.0}, {"position_id": "x"}]
    got = {(s["kind"], s["type"]): [] for s in samples(opens, [], costs.drift_by_position(orders))}
    for s in samples(opens, [], costs.drift_by_position(orders)):
        got[(s["kind"], s["type"])].append(s["value"])
    assert got[("slippage", "market")] == [3.5, 0.25, 0.5]   # c: an older row, already against the bar close's quote
    assert got[("drift", "market")] == [3.0, -0.25]          # the delay alone, beside it
    assert got[("slippage", "stop")] == [0.2]                # a stop entry has no drift: it fills at its own price


def test_the_drift_moves_the_proposal_and_never_makes_its_own(root):
    opens = [op(f"p{i}", slip=0.01 * i) for i in range(MIN_FILLS)]
    cheap = measure(opens, [], root)
    assert row(cheap, "market")["suggest"][1] == pytest.approx(0.145)   # without the drift: cheaper than the model
    orders = [{"position_id": f"p{i}", "drift": 2.0} for i in range(MIN_FILLS)]
    rows = measure(opens, [], root, orders)
    assert row(rows, "market")["suggest"][1] == pytest.approx(2.145)    # with it: the open's real cost
    d = next(r for r in rows if r["kind"] == "drift" and r["hour"] == "all")
    assert d["median"] == pytest.approx(2.0) and d["suggest"] is None
    md = report(rows, NOW)
    assert "## The Trader's delay" in md and "|NAS100|30|2|[2, 2]|93%|" in md


def test_spread_is_timed_at_the_signal_bars_close():
    s = [x for x in samples([op("a", spread=1.0, t=T_ROLL)], []) if x["kind"] == "spread"][0]
    assert s["t"] == T_ROLL                    # open_bar + the M5 bar = the moment the quote was taken


# ---------------- the model and the >= 30 rule ----------------
def test_the_models_figure_per_order_type(root):
    rows = measure([op("m", slip=1.0), op("s", slip=1.0, order_type="stop"), op("l", slip=0.0, order_type="limit")],
                   [tr("x", "SL", 99.0), tr("y", "TP", 110.0)], root)
    assert row(rows, "market")["model"] == 0.5          # market_slippage 1.0 x slippage 0.5 (the indices pay it whole)
    assert row(rows, "stop")["model"] == 0.5 and row(rows, "sl_exit")["model"] == 0.5
    assert row(rows, "limit")["model"] == 0.0 and row(rows, "tp_exit")["model"] == 0.0
    assert row(rows, "market", hour=10)["n"] == 1        # the local New York hour of the fill


def test_a_proposal_needs_30_fills_outside_the_model(root):
    few = measure([op(f"p{i}", slip=5.0 + 0.01 * i) for i in range(MIN_FILLS - 1)], [], root)
    assert row(few, "market")["suggest"] is None and "descriptive" in report(few, NOW)
    many = measure([op(f"p{i}", slip=5.0 + 0.01 * i) for i in range(MIN_FILLS)], [], root)
    key, v = row(many, "market")["suggest"]
    assert key == "slippage" and v == pytest.approx(5.145)        # the median / market_slippage 1.0
    assert row(many, "market")["x_model"] == pytest.approx(10.29)
    assert "**slippage 5.145**" in report(many, NOW)


def test_no_proposal_when_the_interval_holds_the_model(root):
    rows = measure([op(f"p{i}", slip=(-1.0) ** i * 2.0 + 0.5) for i in range(40)], [], root)   # median 0.5 = the model
    assert row(rows, "market")["lo"] <= 0.5 <= row(rows, "market")["hi"] and row(rows, "market")["suggest"] is None


def test_a_better_limit_fill_is_never_credited(root):
    rows = measure([op(f"p{i}", slip=-0.3, order_type="limit") for i in range(40)], [], root)
    assert row(rows, "limit")["suggest"] is None          # the model's 0 stays: a lower cost would flatter backtests
    worse = measure([op(f"p{i}", slip=0.3, order_type="limit") for i in range(40)], [], root)
    assert row(worse, "limit")["suggest"][1] == pytest.approx(0.3)


def test_spread_is_judged_against_the_hours_factor(root):
    at_roll = measure([op(f"p{i}", spread=6.0, t=T_ROLL) for i in range(40)], [], root)
    r = row(at_roll, "spread")
    assert r["x_model"] == pytest.approx(1.0) and r["suggest"] is None    # 6 points at 17:00 New York is the model
    wide = measure([op(f"p{i}", spread=2.0 + 0.01 * (i % 3)) for i in range(40)], [], root)
    key, v = row(wide, "spread")["suggest"]
    assert key == "spread" and v == pytest.approx(2.01)                  # the good-hours spread x the median ratio
    narrow = measure([op(f"p{i}", spread=0.5) for i in range(40)], [], root)
    assert row(narrow, "spread")["suggest"] == ("spread", 0.5) and "cheaper than the model" in report(narrow, NOW)


def test_report_and_csv(root):
    rows = measure([op(f"p{i}", slip=5.0, spread=1.0) for i in range(3)], [tr("x", "SL", 99.0)], root)
    md = report(rows, NOW)
    assert md.startswith("# COSTS 2026-10-20T15:45Z") and "## Proposals\n- none" in md and "stop exit" in md
    got = list(csv.DictReader(io.StringIO(costs.csv_text(rows))))
    assert {(g["kind"], g["type"], g["hour"]) for g in got} >= {("slippage", "market", "all"), ("spread", "spread", "10"),
                                                                  ("slippage", "sl_exit", "all")}
    assert measure([], [], root) == [] and "## Slippage by order type" in report([], NOW)
    assert "delay's drift, A-25)\n-" in report([], NOW) and "- none recorded yet" in report([], NOW)


def test_a_symbol_without_a_cost_line_is_still_measured(root):
    r = row(measure([op("a", slip=1.0, symbol="XYZ")], [], root), "market", symbol="XYZ")
    assert r["model"] is None and r["x_model"] is None and r["suggest"] is None


# ---------------- the swaps (A-02) ----------------
MON = datetime(2026, 10, 19, 15, 0, tzinfo=UTC)          # 11:00 New York; the rollover is 17:00 New York (21:00 UTC)
WED = datetime(2026, 10, 21, 15, 0, tzinfo=UTC)          # XAUUSD's triple day


def held(pid, t0, t1, swap, side="long", risk=100.0, entry=2000.0, sl=1990.0, symbol="XAUUSD"):
    """A trade row as the reconciler writes it: the swap in money, the risk at the fill (|entry - sl| = 10)."""
    return {"position_id": pid, "symbol": symbol, "side": side, "entry": entry, "initial_sl": sl, "risk_money": risk,
            "swap": swap, "exit_reason": "MANUAL", "exit": entry, "opened_at": t0.isoformat(), "exit_time": t1.isoformat()}


def test_a_swap_per_unit_and_night_from_the_risk_at_the_fill(root):
    day = timedelta(days=1)
    rows = measure([], [held("a", MON, MON + day, -9.0),                 # one night: -9 x 10 / 100 = -0.9 per unit
                        held("b", WED, WED + day, -27.0),                # the triple night counts three
                        held("c", MON, MON + timedelta(hours=2), -1.0),  # no rollover crossed: not a swap sample
                        held("d", MON, MON + day, None),                 # a trade from before the swap was recorded
                        held("e", MON, MON + day, -9.0, risk=0.0)], root)
    r = row(rows, "swap_long", symbol="XAUUSD")
    assert r["kind"] == "swap" and r["n"] == 2 and r["median"] == pytest.approx(-0.9)
    assert r["model"] == -0.45 and r["x_model"] == pytest.approx(2.0)
    assert [x["hour"] for x in rows if x["kind"] == "swap"] == ["all"]   # charged at the rollover: no hours


def test_a_swap_proposal_needs_30_trades_and_never_credits(root):
    day = timedelta(days=1)
    dear = measure([], [held(f"p{i}", MON, MON + day, -9.0 - 0.1 * (i % 3)) for i in range(MIN_FILLS)], root)
    key, v = row(dear, "swap_long", symbol="XAUUSD")["suggest"]
    assert key == "swap.long" and v == pytest.approx(-0.91)
    assert "swap, long: swap.long -0.91" in report(dear, NOW)
    few = measure([], [held(f"p{i}", MON, MON + day, -9.0) for i in range(MIN_FILLS - 1)], root)
    assert row(few, "swap_long", symbol="XAUUSD")["suggest"] is None
    paid_to_us = measure([], [held(f"p{i}", MON, MON + day, 2.0, side="short", sl=2010.0) for i in range(40)], root)
    r = row(paid_to_us, "swap_short", symbol="XAUUSD")
    assert r["median"] == pytest.approx(0.2) and r["model"] == 0.0 and r["suggest"] is None


def test_the_swaps_section(root):
    assert "## Swaps" in report([], NOW)
    md = report(measure([], [held("a", MON, MON + timedelta(days=1), -9.0)], root), NOW)
    assert "|XAUUSD|long|1|-0.9|-|-0.45|2.00x|descriptive (n < 30)|" in md


# ---------------- in the analyzer's nightly run ----------------
def test_the_nightly_run_writes_costs(tmp_path):
    from tests.unit.test_analyzer import SyntheticLab
    lab = SyntheticLab(tmp_path)
    t = NOW - timedelta(days=1)
    lab.add("open", t, op("p1", slip=0.00003, spread=0.00004, symbol="EURUSD", t=t.timestamp()), "p1")
    old = NOW - timedelta(days=60)                     # an order older than the 30 days of orders the reports read
    lab.add("order", old, {"symbol": "EURUSD", "slippage": 0.00003, "drift": 0.00002}, "p1")
    lab.add("trade", t, held("x", t - timedelta(days=1), t, -0.6, symbol="EURUSD", entry=1.1, sl=1.099), "x")
    lab.run("nightly")
    assert "|EURUSD|1|2e-05|-|" in lab.read("COSTS.md")          # the drift reached it through the journal
    assert "|EURUSD|long|1|-6e-06|" in lab.read("COSTS.md")      # and the swap: -0.6 x 0.001 / 100 a night
    assert "EURUSD" in lab.read("COSTS.md") and (tmp_path / "results" / "data" / "costs_measured.csv").exists()
    lab.run("brief", NOW + timedelta(hours=4))
    assert lab.read("COSTS.md").startswith("# COSTS 2026-10-20T15:45Z")    # only the nightly run writes it
