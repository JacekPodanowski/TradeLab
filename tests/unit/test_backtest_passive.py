"""A limit at the signal price (the Execution Lab, T-158): `open.<side>.order: {type: limit, offset_ticks, wait_bars,
then}` read by strategy/orders.py, filled by backtest/fills.py `passive_fill` on hand-built M1 bars
(test_backtest.py's): a touch is no fill, a trade-through fills at the limit, a gap fills at the limit not better,
the wait ends in a market order or a miss; the Trader refuses it until T-160."""
from datetime import timedelta

import numpy as np
import pytest
import yaml

from tradelab.backtest.engine import BackfillEngine
from tradelab.backtest.fills import passive_fill
from tradelab.execution.costs import Costs
from tradelab.market.bar_cache import resample
from tradelab.strategy import synthetic
from tradelab.strategy.engine import Track
from tradelab.strategy.invert import invert
from tradelab.strategy.orders import entry_orders
from tradelab.strategy.spec import SpecError
from tradelab.strategy.validate import validate_file

from .test_backtest import DAYS, FREE, T0, flat, m15, run
from .test_invert import ROOT, base_doc

SPREAD = {"EURUSD": Costs("EURUSD", spread=0.0002, commission=0.0, slippage=0.0)}


def passive(tmp_path, order, params=None):
    """Long when a bar's volume is 7, short when it is 8; stop 10 pips from the signal close, 2R target."""
    doc = {"tsf": "1.1", "meta": {"id": "bt", "version": 1},
           "market": {"symbols": ["EURUSD"], "timeframes": ["M15"]},
           "session": {"timezone": "UTC", "days": DAYS},
           "open": {"long": {"trigger": "volume == 7", "order": order},
                    "short": {"trigger": "volume == 8", "order": order}, "one_position": True},
           "close": {"stop_loss": {"pips": 10}, "take_profit": {"r": 2}}}
    if params:
        doc["params"] = params
    p = tmp_path / "bt.tsf.yaml"
    p.write_text(yaml.safe_dump(doc), encoding="utf-8")
    return p


def orders_of(order, passive_ok=True, params=None):
    doc = {"open": {"long": {"trigger": "volume == 7", "order": order}}, "params": params or {}}
    _, digits, point, pip = synthetic.units("EURUSD")
    track = Track(base_doc(), "EURUSD", "M15", point=point, pip=pip, digits=digits)
    return entry_orders(doc, track, passive_ok=passive_ok)


# ---------------- the fill rule, one bar ----------------
def test_a_touch_is_no_fill_and_a_trade_through_fills_at_the_limit():
    c = Costs("EURUSD", spread=0.0002, commission=0.0, slippage=0.0001)
    t = np.array([0.0, 60.0])
    touch = (t, np.array([1.1, 1.1]), np.array([1.1, 1.1]), np.array([1.0998, 1.0998]))   # the ask's low = 1.1000
    assert passive_fill("long", 1.1, (0.0, 1.1, 1.1, 1.0998), touch, c) is None
    through = (t, np.array([1.1, 1.1]), np.array([1.1, 1.1]), np.array([1.0998, 1.09979]))
    assert passive_fill("long", 1.1, (0.0, 1.1, 1.1, 1.09979), through, c) == (60.0, 1.1, 1)   # no slippage
    # a short's limit fills on the bid: a high at the price is a touch, above it a fill
    assert passive_fill("short", 1.1, (0.0, 1.1, 1.1, 1.1), None, c) is None
    assert passive_fill("short", 1.1, (0.0, 1.1, 1.10001, 1.1), None, c) == (0.0, 1.1, 0)


# ---------------- in the backtester ----------------
def test_a_long_limit_touched_but_not_traded_through_is_missed(tmp_path):
    p = passive(tmp_path, {"type": "limit", "offset_ticks": 0, "wait_bars": 2})
    s = run(p, [(1.1, 1.1, 7, ())] + flat(1.1, 4))
    assert s["trades"] == 0 and s["skipped_why"] == {"MISSED": 1}
    assert s["passive"] == {"filled": 0, "to_market": 0, "missed": 1}


def test_a_trade_through_fills_at_the_signal_price(tmp_path):
    # signal close 1.1000 (sl 1.0990, tp 1.1020); the next bar dips to 1.0999: filled at 1.1000, then the target: 2R
    p = passive(tmp_path, {"type": "limit", "wait_bars": 2})
    s = run(p, [(1.1, 1.1, 7, ()), (1.1, 1.1, 0, (1.0999,)), (1.1, 1.1021, 0, (1.1021,))] + flat(1.1021, 2))
    assert s["trades"] == 1 and s["exits"] == {"TP": 1} and s["passive"]["filled"] == 1
    assert s["r"] == pytest.approx(2.0, abs=1e-4)


def test_the_offset_improves_the_price_by_whole_ticks(tmp_path):
    # 10 ticks of EURUSD (0.00001) under the signal close: 1.0999; a touch of it is no fill, 1.09985 fills it there
    p = passive(tmp_path, {"type": "limit", "offset_ticks": 10, "wait_bars": 3})
    s = run(p, [(1.1, 1.1, 7, ()), (1.1, 1.1, 0, (1.0999,)), (1.1, 1.1, 0, (1.09985,)),
                (1.1, 1.1021, 0, (1.1021,))] + flat(1.1021, 2))
    assert s["trades"] == 1 and s["trade_log"][0][0].endswith("00:30:00+00:00")
    assert s["r"] == pytest.approx((1.102 - 1.0999) / (1.0999 - 1.099), abs=1e-4)


def test_a_gap_through_the_limit_fills_at_the_limit_not_better(tmp_path):
    # the next bar opens at 1.0995, below the 1.1000 limit: filled at 1.1000; the period ends at 1.0995: -0.5R
    p = passive(tmp_path, {"type": "limit", "wait_bars": 2})
    s = run(p, [(1.1, 1.1, 7, ()), (1.0995, 1.0995, 0, ())] + flat(1.0995, 2))
    assert s["trades"] == 1 and s["exits"] == {"END": 1}
    assert s["r"] == pytest.approx(-0.5, abs=1e-4)


def test_the_wait_over_then_market_buys_at_the_next_open(tmp_path):
    # two bars never trade through 1.1000; the third opens at 1.1003: a market buy there, then the target
    p = passive(tmp_path, {"type": "limit", "wait_bars": 2, "then": "market"})
    s = run(p, [(1.1, 1.1, 7, ())] + flat(1.1, 2) + [(1.1003, 1.1021, 0, (1.1021,))] + flat(1.1021, 2))
    assert s["trades"] == 1 and s["passive"] == {"filled": 0, "to_market": 1, "missed": 0}
    assert s["trade_log"][0][0].endswith("00:45:00+00:00")
    assert s["r"] == pytest.approx((1.102 - 1.1003) / (1.1003 - 1.099), abs=1e-4)


def test_the_wait_over_then_market_pays_market_slippage(tmp_path):
    c = {"EURUSD": Costs("EURUSD", spread=0.0, commission=0.0, slippage=0.0002)}
    p = passive(tmp_path, {"type": "limit", "wait_bars": 1, "then": "market"})
    s = run(p, [(1.1, 1.1, 7, ())] + flat(1.1, 1) + flat(1.1, 2), costs=c)
    # bought at 1.1000 + half the slippage, sold at the end at 1.1000 - half: -0.0002 / 0.00110
    assert s["trades"] == 1 and s["r"] == pytest.approx(-0.0002 / 0.0011, abs=1e-4)


def test_a_long_limit_starts_at_the_ask_and_fills_on_the_ask(tmp_path):
    # the signal's bid close 1.1000, spread 0.0002: the limit is the ask, 1.1002; a bid low of 1.1000 only touches
    # it (no fill), 1.09999 trades through; the bid reaches the 1.1020 target from the ask fill: (1.102 - 1.1002) / 0.0012
    p = passive(tmp_path, {"type": "limit", "wait_bars": 3})
    s = run(p, [(1.1, 1.1, 7, ()), (1.1, 1.1, 0, ()), (1.1, 1.1, 0, (1.09999,)), (1.1, 1.1021, 0, (1.1021,))]
            + flat(1.1021, 2), costs=SPREAD)
    assert s["trades"] == 1 and s["trade_log"][0][0].endswith("00:30:00+00:00")
    assert s["r"] == pytest.approx((1.102 - 1.1002) / (1.1002 - 1.099), abs=1e-4)


def test_a_short_limit_sits_above_the_bid_and_fills_on_the_bid(tmp_path):
    # short at the bid close 1.1000 + 5 ticks = 1.10005 (sl 1.1010 on the ask, tp 1.0980); a high of 1.10005 is a
    # touch, 1.1001 trades through; then the ask (bid + spread) falls to the target
    p = passive(tmp_path, {"type": "limit", "offset_ticks": 5, "wait_bars": 3})
    s = run(p, [(1.1, 1.1, 8, ()), (1.1, 1.1, 0, (1.10005,)), (1.1, 1.1, 0, (1.1001,)), (1.1, 1.0977, 0, (1.0977,))]
            + flat(1.0977, 2), costs=SPREAD)
    assert s["trades"] == 1 and s["exits"] == {"TP": 1}
    assert s["r"] == pytest.approx((1.10005 - 1.098) / (1.101 - 1.10005), abs=1e-4)


def test_a_new_signal_replaces_a_waiting_limit(tmp_path):
    # the second signal (bar 1, close 1.1005, its low only touches the first limit at 1.1000) replaces that limit:
    # bar 2 dips to 1.0999, through both prices, and fills only the new one, at 1.1005 (sl 1.0995); the end at 1.1000
    p = passive(tmp_path, {"type": "limit", "wait_bars": 5})
    s = run(p, [(1.1, 1.1, 7, ()), (1.1, 1.1005, 7, ()), (1.1005, 1.1, 0, (1.0999,))] + flat(1.1, 2))
    assert s["trades"] == 1 and s["passive"]["filled"] == 1
    assert s["r"] == pytest.approx((1.1 - 1.1005) / 0.001, abs=1e-4)


def test_a_waiting_limit_crosses_a_month_in_the_state(tmp_path):
    p = passive(tmp_path, {"type": "limit", "wait_bars": 3})
    bars = [(1.1, 1.1, 7, ()), (1.1, 1.1, 0, ()), (1.1, 1.1, 0, (1.0999,)), (1.1, 1.1021, 0, (1.1021,))] + flat(1.1021, 2)
    m1 = [b for k, (o, c, v, pth) in enumerate(bars) for b in m15(T0 + timedelta(minutes=15 * k), o, c, v, pth)]
    eng = BackfillEngine(costs=FREE)
    st = eng.start(p, "EURUSD", "M15", T0, T0 + timedelta(minutes=15 * len(bars)), {"M15": []})
    cut = 2 * 15                                                     # the state is saved after bar 1
    st = eng.run_month(yaml.safe_load(yaml.safe_dump(st)), {"M15": resample(m1[:cut], "M15"), "M1": m1[:cut]})
    st = eng.run_month(yaml.safe_load(yaml.safe_dump(st)), {"M15": resample(m1, "M15"), "M1": m1[cut:]})
    s = eng.finish(st)
    assert s["trades"] == 1 and s["r"] == pytest.approx(2.0, abs=1e-4)


# ---------------- the file's keys ----------------
def test_the_trader_refuses_a_limit_at_the_signal_price():
    with pytest.raises(SpecError) as e:
        orders_of({"type": "limit", "wait_bars": 2}, passive_ok=False)
    assert e.value.code == "E_NOT_SUPPORTED"


def test_the_keys_are_read_with_params_and_defaults():
    o = orders_of({"type": "limit", "offset_ticks": "$k", "wait_bars": "$n"}, params={"k": 3, "n": 4})["long"]
    assert o["passive"] and o["expire_bars"] == 4 and o["then"] == "skip"
    assert o["offset"] == pytest.approx(3 * 0.00001)


@pytest.mark.parametrize("order", [
    {"type": "limit", "wait_bars": 2, "expire_bars": 2},              # the wait has one name
    {"type": "limit", "wait_bars": 2, "then": "cancel"},
    {"type": "limit", "wait_bars": 0},
    {"type": "limit", "wait_bars": 2, "offset_ticks": -1},
    {"type": "limit", "wait_bars": 1.5},
    {"type": "stop", "price": "close", "wait_bars": 2},               # the keys belong to a limit at the signal price
    {"type": "limit", "price": "close - 0.001", "offset_ticks": 1},
])
def test_wrong_keys_are_refused(order):
    with pytest.raises(SpecError) as e:
        orders_of(order)
    assert e.value.code == "E_SCHEMA"


def test_validate_accepts_it_with_a_note_for_the_trader(tmp_path):
    doc = base_doc()
    doc["open"]["long"]["order"] = {"type": "limit", "offset_ticks": 1, "wait_bars": 3, "then": "market"}
    p = tmp_path / "bt.tsf.yaml"
    p.write_text(yaml.safe_dump(doc), encoding="utf-8")
    rep = validate_file(p, root=ROOT)
    assert rep.ok, [(i.code, i.message) for i in rep.errors]
    assert "N_PASSIVE_LIMIT" in {i.code for i in rep.issues}


def test_the_inverse_keeps_a_limit_at_the_signal_price():
    doc = base_doc()
    doc["open"]["long"]["order"] = {"type": "limit", "wait_bars": 3}
    out = invert(doc, "bt@v1", today="2026-10-17")
    assert out["open"]["short"]["order"] == {"type": "limit", "wait_bars": 3}
