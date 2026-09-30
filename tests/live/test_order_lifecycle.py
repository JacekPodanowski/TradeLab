"""Places real (minimum-size) orders on the DEMO account, each marked as a test (TEST_LABEL, TEST_COMMENT)."""
import asyncio
from datetime import datetime, timedelta, timezone

import pytest

from tradelab.broker.base import OrderRequest

from .conftest import TEST_COMMENT, TEST_LABEL, open_market

pytestmark = pytest.mark.live_trading
UTC = timezone.utc


def test_open_modify_close_and_read_the_deal(live):
    async def s(b):
        info, q = await open_market(b)
        dist = max(q.spread * 20, info.point * max(info.min_stop_points, 1) * 5, q.ask * 0.003)
        res = await b.place(OrderRequest(info.logical, "buy", info.min_lots, sl=q.ask - dist, tp=q.ask + 2 * dist, label=TEST_LABEL, comment=TEST_COMMENT))
        assert res.ok, res
        assert res.sl is not None and res.sl < res.price < res.tp
        mod = await b.modify_position(res.position_id, sl=res.price - dist / 2)
        assert mod.ok and abs(mod.sl - info.round_price(res.price - dist / 2)) <= info.point * 2
        closed = await b.close_position(res.position_id)
        assert closed.ok, closed
        deals = await b.deals(datetime.now(UTC) - timedelta(minutes=10))
        assert any(d.position_id == res.position_id and d.closing for d in deals)
        await asyncio.sleep(2)                     # the server's clock runs ~1 s behind: a window can't end in its future
        mine = await b.deals_for_position(res.position_id)
        assert [d.closing for d in mine] == [False, True] and {d.position_id for d in mine} == {res.position_id}
    live(s)


def test_hedging_two_positions_on_one_symbol(live):
    async def s(b):
        info, q = await open_market(b)
        dist = max(q.spread * 20, q.ask * 0.003)
        a = await b.place(OrderRequest(info.logical, "buy", info.min_lots, sl=q.ask - dist, label=TEST_LABEL, comment=TEST_COMMENT))
        c = await b.place(OrderRequest(info.logical, "sell", info.min_lots, sl=q.bid + dist, label=TEST_LABEL, comment=TEST_COMMENT))
        assert a.ok and c.ok
        mine = [p for p in await b.positions() if p.label == TEST_LABEL]
        assert len(mine) == 2
    live(s)


def test_pending_order_place_and_cancel(live):
    async def s(b):
        info, q = await open_market(b)
        price = info.round_price(q.bid * 0.97)
        res = await b.place(OrderRequest(info.logical, "buy", info.min_lots, kind="limit", price=price,
                                         sl=info.round_price(price * 0.99), label=TEST_LABEL, comment=TEST_COMMENT))
        assert res.ok, res
        assert any(o.order_id == res.order_id for o in await b.orders())
        assert (await b.cancel_order(res.order_id)).ok
    live(s)


def test_invalid_stops_are_rejected_and_nothing_opens(live):
    async def s(b):
        info, q = await open_market(b)
        res = await b.place(OrderRequest(info.logical, "buy", info.min_lots, sl=q.ask * 1.01, label=TEST_LABEL, comment=TEST_COMMENT))
        assert not res.ok and res.code == "TRADING_BAD_STOPS"
        assert not [p for p in await b.positions() if p.label == TEST_LABEL]
    live(s)
