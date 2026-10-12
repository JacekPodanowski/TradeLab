"""A fake cTrader Open API server (JSON over WebSocket) for tests and for running TradeLab without keys.

It speaks the same messages as demo.ctraderapi.com for what TradeLab uses: app/account auth, token
refresh (the refresh token rotates and the old one dies), account list, trader, assets, symbols,
trendbars, spots, reconcile, market/limit/stop orders with execution events, amend, close, cancel,
deals and unrealised P/L. Prices follow a smooth deterministic curve, so tests are repeatable.

    tradelab broker fake-server --port 5036        # then CTRADER_URL=ws://localhost:5036
Keys it accepts: CTRADER_CLIENT_ID=fake-id, CTRADER_CLIENT_SECRET=fake-secret,
CTRADER_ACCESS_TOKEN=fake-access, CTRADER_REFRESH_TOKEN=fake-refresh, accounts 1001 (IC Markets) and 2002 (Pepperstone).
"""
from __future__ import annotations

import asyncio
import itertools
import json
import math
import time
from dataclasses import dataclass, field

import websockets

from . import messages as M

CLIENT_ID, CLIENT_SECRET = "fake-id", "fake-secret"
ACCESS, REFRESH = "fake-access", "fake-refresh"
MINUTES = {1: 1, 5: 5, 7: 15, 8: 30, 9: 60, 10: 240, 12: 1440}          # trendbar period -> minutes
WEEK_MS = 7 * 86_400_000                                               # the longest deal-list window
MAX_BARS = 5000                                                         # per response; more -> hasMore

# name: (id, digits, base price, lotSize in cents, spread in points)
SYMBOLS = {
    "EURUSD": (1, 5, 1.0850, 10_000_000, 2), "GBPUSD": (2, 5, 1.2650, 10_000_000, 3), "USDJPY": (4, 3, 148.20, 10_000_000, 3),
    "AUDUSD": (5, 5, 0.6550, 10_000_000, 3), "USDCHF": (6, 5, 0.8850, 10_000_000, 4), "USDCAD": (8, 5, 1.3550, 10_000_000, 4),
    "NZDUSD": (12, 5, 0.6050, 10_000_000, 4), "EURGBP": (9, 5, 0.8570, 10_000_000, 4), "EURJPY": (3, 3, 160.80, 10_000_000, 5),
    "GBPJPY": (7, 3, 187.40, 10_000_000, 8), "XAUUSD": (41, 2, 2350.00, 10_000, 20), "XAGUSD": (42, 3, 28.500, 500_000, 25),
    "US30": (101, 2, 39000.0, 100, 200), "USTEC": (102, 2, 18200.0, 100, 150), "NAS100": (202, 2, 18200.0, 100, 150),
    "US500": (103, 2, 5200.0, 100, 50), "DE40": (104, 2, 18300.0, 100, 150), "GER40": (204, 2, 18300.0, 100, 150),
    "UK100": (105, 2, 8200.0, 100, 150), "STOXX50": (106, 2, 4950.0, 100, 200), "EUSTX50": (206, 2, 4950.0, 100, 200),
    "BTCUSD": (301, 2, 65000.0, 100, 2500), "ETHUSD": (302, 2, 3300.0, 100, 150),
}


@dataclass
class FakeAccount:
    ctid: int
    login: int
    broker: str
    live: bool = False
    balance: int = 100_000_000                  # cents (moneyDigits 2) = 1,000,000.00
    positions: dict = field(default_factory=dict)
    orders: dict = field(default_factory=dict)
    deals: list = field(default_factory=list)


def mid_price(name: str, t: float) -> float:
    sid, digits, base, _, _ = SYMBOLS[name]
    x = base * (1 + 0.004 * math.sin(t / 7200 + sid) + 0.001 * math.sin(t / 600 + 2 * sid))
    return round(x, digits)


def quote(name: str, t: float) -> tuple[float, float]:
    _, digits, _, _, spread = SYMBOLS[name]
    mid, half = mid_price(name, t), spread * 10 ** -digits / 2
    return round(mid - half, digits), round(mid + half, digits)


def is_weekend(t: float) -> bool:
    return time.gmtime(t).tm_wday >= 5


class FakeCTraderServer:
    def __init__(self):
        self.accounts = {1001: FakeAccount(1001, 5100100, "IC Markets"), 2002: FakeAccount(2002, 6200200, "Pepperstone")}
        self.access, self.refresh = ACCESS, REFRESH
        self.expires_in = 2_628_000
        self.expire_access_next = False             # the next account auth answers "token expired"
        self.market_open = True
        self.requests: list[int] = []               # every payloadType received (tests check rate/usage)
        self.deal_page = 1000                       # deals per page before hasMore (tests lower it)
        self.clock_lag_ms = -60_000                 # the server's clock behind ours (the real demo: ~1 s; tests set it)
        self.stops_delay = 0.05                     # relative SL/TP attach this long after the fill (real demo: ~0.3 s)
        self.ids = itertools.count(10_000)
        self.server = None
        self.url = ""

    # ---------------- lifecycle ----------------
    async def start(self, host: str = "127.0.0.1", port: int = 0) -> str:
        self.server = await websockets.serve(self._handle, host, port)
        port = self.server.sockets[0].getsockname()[1]
        self.url = f"ws://{host}:{port}"
        return self.url

    async def stop(self) -> None:
        if self.server:
            self.server.close()
            await self.server.wait_closed()

    # ---------------- connection ----------------
    async def _handle(self, ws):
        session = {"app": False, "accounts": set(), "spots": set()}
        try:
            async for raw in ws:
                msg = json.loads(raw)
                pt, cid, p = msg.get("payloadType"), msg.get("clientMsgId"), msg.get("payload", {})
                if pt == M.HEARTBEAT_EVENT:
                    continue
                self.requests.append(pt)
                try:
                    await self._route(ws, session, pt, cid, p)
                except _Err as e:
                    await self._send(ws, M.OA_ERROR_RES, {"ctidTraderAccountId": p.get("ctidTraderAccountId"),
                                                         "errorCode": e.code, "description": e.text}, cid)
        except websockets.ConnectionClosed:
            pass

    @staticmethod
    async def _send(ws, pt: int, payload: dict, cid: str | None = None):
        msg = {"payloadType": pt, "payload": {k: v for k, v in payload.items() if v is not None}}
        if cid:
            msg["clientMsgId"] = cid
        await ws.send(json.dumps(msg))

    def _acc(self, session, p) -> FakeAccount:
        ctid = int(p.get("ctidTraderAccountId", 0))
        if ctid not in session["accounts"]:
            raise _Err("ACCOUNT_NOT_AUTHORIZED", "account not authorised on this connection")
        return self.accounts[ctid]

    # ---------------- requests ----------------
    async def _route(self, ws, session, pt, cid, p):
        send = lambda rpt, payload, c=cid: self._send(ws, rpt, payload, c)   # noqa: E731
        if pt == M.APPLICATION_AUTH_REQ:
            if (p.get("clientId"), p.get("clientSecret")) != (CLIENT_ID, CLIENT_SECRET):
                raise _Err("CH_CLIENT_AUTH_FAILURE", "wrong client id or secret")
            session["app"] = True
            return await send(M.APPLICATION_AUTH_RES, {})
        if not session["app"]:
            raise _Err("CH_CLIENT_NOT_AUTHENTICATED", "application not authorised")
        if pt == M.REFRESH_TOKEN_REQ:
            if p.get("refreshToken") != self.refresh:
                raise _Err("CH_ACCESS_TOKEN_INVALID", "refresh token invalid")
            n = next(self.ids)
            self.access, self.refresh = f"fake-access-{n}", f"fake-refresh-{n}"
            return await send(M.REFRESH_TOKEN_RES, {"accessToken": self.access, "tokenType": "bearer",
                                                    "expiresIn": self.expires_in, "refreshToken": self.refresh})
        if pt == M.GET_ACCOUNTS_BY_ACCESS_TOKEN_REQ:
            if p.get("accessToken") != self.access:
                raise _Err("CH_ACCESS_TOKEN_INVALID", "access token invalid")
            return await send(M.GET_ACCOUNTS_BY_ACCESS_TOKEN_RES, {"accessToken": self.access, "permissionScope": 1, "ctidTraderAccount": [
                {"ctidTraderAccountId": a.ctid, "isLive": a.live, "traderLogin": a.login, "brokerTitleShort": a.broker}
                for a in self.accounts.values()]})
        if pt == M.ACCOUNT_AUTH_REQ:
            if self.expire_access_next:
                self.expire_access_next = False
                raise _Err("OA_AUTH_TOKEN_EXPIRED", "access token expired")
            if p.get("accessToken") != self.access:
                raise _Err("CH_ACCESS_TOKEN_INVALID", "access token invalid")
            if int(p["ctidTraderAccountId"]) not in self.accounts:
                raise _Err("CH_CTID_TRADER_ACCOUNT_NOT_FOUND", "no such account")
            session["accounts"].add(int(p["ctidTraderAccountId"]))
            return await send(M.ACCOUNT_AUTH_RES, {"ctidTraderAccountId": p["ctidTraderAccountId"]})
        acc = self._acc(session, p)
        base = {"ctidTraderAccountId": acc.ctid}
        now = time.time()
        if pt == M.TRADER_REQ:
            return await send(M.TRADER_RES, {**base, "trader": {
                "ctidTraderAccountId": acc.ctid, "balance": acc.balance, "depositAssetId": 15, "leverageInCents": 10000,
                "accountType": M.HEDGED, "traderLogin": acc.login, "brokerName": acc.broker, "moneyDigits": 2, "accessRights": 0}})
        if pt == M.ASSET_LIST_REQ:
            return await send(M.ASSET_LIST_RES, {**base, "asset": [{"assetId": 15, "name": "USD", "displayName": "USD", "digits": 2}]})
        if pt == M.SYMBOLS_LIST_REQ:
            return await send(M.SYMBOLS_LIST_RES, {**base, "symbol": [
                {"symbolId": s[0], "symbolName": n, "enabled": True} for n, s in SYMBOLS.items()]})
        if pt == M.SYMBOL_BY_ID_REQ:
            out = []
            for sid in p.get("symbolId", []):
                name = self._name(sid)
                _, digits, _, lot, _ = SYMBOLS[name]
                out.append({"symbolId": sid, "digits": digits, "pipPosition": digits - 1, "lotSize": lot,
                            "minVolume": lot // 100, "stepVolume": lot // 100, "maxVolume": lot * 100,
                            "slDistance": 10, "distanceSetIn": 1, "tradingMode": 0,
                            "swapLong": -0.5 * sid, "swapShort": 0.1 * sid, "swapCalculationType": 0, "swapRollover3Days": 3})
            return await send(M.SYMBOL_BY_ID_RES, {**base, "symbol": out})
        if pt == M.GET_TRENDBARS_REQ:
            return await send(M.GET_TRENDBARS_RES, {**base, **self._trendbars(p)})
        if pt == M.SUBSCRIBE_SPOTS_REQ:
            for sid in p.get("symbolId", []):
                if sid in session["spots"]:
                    raise _Err("ALREADY_SUBSCRIBED", "already subscribed")
                session["spots"].add(sid)
            await send(M.SUBSCRIBE_SPOTS_RES, base)
            for sid in p.get("symbolId", []):
                bid, ask = quote(self._name(sid), now)
                await self._send(ws, M.SPOT_EVENT, {**base, "symbolId": sid, "bid": round(bid * M.PRICE_SCALE),
                                                    "ask": round(ask * M.PRICE_SCALE), "timestamp": int(now * 1000)})
            return
        if pt == M.UNSUBSCRIBE_SPOTS_REQ:
            session["spots"] -= set(p.get("symbolId", []))
            return await send(M.UNSUBSCRIBE_SPOTS_RES, base)
        if pt == M.RECONCILE_REQ:
            return await send(M.RECONCILE_RES, {**base, "position": list(acc.positions.values()),
                                                "order": list(acc.orders.values())})
        if pt == M.GET_POSITION_UNREALIZED_PNL_REQ:
            return await send(M.GET_POSITION_UNREALIZED_PNL_RES, {**base, "moneyDigits": 2, "positionUnrealizedPnL": [
                {"positionId": pid, "grossUnrealizedPnL": self._pnl(x, now), "netUnrealizedPnL": self._pnl(x, now)}
                for pid, x in acc.positions.items()]})
        span = p.get("toTimestamp", 2**62) - p.get("fromTimestamp", 0)
        if pt in (M.DEAL_LIST_REQ, M.DEAL_LIST_BY_POSITION_ID_REQ) and span > WEEK_MS:        # like the real server
            raise _Err("INCORRECT_BOUNDARIES", "Incorrect period boundaries")
        if pt == M.DEAL_LIST_BY_POSITION_ID_REQ and p.get("toTimestamp", 0) >= now * 1000 - self.clock_lag_ms:
            raise _Err("INCORRECT_BOUNDARIES", "Incorrect period boundaries")             # a window ending in its future
        if pt == M.DEAL_LIST_REQ:
            frm, to, cap = p.get("fromTimestamp", 0), p.get("toTimestamp", 2**62), p.get("maxRows", 1000)
            got = [d for d in acc.deals if frm <= d["executionTimestamp"] <= to]
            return await send(M.DEAL_LIST_RES, {**base, "deal": got[:cap], "hasMore": len(got) > cap})
        if pt == M.DEAL_LIST_BY_POSITION_ID_REQ:
            frm, to = p.get("fromTimestamp", 0), p.get("toTimestamp", 2**62)
            got = [d for d in acc.deals if d["positionId"] == int(p["positionId"]) and frm <= d["executionTimestamp"] <= to]
            return await send(M.DEAL_LIST_BY_POSITION_ID_RES, {**base, "deal": got[:self.deal_page], "hasMore": len(got) > self.deal_page})
        if pt == M.NEW_ORDER_REQ:
            return await self._new_order(ws, acc, base, cid, p, now)
        if pt == M.AMEND_POSITION_SLTP_REQ:
            pos = acc.positions.get(int(p["positionId"]))
            if pos is None:
                raise _Err("POSITION_NOT_FOUND", "position not found")
            for k in ("stopLoss", "takeProfit"):
                if k in p:
                    pos[k] = p[k]
                else:
                    pos.pop(k, None)
            return await send(M.EXECUTION_EVENT, {**base, "executionType": M.ORDER_REPLACED, "position": pos})
        if pt == M.CLOSE_POSITION_REQ:
            return await self._close(ws, acc, base, cid, p, now)
        if pt == M.CANCEL_ORDER_REQ:
            order = acc.orders.pop(int(p["orderId"]), None)
            if order is None:
                raise _Err("ORDER_NOT_FOUND", "order not found")
            order["orderStatus"] = 5
            return await send(M.EXECUTION_EVENT, {**base, "executionType": M.ORDER_CANCELLED, "order": order})
        raise _Err("UNSUPPORTED_MESSAGE", f"fake server does not handle payloadType {pt}")

    @staticmethod
    def _name(sid) -> str:
        return next(n for n, s in SYMBOLS.items() if s[0] == int(sid))

    def _trendbars(self, p) -> dict:
        name, minutes = self._name(p["symbolId"]), MINUTES[p["period"]]
        step = minutes * 60
        frm = int(p.get("fromTimestamp", 0) / 1000) // step * step
        to = min(int(p.get("toTimestamp", time.time() * 1000) / 1000), int(time.time()))
        times = [t for t in range(frm, to, step) if not is_weekend(t)]
        has_more = len(times) > MAX_BARS
        times = times[-MAX_BARS:]
        bars = []
        for t in times:
            pts = [mid_price(name, t + i * step / 4) for i in range(5)]
            o, c, hi, lo = pts[0], pts[-1], max(pts), min(pts)
            low = round(lo * M.PRICE_SCALE)
            bars.append({"volume": 100, "period": p["period"], "low": low, "deltaOpen": round(o * M.PRICE_SCALE) - low,
                         "deltaClose": round(c * M.PRICE_SCALE) - low, "deltaHigh": round(hi * M.PRICE_SCALE) - low,
                         "utcTimestampInMinutes": t // 60})
        return {"period": p["period"], "symbolId": p["symbolId"], "trendbar": bars, "hasMore": has_more}

    @staticmethod
    def _pnl(pos, now) -> int:
        name = FakeCTraderServer._name(pos["tradeData"]["symbolId"])
        bid, ask = quote(name, now)
        units = pos["tradeData"]["volume"] / 100
        diff = (bid - pos["price"]) if pos["tradeData"]["tradeSide"] == M.BUY else (pos["price"] - ask)
        return round(diff * units * 100)

    async def _new_order(self, ws, acc, base, cid, p, now):
        name = self._name(p["symbolId"])
        _, digits, _, lot, _ = SYMBOLS[name]
        if p["volume"] % (lot // 100) or p["volume"] <= 0:
            return await self._send(ws, M.ORDER_ERROR_EVENT, {**base, "errorCode": "TRADING_BAD_VOLUME",
                                                              "description": "volume is not a multiple of the step"}, cid)
        if not self.market_open:
            return await self._send(ws, M.ORDER_ERROR_EVENT, {**base, "errorCode": "MARKET_CLOSED", "description": "market closed"}, cid)
        bid, ask = quote(name, now)
        buy = p["tradeSide"] == M.BUY
        oid = next(self.ids)
        trade = {"symbolId": p["symbolId"], "volume": p["volume"], "tradeSide": p["tradeSide"], "openTimestamp": int(now * 1000),
                 "label": p.get("label", ""), "comment": p.get("comment", "")}
        order = {"orderId": oid, "tradeData": trade, "orderType": p["orderType"], "orderStatus": M.ORDER_STATUS_ACCEPTED,
                 "clientOrderId": p.get("clientOrderId"), "timeInForce": p.get("timeInForce"),
                 "expirationTimestamp": p.get("expirationTimestamp"), "utcLastUpdateTimestamp": int(now * 1000)}
        if p["orderType"] in (M.LIMIT, M.STOP):
            price = p.get("limitPrice") or p.get("stopPrice")
            sl, tp = p.get("stopLoss"), p.get("takeProfit")
            if (sl is not None and ((buy and sl >= price) or (not buy and sl <= price))) or \
               (tp is not None and ((buy and tp <= price) or (not buy and tp >= price))):
                return await self._send(ws, M.ORDER_ERROR_EVENT, {**base, "errorCode": "TRADING_BAD_STOPS",
                                                                  "description": "SL/TP on the wrong side"}, cid)
            order.update({"limitPrice": p.get("limitPrice"), "stopPrice": p.get("stopPrice"), "stopLoss": sl, "takeProfit": tp})
            order = {k: v for k, v in order.items() if v is not None}
            acc.orders[oid] = order
            return await self._send(ws, M.EXECUTION_EVENT, {**base, "executionType": M.ORDER_ACCEPTED, "order": order}, cid)
        # market: ACCEPTED answers the request, FILLED follows as a separate event (like the real server)
        min_rel = 10 * 10 ** -digits * M.PRICE_SCALE                   # slDistance = 10 points
        if any(0 < p.get(k, 0) < min_rel for k in ("relativeStopLoss", "relativeTakeProfit")):
            return await self._send(ws, M.ORDER_ERROR_EVENT, {**base, "errorCode": "TRADING_BAD_STOPS",
                                                              "description": "stop too close to the market"}, cid)
        order = {k: v for k, v in order.items() if v is not None}
        await self._send(ws, M.EXECUTION_EVENT, {**base, "executionType": M.ORDER_ACCEPTED, "order": order}, cid)
        price = ask if buy else bid
        pid = next(self.ids)
        pos = {"positionId": pid, "tradeData": trade, "positionStatus": M.POSITION_OPEN, "swap": 0, "price": price,
               "commission": -round(p["volume"] / lot * 350), "moneyDigits": 2, "utcLastUpdateTimestamp": int(now * 1000)}
        sign = 1 if buy else -1
        stops = {key: round(price + sign * direction * p[rel] / M.PRICE_SCALE, digits)
                 for rel, key, direction in (("relativeStopLoss", "stopLoss", -1), ("relativeTakeProfit", "takeProfit", 1))
                 if p.get(rel)}
        acc.positions[pid] = pos
        if stops:                                  # like the real server: the fill event comes first, the stops a moment later
            async def attach():
                await asyncio.sleep(self.stops_delay)
                if pid in acc.positions:
                    acc.positions[pid].update(stops)
            asyncio.ensure_future(attach()) if self.stops_delay else pos.update(stops)
        order.update({"orderStatus": 2, "executionPrice": price, "executedVolume": p["volume"], "positionId": pid})
        deal = {"dealId": next(self.ids), "orderId": oid, "positionId": pid, "volume": p["volume"], "filledVolume": p["volume"],
                "symbolId": p["symbolId"], "createTimestamp": int(now * 1000), "executionTimestamp": int(now * 1000),
                "executionPrice": price, "tradeSide": p["tradeSide"], "dealStatus": 2, "commission": pos["commission"],
                "moneyDigits": 2}
        acc.deals.append(deal)
        await asyncio.sleep(0.01)
        await self._send(ws, M.EXECUTION_EVENT, {**base, "executionType": M.ORDER_FILLED, "order": order, "position": pos, "deal": deal})

    async def _close(self, ws, acc, base, cid, p, now):
        pos = acc.positions.get(int(p["positionId"]))
        if pos is None:
            raise _Err("POSITION_NOT_FOUND", "position not found")
        td = pos["tradeData"]
        name = self._name(td["symbolId"])
        bid, ask = quote(name, now)
        buy = td["tradeSide"] == M.BUY
        price = bid if buy else ask
        vol = min(int(p["volume"]), td["volume"])
        oid = next(self.ids)
        order = {"orderId": oid, "tradeData": {**td, "volume": vol, "tradeSide": M.SELL if buy else M.BUY},
                 "orderType": M.MARKET, "orderStatus": 2, "closingOrder": True, "positionId": pos["positionId"],
                 "executionPrice": price, "executedVolume": vol}
        await self._send(ws, M.EXECUTION_EVENT, {**base, "executionType": M.ORDER_ACCEPTED, "order": order,
                                                 "position": pos}, cid)
        units = vol / 100
        gross = round(((price - pos["price"]) if buy else (pos["price"] - price)) * units * 100)
        acc.balance += gross
        deal = {"dealId": next(self.ids), "orderId": oid, "positionId": pos["positionId"], "volume": vol, "filledVolume": vol,
                "symbolId": td["symbolId"], "createTimestamp": int(now * 1000), "executionTimestamp": int(now * 1000),
                "executionPrice": price, "tradeSide": order["tradeData"]["tradeSide"], "dealStatus": 2, "commission": 0,
                "moneyDigits": 2, "closePositionDetail": {"entryPrice": pos["price"], "grossProfit": gross, "swap": 0,
                                                          "commission": 0, "balance": acc.balance, "closedVolume": vol,
                                                          "moneyDigits": 2}}
        acc.deals.append(deal)
        if vol >= td["volume"]:
            acc.positions.pop(pos["positionId"])
        else:
            td["volume"] -= vol
        await asyncio.sleep(0.01)
        await self._send(ws, M.EXECUTION_EVENT, {**base, "executionType": M.ORDER_FILLED, "order": order,
                                                 "position": pos, "deal": deal})


class _Err(Exception):
    def __init__(self, code: str, text: str):
        super().__init__(text)
        self.code, self.text = code, text


async def serve(host: str = "0.0.0.0", port: int = M.JSON_PORT) -> None:
    server = FakeCTraderServer()
    url = await server.start(host, port)
    print(f"fake cTrader server on {url}  (CTRADER_URL=ws://localhost:{port}; keys: see tradelab/broker/ctrader/fake_server.py)",
          flush=True)
    await asyncio.Future()
