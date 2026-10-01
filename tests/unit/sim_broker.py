"""An in-memory Broker for execution tests: deterministic bid bars for any time the test asks, quotes at the
test's clock, market orders with SL/TP, and stops the test can hit. Not a market simulator."""
from __future__ import annotations

import itertools
import math
from datetime import datetime, timedelta, timezone

from tradelab.broker.base import (TF_MINUTES, Account, Bar, Broker, Deal, OrderRequest, OrderResult, PendingOrder,
                                  Position, Quote, SymbolInfo, SymbolUnavailable)

UTC = timezone.utc
SPREAD = 0.00002


def price(t: float) -> float:
    return 1.1000 + 0.0020 * math.sin(t / 600) + 0.0005 * math.sin(t / 77)


class SimBroker(Broker):
    name = "sim"

    def __init__(self, demo: bool = True, balance: float = 1_000_000.0, stops_late: bool = False):
        self.clock = datetime.now(UTC).timestamp()
        self.demo, self.balance = demo, balance
        self.stops_late = stops_late            # like cTrader: the fill comes before the stops (and here: never)
        self.pos: dict[str, Position] = {}
        self.deal_log: list[Deal] = []
        self.placed: list[OrderRequest] = []
        self.modified: list[tuple] = []
        self.ids = itertools.count(1)
        self.fail_modify = False
        self.waiting: dict[str, PendingOrder] = {}     # stop and limit entries; the test fills them (fill_pending)

    async def connect(self): ...
    async def close(self): ...

    async def account(self):
        return Account("sim", "1", "1", self.demo, True, "USD", self.balance, 100.0, True, "Sim", self.balance)

    async def symbol(self, logical):
        if logical not in ("EURUSD", "GBPUSD"):
            raise SymbolUnavailable(f"{logical} not at the sim broker")
        return SymbolInfo(logical, logical, "1", 5, 100_000, 0.01, 0.01, 100.0)

    async def broker_symbols(self):
        return ["EURUSD", "GBPUSD"]

    async def bars(self, logical, timeframe, start, end=None):
        step = TF_MINUTES[timeframe] * 60
        a = int(start.timestamp()) // step * step
        z = int((end or datetime.fromtimestamp(self.clock, UTC)).timestamp())
        out = []
        for t in range(a, z, step):
            pts = [price(t + k * step / 6) for k in range(7)]
            out.append(Bar(datetime.fromtimestamp(t, UTC), pts[0], max(pts), min(pts), pts[-1], 100))
        return out

    async def last_bars(self, logical, timeframe, count):
        now = datetime.fromtimestamp(self.clock, UTC)
        return (await self.bars(logical, timeframe, now - timedelta(minutes=TF_MINUTES[timeframe] * count * 3), now))[-count:]

    async def quote(self, logical):
        p = price(self.clock)
        return Quote(logical, round(p, 5), round(p + SPREAD, 5), datetime.fromtimestamp(self.clock, UTC))

    async def positions(self):
        return list(self.pos.values())

    async def orders(self):
        return list(self.waiting.values())

    async def place(self, r: OrderRequest):
        self.placed.append(r)
        if r.kind != "market":
            oid = str(next(self.ids))
            self.waiting[oid] = PendingOrder(oid, r.logical, r.side, r.kind, r.lots, r.price, r.sl, r.tp, r.label,
                                             r.comment, r.expires)
            return OrderResult(True, oid, None, r.price, r.sl, r.tp)
        q = await self.quote(r.logical)
        px = q.ask if r.side == "buy" else q.bid
        pid = str(next(self.ids))
        sl, tp = (None, None) if self.stops_late else (r.sl, r.tp)
        self.pos[pid] = Position(pid, r.logical, r.side, r.lots, px, datetime.fromtimestamp(self.clock, UTC), sl, tp, r.label)
        self.deal_log.append(Deal(str(next(self.ids)), "o", pid, r.logical, r.side, r.lots, px,
                                  datetime.fromtimestamp(self.clock, UTC), False, 0.0, -3.5 * r.lots))
        return OrderResult(True, "o", pid, px, sl, tp, "STOPS_MISSING" if self.stops_late else None)

    async def modify_position(self, position_id, sl=None, tp=None):
        self.modified.append((position_id, sl, tp))
        p = self.pos.get(position_id)
        if p is None or self.fail_modify:
            return OrderResult(False, code="POSITION_NOT_FOUND" if p is None else "TRADING_BAD_STOPS")
        self.pos[position_id] = Position(p.position_id, p.logical, p.side, p.lots, p.open_price, p.open_time,
                                         sl if sl is not None else p.sl, tp if tp is not None else p.tp, p.label)
        return OrderResult(True, position_id=position_id, sl=self.pos[position_id].sl, tp=self.pos[position_id].tp)

    async def close_position(self, position_id, lots=None):
        q = await self.quote("EURUSD")
        p = self.pos.get(position_id)
        if p is None:
            return OrderResult(False, code="POSITION_NOT_FOUND")
        return self.fill_close(position_id, q.bid if p.side == "buy" else q.ask)

    def fill_close(self, position_id, px):
        """Close at `px` (a stop or target hit, or our close)."""
        p = self.pos.pop(position_id)
        units = p.lots * 100_000
        profit = (px - p.open_price) * units * (1 if p.side == "buy" else -1)
        self.balance += profit
        self.deal_log.append(Deal(str(next(self.ids)), "c", position_id, p.logical, "sell" if p.side == "buy" else "buy",
                                  p.lots, px, datetime.fromtimestamp(self.clock, UTC), True, profit, -3.5 * p.lots))
        return OrderResult(True, position_id=position_id, price=px)

    async def cancel_order(self, order_id):
        if self.waiting.pop(order_id, None) is None:
            return OrderResult(False, code="ORDER_NOT_FOUND")
        return OrderResult(True, order_id=order_id)

    def fill_pending(self, order_id, px=None):
        """The broker fills a waiting stop or limit entry (at its price unless `px`): a position with its stops."""
        o = self.waiting.pop(order_id)
        px = o.price if px is None else px
        pid = str(next(self.ids))
        at = datetime.fromtimestamp(self.clock, UTC)
        self.pos[pid] = Position(pid, o.logical, o.side, o.lots, px, at, o.sl, o.tp, o.label)
        self.deal_log.append(Deal(str(next(self.ids)), order_id, pid, o.logical, o.side, o.lots, px, at, False, 0.0,
                                  -3.5 * o.lots))
        return pid

    async def deals(self, start, end=None):
        return [d for d in self.deal_log if d.time >= start]

    async def deals_for_position(self, position_id):
        return [d for d in self.deal_log if d.position_id == position_id]
