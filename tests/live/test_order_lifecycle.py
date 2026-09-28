"""Order and position lifecycle on the real DEMO account.

Places MINIMUM-size orders with magic 990001 and closes them immediately. Teardown closes leftovers.
Run with:  pytest tests/live -m live_trading
"""
import time

import pytest

from . import mt5const as K
from .conftest import (TEST_MAGIC, close_position, filling_mode, market_request, open_test_positions, same_price,
                       send_order, stop_distance, wait_for)

pytestmark = pytest.mark.live_trading


def open_buy(mt5, sym, sl_dist, tp_mult=2.0):
    info, tick = mt5.symbol_info(sym), mt5.symbol_info_tick(sym)
    fill = filling_mode(mt5, sym, tick.ask)
    sl, tp = round(tick.ask - sl_dist, info.digits), round(tick.ask + tp_mult * sl_dist, info.digits)
    t0 = time.perf_counter()
    res = send_order(mt5, market_request(sym, K.ORDER_TYPE_BUY, info.volume_min, tick.ask, sl, tp, fill))
    latency = (time.perf_counter() - t0) * 1000
    assert res is not None and res.retcode == K.RETCODE_DONE, f"open failed: {res} {mt5.last_error()}"
    pos = wait_for(lambda: [p for p in open_test_positions(mt5, sym) if p.identifier == res.order or p.ticket == res.order])
    assert pos, "position did not appear after a DONE fill"
    slip_points = abs(res.price - tick.ask) / info.point
    print(f"{sym}: opened #{pos[0].ticket} in {latency:.0f} ms, slippage {slip_points:.0f} points")
    return pos[0], sl, tp


def test_open_modify_close_and_read_result(mt5, tradable, cleanup):
    sym, info = tradable, mt5.symbol_info(tradable)
    dist = stop_distance(mt5, sym)

    # 1. open with server-side SL/TP
    pos, sl, tp = open_buy(mt5, sym, dist)
    assert pos.magic == TEST_MAGIC and pos.volume == info.volume_min and pos.type == K.POSITION_TYPE_BUY
    assert same_price(pos.sl, sl, info.digits) and same_price(pos.tp, tp, info.digits), "SL/TP not stored on the server"

    # 2. modify SL (what break-even / trailing do)
    new_sl = round(pos.price_open - dist / 2, info.digits)
    res = send_order(mt5, {"action": K.TRADE_ACTION_SLTP, "position": int(pos.ticket), "symbol": sym,
                          "sl": float(new_sl), "tp": float(pos.tp)})
    assert res.retcode == K.RETCODE_DONE, f"SL modify failed: {res}"
    moved = wait_for(lambda: [p for p in open_test_positions(mt5, sym)
                              if p.ticket == pos.ticket and same_price(p.sl, new_sl, info.digits)])
    assert moved, "modified SL not visible on the position"

    # 3. close
    res = close_position(mt5, pos)
    assert res.retcode == K.RETCODE_DONE, f"close failed: {res}"
    assert wait_for(lambda: not [p for p in open_test_positions(mt5, sym) if p.ticket == pos.ticket]), "position still open"

    # 4. read the result from deal history (what the journal records)
    deals = wait_for(lambda: list(mt5.history_deals_get(position=int(pos.ticket)) or []))
    entries = {d.entry for d in deals}
    assert K.DEAL_ENTRY_IN in entries and K.DEAL_ENTRY_OUT in entries, f"missing in/out deals: {deals}"
    assert all(d.magic == TEST_MAGIC for d in deals)
    net = sum(d.profit + d.commission + d.swap + getattr(d, "fee", 0.0) for d in deals)
    print(f"{sym}: round trip net result {net:+.2f} {mt5.account_info().currency}")


def test_hedging_two_positions_same_symbol(mt5, tradable, cleanup):
    """Two strategy tracks on one symbol must get two independent positions."""
    dist = stop_distance(mt5, tradable)
    a, _, _ = open_buy(mt5, tradable, dist)
    b, _, _ = open_buy(mt5, tradable, dist * 1.2)
    tickets = {p.ticket for p in open_test_positions(mt5, tradable)}
    assert {a.ticket, b.ticket} <= tickets and a.ticket != b.ticket, "positions were merged (netting account?)"
    for p in (a, b):
        assert close_position(mt5, p).retcode == K.RETCODE_DONE


def test_pending_order_place_and_cancel(mt5, tradable, cleanup):
    info, tick = mt5.symbol_info(tradable), mt5.symbol_info_tick(tradable)
    price = round(tick.bid - 5 * stop_distance(mt5, tradable), info.digits)
    res = send_order(mt5, {"action": K.TRADE_ACTION_PENDING, "symbol": tradable, "volume": float(info.volume_min),
                          "type": K.ORDER_TYPE_BUY_LIMIT, "price": float(price), "magic": TEST_MAGIC,
                          "comment": "tl:test pending", "type_time": K.ORDER_TIME_GTC,
                          "type_filling": K.ORDER_FILLING_RETURN})
    assert res.retcode in (K.RETCODE_DONE, K.RETCODE_PLACED), f"pending order failed: {res}"
    assert wait_for(lambda: [o for o in mt5.orders_get(symbol=tradable) or [] if o.ticket == res.order])
    rm = send_order(mt5, {"action": K.TRADE_ACTION_REMOVE, "order": int(res.order)})
    assert rm.retcode == K.RETCODE_DONE, f"cancel failed: {rm}"
    assert wait_for(lambda: not [o for o in mt5.orders_get(symbol=tradable) or [] if o.ticket == res.order])


def test_invalid_stops_are_rejected(mt5, tradable, cleanup):
    """A BUY with its SL above the price must be rejected (10016), and nothing may open."""
    info, tick = mt5.symbol_info(tradable), mt5.symbol_info_tick(tradable)
    bad_sl = round(tick.ask + stop_distance(mt5, tradable), info.digits)
    res = send_order(mt5, market_request(tradable, K.ORDER_TYPE_BUY, info.volume_min, tick.ask, sl=bad_sl,
                                        fill=filling_mode(mt5, tradable, tick.ask)))
    assert res.retcode == K.RETCODE_INVALID_STOPS, f"expected 10016 INVALID_STOPS, got {res.retcode}"
    assert not open_test_positions(mt5, tradable), "a position opened despite invalid stops"
