"""The Broker interface on top of the cTrader Open API. Shared by every cTrader broker (IC Markets,
Pepperstone ...); the per-broker files in broker/adapters/ only pick defaults.

Unit rules (cTrader facts, TODO.md Task 1):
- volume is in cents of units: lots x lotSize (lotSize is also in cents; 1 lot EURUSD = 10,000,000)
- spot and trendbar prices, and relative SL/TP, are in 1/100000; position/order prices are plain doubles
- trendbars come as low + deltas, stamped with the bar's open minute (utcTimestampInMinutes)
- market orders only take a RELATIVE SL/TP (distance from the fill), rounded to the symbol's digits
- money fields are integers with moneyDigits decimals
"""
from __future__ import annotations

import asyncio
from dataclasses import replace
import time
import uuid
from datetime import datetime, timedelta, timezone
from pathlib import Path

from ..base import (TF_MINUTES, Account, Bar, Broker, BrokerError, Deal, NotConfigured, OrderRequest, OrderResult,
                    PendingOrder, Position, Quote, SymbolInfo, SymbolUnavailable)
from ..profiles import BrokerProfile
from . import messages as M
from .auth import Tokens, TokenStore
from .client import CTraderClient, endpoint

UTC = timezone.utc
# how much history one trendbar request asks for (well inside cTrader's per-period limits)
CHUNK = {"M1": timedelta(days=5), "M5": timedelta(days=20), "M15": timedelta(days=60), "M30": timedelta(days=90),
         "H1": timedelta(days=180), "H4": timedelta(days=360), "D1": timedelta(days=360)}
DEAL_CHUNK = timedelta(days=7)
CLOCK_MARGIN_MS = 3000                          # the server's clock runs this much behind ours, at most
POSITION_WEEKS = 26                             # how far back deals_for_position looks for the opening deal
STOPS_WAIT_S = 2.0                                # how long place() waits for stops attached after a fill
ACCESS_OK = 0                                  # ProtoOAAccessRights.FULL_ACCESS


def ms(t: datetime) -> int:
    return int(t.timestamp() * 1000)


def from_ms(v) -> datetime:
    return datetime.fromtimestamp(int(v) / 1000, UTC)


def money(v, digits) -> float:
    return (v or 0) / 10 ** (digits if digits is not None else 2)


class CTraderBroker(Broker):
    def __init__(self, profile: BrokerProfile, data_dir: Path, url: str | None = None):
        self.profile = profile
        self.name = profile.name
        self.store = TokenStore(data_dir, profile.credentials)
        self.url = url or endpoint(profile.env)
        self.account_id = int(profile.account_id) if profile.account_id else None
        self.client: CTraderClient | None = None
        self.tokens: Tokens | None = None
        self._lock = asyncio.Lock()
        self._names: dict[str, int] = {}          # broker symbol name -> symbolId
        self._by_id: dict[int, str] = {}          # symbolId -> broker symbol name
        self._details: dict[int, dict] = {}       # symbolId -> ProtoOASymbol
        self._assets: dict[int, str] = {}
        self.unrealized: dict[str, float] = {}   # positionId -> net unrealised P/L, from the last account()  # NOTE T-10
        self._spots: dict[int, dict] = {}         # symbolId -> {"bid": float, "ask": float, "time": datetime}
        self.last_latency_ms: float | None = None
        self.can_refresh = True                   # False: a second connection on the Trader's token file (node/quotes.py)

    # ---------------- session ----------------
    async def connect(self) -> None:
        async with self._lock:
            await self._connect()

    async def _connect(self) -> None:
        c = CTraderClient(self.url)
        await c.connect()
        c.on_event = self._on_event
        try:
            creds = self.profile.credentials
            await c.request(M.APPLICATION_AUTH_REQ, {"clientId": creds.client_id, "clientSecret": creds.client_secret})
            self.tokens = self.store.load()
            if self.tokens.due() and self.can_refresh:
                await self._refresh(c)
            if self.account_id is not None:
                await self._with_token(c, lambda: c.request(M.ACCOUNT_AUTH_REQ, {
                    "ctidTraderAccountId": self.account_id, "accessToken": self.tokens.access}))
        except BaseException:
            await c.close()
            raise
        self.client = c

    async def _refresh(self, c: CTraderClient) -> None:
        if not self.can_refresh:                  # only the Trader renews the pair: take the newest from its file
            self.tokens = self.store.load()
            return
        res = await c.request(M.REFRESH_TOKEN_REQ, {"refreshToken": self.tokens.refresh})
        p = res["payload"]
        self.tokens = self.store.save(p["accessToken"], p["refreshToken"], p.get("expiresIn"))

    async def _with_token(self, c: CTraderClient, call):
        """Run a call that uses the access token; on a token error refresh once and retry."""
        try:
            return await call()
        except BrokerError as e:
            if e.code not in M.TOKEN_ERRORS:
                raise
            await self._refresh(c)
            return await call()

    async def close(self) -> None:
        if self.client is not None:
            await self.client.close()
            self.client = None

    async def _c(self) -> CTraderClient:
        if self.client is None or not self.client.connected:
            async with self._lock:
                if self.client is None or not self.client.connected:
                    await self._connect()
        return self.client

    def _acc(self) -> int:
        if self.account_id is None:
            raise NotConfigured(f"{self.profile.env_prefix}_ACCOUNT_ID is empty (run: tradelab broker accounts)")
        return self.account_id

    async def _req(self, payload_type: int, payload: dict, timeout: float | None = None) -> dict:
        c = await self._c()
        t0 = time.monotonic()
        res = await c.request(payload_type, {"ctidTraderAccountId": self._acc(), **payload}, timeout)
        self.last_latency_ms = (time.monotonic() - t0) * 1000
        return res["payload"]

    def _on_event(self, msg: dict) -> None:
        pt, p = msg.get("payloadType"), msg.get("payload", {})
        if pt == M.SPOT_EVENT:
            spot = self._spots.setdefault(int(p["symbolId"]), {})
            for side in ("bid", "ask"):
                if p.get(side):
                    spot[side] = p[side] / M.PRICE_SCALE
            spot["time"] = from_ms(p["timestamp"]) if p.get("timestamp") else datetime.now(UTC)

    # ---------------- accounts ----------------
    async def list_accounts(self) -> list[dict]:
        """Every account the token can reach (works before <PREFIX>_ACCOUNT_ID is set)."""
        c = await self._c()
        res = await self._with_token(c, lambda: c.request(
            M.GET_ACCOUNTS_BY_ACCESS_TOKEN_REQ, {"accessToken": self.tokens.access}))
        return [{"account_id": str(a["ctidTraderAccountId"]), "login": str(a.get("traderLogin", "")),
                 "live": bool(a.get("isLive")), "broker": a.get("brokerTitleShort", "")}
                for a in res["payload"].get("ctidTraderAccount", [])]

    async def _asset(self, asset_id: int) -> str:
        if not self._assets:
            p = await self._req(M.ASSET_LIST_REQ, {})
            self._assets = {int(a["assetId"]): a.get("displayName") or a["name"] for a in p.get("asset", [])}
        return self._assets.get(int(asset_id), str(asset_id))

    async def account(self) -> Account:
        t = (await self._req(M.TRADER_REQ, {}))["trader"]
        digits = t.get("moneyDigits", 2)
        balance = money(t["balance"], digits)
        equity = None
        try:
            p = await self._req(M.GET_POSITION_UNREALIZED_PNL_REQ, {})
            self.unrealized = {str(x["positionId"]): money(x.get("netUnrealizedPnL"), p.get("moneyDigits", digits))
                               for x in p.get("positionUnrealizedPnL", [])}          # NOTE T-10: per position, for open_r
            equity = balance + sum(self.unrealized.values())
        except BrokerError:
            pass
        lev = t.get("leverageInCents")
        return Account(broker=self.name, account_id=str(self._acc()), login=str(t.get("traderLogin", "")),
                       is_demo=self.profile.is_demo, hedging=t.get("accountType", M.HEDGED) == M.HEDGED,
                       currency=await self._asset(t["depositAssetId"]), balance=balance,
                       leverage=lev / 100 if lev else None, trading_allowed=t.get("accessRights", ACCESS_OK) == ACCESS_OK,
                       broker_title=t.get("brokerName", self.profile.title), equity=equity)

    # ---------------- symbols ----------------
    async def _load_names(self) -> None:
        if not self._names:
            p = await self._req(M.SYMBOLS_LIST_REQ, {"includeArchivedSymbols": False})
            for s in p.get("symbol", []):
                if s.get("enabled", True) and s.get("symbolName"):
                    self._names[s["symbolName"]] = int(s["symbolId"])
                    self._by_id[int(s["symbolId"])] = s["symbolName"]

    async def _detail(self, ids) -> None:
        missing = sorted({int(i) for i in ids} - set(self._details))
        if missing:
            p = await self._req(M.SYMBOL_BY_ID_REQ, {"symbolId": missing})
            for s in p.get("symbol", []):
                self._details[int(s["symbolId"])] = s

    async def broker_symbols(self) -> list[str]:
        await self._load_names()
        return sorted(self._names)

    async def symbol(self, logical: str) -> SymbolInfo:
        if logical in self.profile.unavailable:
            raise SymbolUnavailable(f"{logical}: {self.profile.unavailable[logical]}", "UNAVAILABLE")
        name = self.profile.symbols.get(logical)
        if not name:
            raise SymbolUnavailable(f"{logical} is not in config/brokers/{self.name}.yaml", "NOT_MAPPED")
        await self._load_names()
        if name not in self._names:
            raise SymbolUnavailable(f"{self.name} has no symbol {name!r} (for {logical}); fix config/brokers/{self.name}.yaml",
                                    "SYMBOL_NOT_FOUND")
        sid = self._names[name]
        await self._detail([sid])
        return self._info(logical, name, self._details[sid])

    @staticmethod
    def _info(logical: str, name: str, d: dict) -> SymbolInfo:
        lot = d.get("lotSize") or 10_000_000
        stop = d.get("slDistance", 0) if d.get("distanceSetIn", 1) == 1 else 0
        return SymbolInfo(logical=logical, name=name, symbol_id=str(d["symbolId"]), digits=int(d["digits"]),
                          lot_size=lot / 100, min_lots=d.get("minVolume", lot // 100) / lot,
                          step_lots=d.get("stepVolume", lot // 100) / lot, max_lots=d.get("maxVolume", lot * 100) / lot,
                          tradable=d.get("tradingMode", M.TRADING_ENABLED) == M.TRADING_ENABLED,
                          min_stop_points=int(stop or 0))

    def _logical(self, symbol_id: int) -> str | None:
        return self.profile.logical_for(self._by_id.get(int(symbol_id), ""))

    def _lot(self, symbol_id: int) -> int:
        return self._details.get(int(symbol_id), {}).get("lotSize") or 10_000_000

    # ---------------- market data ----------------
    async def bars(self, logical: str, timeframe: str, start: datetime, end: datetime | None = None) -> list[Bar]:
        info = await self.symbol(logical)
        sid, period, step = int(info.symbol_id), M.PERIOD[timeframe], timedelta(minutes=TF_MINUTES[timeframe])
        now = datetime.now(UTC)
        end = min(end or now, now)
        out: dict[datetime, Bar] = {}
        t0 = start
        while t0 < end:
            t1 = min(t0 + CHUNK[timeframe], end)
            to = t1
            while True:
                p = await self._req(M.GET_TRENDBARS_REQ, {"fromTimestamp": ms(t0), "toTimestamp": ms(to),
                                                          "period": period, "symbolId": sid})
                got = [self._bar(b) for b in p.get("trendbar", [])]
                for b in got:
                    out[b.time] = b
                if not p.get("hasMore") or not got:
                    break
                oldest = min(b.time for b in got)
                if oldest <= t0 or ms(oldest) >= ms(to):
                    break
                to = oldest
            t0 = t1
        return sorted((b for b in out.values() if start <= b.time < end and b.time + step <= now),
                      key=lambda b: b.time)

    @staticmethod
    def _bar(b: dict) -> Bar:
        low = b.get("low", 0)
        s = M.PRICE_SCALE
        return Bar(time=datetime.fromtimestamp(int(b["utcTimestampInMinutes"]) * 60, UTC), open=(low + b.get("deltaOpen", 0)) / s,
                   high=(low + b.get("deltaHigh", 0)) / s, low=low / s, close=(low + b.get("deltaClose", 0)) / s,
                   volume=float(b.get("volume", 0)))

    async def last_bars(self, logical: str, timeframe: str, count: int) -> list[Bar]:
        now = datetime.now(UTC)
        span = timedelta(minutes=TF_MINUTES[timeframe] * count * 2 + 4 * 1440)     # weekends and holidays
        while True:
            got = await self.bars(logical, timeframe, now - span, now)
            if len(got) >= count or span > timedelta(days=3650):
                return got[-count:]
            span *= 2

    async def quote(self, logical: str) -> Quote:
        info = await self.symbol(logical)
        sid = int(info.symbol_id)
        self._spots.pop(sid, None)
        try:
            await self._req(M.SUBSCRIBE_SPOTS_REQ, {"symbolId": [sid]})
        except BrokerError as e:
            if e.code != "ALREADY_SUBSCRIBED":
                raise
        try:
            for _ in range(100):
                s = self._spots.get(sid, {})
                if s.get("bid") and s.get("ask"):
                    return Quote(logical, s["bid"], s["ask"], s["time"])
                await asyncio.sleep(0.1)
            raise BrokerError(f"no price for {logical} within 10 s (market closed?)", "NO_QUOTES")
        finally:
            try:
                await self._req(M.UNSUBSCRIBE_SPOTS_REQ, {"symbolId": [sid]})
            except BrokerError:
                pass

    async def watch_spots(self, logicals) -> dict[str, str]:
        """Stay subscribed to these symbols' prices (last_quote reads them; the spread logger, T-136).
        Returns {logical: why} for the ones it can't watch. A reconnect drops the subscriptions: call it again."""
        bad, sids = {}, []
        for logical in logicals:
            try:
                sids.append(int((await self.symbol(logical)).symbol_id))
            except SymbolUnavailable as e:
                bad[logical] = str(e)
        for sid in sids:                    # one a request: one already subscribed must not refuse the rest
            try:
                await self._req(M.SUBSCRIBE_SPOTS_REQ, {"symbolId": [sid]})
            except BrokerError as e:
                if e.code != "ALREADY_SUBSCRIBED":
                    raise
        return bad

    async def unwatch_spots(self, logicals) -> None:
        """Drop the subscriptions watch_spots made (the quote switch turned off)."""
        for logical in logicals:
            try:
                sid = int((await self.symbol(logical)).symbol_id)
                await self._req(M.UNSUBSCRIBE_SPOTS_REQ, {"symbolId": [sid]})
            except (BrokerError, SymbolUnavailable):
                pass

    def last_quote(self, logical: str) -> Quote | None:
        """The last price a watched symbol's spot events gave (its `time`: when it last changed), None before one."""
        sid = self._names.get(self.profile.symbols.get(logical, ""))
        s = self._spots.get(sid, {}) if sid is not None else {}
        return Quote(logical, s["bid"], s["ask"], s["time"]) if s.get("bid") and s.get("ask") else None

    async def symbol_detail(self, logical: str, fresh: bool = False) -> dict:
        """The broker's raw symbol record (ProtoOASymbol: swaps, digits, pipPosition ...); fresh=True asks again."""
        sid = int((await self.symbol(logical)).symbol_id)
        if fresh:
            self._details.pop(sid, None)
            await self._detail([sid])
        return dict(self._details[sid])

    # ---------------- positions, orders, deals ----------------
    async def _reconcile(self) -> dict:
        await self._load_names()
        p = await self._req(M.RECONCILE_REQ, {})
        await self._detail([x["tradeData"]["symbolId"] for x in p.get("position", []) + p.get("order", [])])
        return p

    def _position(self, x: dict) -> Position:
        td = x["tradeData"]
        md = x.get("moneyDigits", 2)
        sid = int(td["symbolId"])
        return Position(position_id=str(x["positionId"]), logical=self._logical(sid) or self._by_id.get(sid, str(sid)),
                        side=M.SIDE_NAME[td["tradeSide"]], lots=td["volume"] / self._lot(sid), open_price=x.get("price", 0.0),
                        open_time=from_ms(td.get("openTimestamp", 0)), sl=x.get("stopLoss"), tp=x.get("takeProfit"),
                        label=td.get("label", ""), comment=td.get("comment", ""), swap=money(x.get("swap"), md),
                        commission=money(x.get("commission"), md))

    async def positions(self) -> list[Position]:
        p = await self._reconcile()
        return [self._position(x) for x in p.get("position", [])]

    async def orders(self) -> list[PendingOrder]:
        p = await self._reconcile()
        out = []
        for o in p.get("order", []):
            if o.get("closingOrder") or o.get("orderType") not in (M.LIMIT, M.STOP):
                continue
            td, sid = o["tradeData"], int(o["tradeData"]["symbolId"])
            out.append(PendingOrder(order_id=str(o["orderId"]), logical=self._logical(sid) or self._by_id.get(sid, str(sid)),
                                    side=M.SIDE_NAME[td["tradeSide"]], kind=M.ORDER_KIND[o["orderType"]],
                                    lots=td["volume"] / self._lot(sid), price=o.get("limitPrice") or o.get("stopPrice") or 0.0,
                                    sl=o.get("stopLoss"), tp=o.get("takeProfit"), label=td.get("label", ""),
                                    comment=td.get("comment", ""),
                                    expires=from_ms(o["expirationTimestamp"]) if o.get("expirationTimestamp") else None))
        return out

    async def deals(self, start: datetime, end: datetime | None = None) -> list[Deal]:
        await self._load_names()
        end = end or datetime.now(UTC)
        raw: dict[int, dict] = {}
        t0 = start
        while t0 < end:
            t1 = min(t0 + DEAL_CHUNK, end)
            frm = ms(t0)
            while True:
                p = await self._req(M.DEAL_LIST_REQ, {"fromTimestamp": frm, "toTimestamp": ms(t1), "maxRows": 1000})
                got = p.get("deal", [])
                for d in got:
                    raw[int(d["dealId"])] = d
                if not p.get("hasMore") or not got:
                    break
                frm = max(int(d["executionTimestamp"]) for d in got) + 1
            t0 = t1
        return await self._deals(raw)

    async def deals_for_position(self, position_id: str) -> list[Deal]:
        await self._load_names()
        # NOTE Part 1: the real demo (2026-09-30) refuses a window over one week, and one ending at or after ITS clock,
        # which runs a little behind ours (INCORRECT_BOUNDARIES; the old from=0 .. now+60s always failed). Walk back
        # week by week until the opening deal is in; a refused "now" is asked again a second earlier (up to CLOCK_MARGIN).
        raw: dict[int, dict] = {}
        to = ms(datetime.now(UTC))
        for _ in range(POSITION_WEEKS):
            start = to - int(DEAL_CHUNK.total_seconds() * 1000) + 1
            frm = start
            while True:
                req = {"positionId": int(position_id), "fromTimestamp": frm, "toTimestamp": to}
                try:
                    p = await self._req(M.DEAL_LIST_BY_POSITION_ID_REQ, req)
                except BrokerError as e:
                    if e.code != "INCORRECT_BOUNDARIES" or to < ms(datetime.now(UTC)) - CLOCK_MARGIN_MS:
                        raise
                    to -= 1000                                     # step back a second at a time
                    start = frm = to - int(DEAL_CHUNK.total_seconds() * 1000) + 1
                    continue
                got = p.get("deal", [])
                for d in got:
                    raw[int(d["dealId"])] = d
                if not p.get("hasMore") or not got:
                    break
                frm = max(int(d["executionTimestamp"]) for d in got) + 1
            if any(d.get("closePositionDetail") is None for d in raw.values()):
                break                                              # the opening deal is in: the whole position is
            to = start - 1
        return await self._deals(raw)

    async def _deals(self, raw: dict[int, dict]) -> list[Deal]:
        await self._detail([d["symbolId"] for d in raw.values()])
        out = []
        for d in sorted(raw.values(), key=lambda d: (int(d["executionTimestamp"]), int(d["dealId"]))):
            if d.get("dealStatus") not in (2, 3):                 # FILLED, PARTIALLY_FILLED
                continue
            sid, md, cp = int(d["symbolId"]), d.get("moneyDigits", 2), d.get("closePositionDetail")
            out.append(Deal(deal_id=str(d["dealId"]), order_id=str(d["orderId"]), position_id=str(d["positionId"]),
                            logical=self._logical(sid), side=M.SIDE_NAME[d["tradeSide"]],
                            lots=d.get("filledVolume", d["volume"]) / self._lot(sid), price=d.get("executionPrice", 0.0),
                            time=from_ms(d["executionTimestamp"]), closing=cp is not None,
                            profit=money(cp.get("grossProfit"), cp.get("moneyDigits", md)) if cp else 0.0,
                            commission=money(d.get("commission"), md),
                            swap=money(cp.get("swap"), cp.get("moneyDigits", md)) if cp else 0.0))
        return out

    # ---------------- trading ----------------
    @staticmethod
    def _volume(info: SymbolInfo, lots: float) -> int:
        lot = info.lot_size * 100                                  # lotSize in cents
        step = max(1, round(info.step_lots * lot))
        return int(round(lots * lot) // step * step)

    async def _await_final(self, c: CTraderClient, first: dict, done: asyncio.Future, want: set[int]) -> dict:
        if first.get("payloadType") == M.EXECUTION_EVENT and first["payload"].get("executionType") in want:
            return first
        return await asyncio.wait_for(done, 20)

    @staticmethod
    def _failed(msg: dict) -> OrderResult | None:
        p = msg.get("payload", {})
        et = p.get("executionType")
        if et in (M.ORDER_REJECTED, M.ORDER_CANCELLED, M.ORDER_EXPIRED, M.ORDER_CANCEL_REJECTED):
            return OrderResult(ok=False, code=p.get("errorCode") or {7: "ORDER_REJECTED", 5: "ORDER_CANCELLED",
                                                                     6: "ORDER_EXPIRED", 8: "CANCEL_REJECTED"}[et],
                               message="rejected by the broker", raw=p)
        return None

    async def place(self, request: OrderRequest) -> OrderResult:
        t0 = time.monotonic()
        info = await self.symbol(request.logical)
        volume = self._volume(info, request.lots)
        if volume <= 0:
            return OrderResult(ok=False, code="TRADING_BAD_VOLUME", message=f"{request.lots} lots is below one volume step")
        coid = request.client_id or uuid.uuid4().hex[:20]
        payload = {"symbolId": int(info.symbol_id), "orderType": M.ORDER_TYPE[request.kind],
                   "tradeSide": M.SIDE[request.side], "volume": volume, "clientOrderId": coid}
        if request.label:
            payload["label"] = request.label[:100]
        if request.comment:
            payload["comment"] = request.comment[:512]
        if request.kind == "market":
            q = await self.quote(request.logical)
            ref = q.ask if request.side == "buy" else q.bid
            sign = 1 if request.side == "buy" else -1
            for key, price, below in (("relativeStopLoss", request.sl, True), ("relativeTakeProfit", request.tp, False)):
                if price is None:
                    continue
                dist = (ref - price) * sign if below else (price - ref) * sign
                if dist <= 0:
                    what = "stop-loss" if below else "take-profit"
                    return OrderResult(ok=False, code="TRADING_BAD_STOPS",
                                       message=f"{what} {price} is on the wrong side of the price {ref}")
                payload[key] = int(round(round(dist, info.digits) * M.PRICE_SCALE))
            want = {M.ORDER_FILLED}
        else:
            if request.price is None:
                return OrderResult(ok=False, code="INVALID_REQUEST", message=f"{request.kind} order needs a price")
            payload["limitPrice" if request.kind == "limit" else "stopPrice"] = info.round_price(request.price)
            if request.sl is not None:
                payload["stopLoss"] = info.round_price(request.sl)
            if request.tp is not None:
                payload["takeProfit"] = info.round_price(request.tp)
            if request.expires:
                payload["timeInForce"], payload["expirationTimestamp"] = M.GOOD_TILL_DATE, ms(request.expires)
            else:
                payload["timeInForce"] = M.GOOD_TILL_CANCEL
            want = {M.ORDER_ACCEPTED}
        c = await self._c()
        final = want | {M.ORDER_REJECTED, M.ORDER_CANCELLED, M.ORDER_EXPIRED}
        done = c.wait_for(lambda m: m.get("payloadType") == M.EXECUTION_EVENT
                          and m["payload"].get("order", {}).get("clientOrderId") == coid
                          and m["payload"].get("executionType") in final)
        try:
            first = await c.request(M.NEW_ORDER_REQ, {"ctidTraderAccountId": self._acc(), **payload})
            msg = await self._await_final(c, first, done, final)
        except BrokerError as e:
            return OrderResult(ok=False, code=e.code, message=str(e), latency_ms=(time.monotonic() - t0) * 1000)
        except asyncio.TimeoutError:
            return OrderResult(ok=False, code="TIMEOUT", message="no fill confirmation within 20 s; check positions()",
                               latency_ms=(time.monotonic() - t0) * 1000)
        finally:
            c.cancel_wait(done)
        latency = (time.monotonic() - t0) * 1000
        if failed := self._failed(msg):
            return replace(failed, latency_ms=latency)
        p = msg["payload"]
        order, pos = p.get("order", {}), p.get("position") or {}
        price = order.get("executionPrice") if request.kind == "market" else (order.get("limitPrice") or order.get("stopPrice"))
        sl = pos.get("stopLoss", order.get("stopLoss")) if pos else order.get("stopLoss")
        tp = pos.get("takeProfit", order.get("takeProfit")) if pos else order.get("takeProfit")
        code = message = None
        if request.kind == "market" and pos and ((request.sl is not None and sl is None) or (request.tp is not None and tp is None)):
            sl, tp = await self._stops_after_fill(str(pos["positionId"]), request.sl is not None, request.tp is not None, sl, tp)
            if (request.sl is not None and sl is None) or (request.tp is not None and tp is None):
                code, message = "STOPS_MISSING", f"the broker holds no {'stop-loss' if sl is None else 'take-profit'} "                                                  f"{STOPS_WAIT_S:g} s after the fill"
            latency = (time.monotonic() - t0) * 1000
        return OrderResult(ok=True, order_id=str(order.get("orderId")), position_id=str(pos["positionId"]) if pos else None,
                           price=price, sl=sl, tp=tp, code=code, message=message or "", latency_ms=latency, raw=p)

    async def _stops_after_fill(self, position_id: str, want_sl: bool, want_tp: bool, sl, tp) -> tuple:
        """The real server sends the fill before it attaches relative stops (~0.3 s later): read the position back."""
        end = time.monotonic() + STOPS_WAIT_S
        while time.monotonic() < end and ((want_sl and sl is None) or (want_tp and tp is None)):
            await asyncio.sleep(0.1)
            p = await self._find(position_id)
            if p is None:                                              # closed already (stopped out, closed by hand)
                break
            sl, tp = p.sl if p.sl is not None else sl, p.tp if p.tp is not None else tp
        return sl, tp

    async def _find(self, position_id: str) -> Position | None:
        return next((p for p in await self.positions() if p.position_id == str(position_id)), None)

    async def modify_position(self, position_id: str, sl: float | None = None, tp: float | None = None) -> OrderResult:
        t0 = time.monotonic()
        pos = await self._find(position_id)
        if pos is None:
            return OrderResult(ok=False, code="POSITION_NOT_FOUND", message=f"no open position {position_id}")
        info = await self.symbol(pos.logical) if pos.logical in self.profile.symbols else None
        rnd = info.round_price if info else (lambda v: v)
        payload = {"positionId": int(position_id)}
        new_sl, new_tp = (sl if sl is not None else pos.sl), (tp if tp is not None else pos.tp)
        if new_sl is not None:
            payload["stopLoss"] = rnd(new_sl)
        if new_tp is not None:
            payload["takeProfit"] = rnd(new_tp)
        try:
            p = await self._req(M.AMEND_POSITION_SLTP_REQ, payload)
        except BrokerError as e:
            return OrderResult(ok=False, code=e.code, message=str(e), latency_ms=(time.monotonic() - t0) * 1000)
        if failed := self._failed({"payload": p}):
            return failed
        np = p.get("position", {})
        return OrderResult(ok=True, position_id=str(position_id), sl=np.get("stopLoss", new_sl),
                           tp=np.get("takeProfit", new_tp), latency_ms=(time.monotonic() - t0) * 1000, raw=p)

    async def close_position(self, position_id: str, lots: float | None = None) -> OrderResult:
        t0 = time.monotonic()
        pos = await self._find(position_id)
        if pos is None:
            return OrderResult(ok=False, code="POSITION_NOT_FOUND", message=f"no open position {position_id}")
        info = await self.symbol(pos.logical)
        volume = self._volume(info, lots if lots is not None else pos.lots)
        c = await self._c()
        final = {M.ORDER_FILLED, M.ORDER_REJECTED, M.ORDER_CANCELLED}
        done = c.wait_for(lambda m: m.get("payloadType") == M.EXECUTION_EVENT
                          and str(m["payload"].get("position", {}).get("positionId")) == str(position_id)
                          and m["payload"].get("executionType") in final)
        try:
            first = await c.request(M.CLOSE_POSITION_REQ, {"ctidTraderAccountId": self._acc(),
                                                           "positionId": int(position_id), "volume": volume})
            msg = await self._await_final(c, first, done, final)
        except BrokerError as e:
            return OrderResult(ok=False, code=e.code, message=str(e), latency_ms=(time.monotonic() - t0) * 1000)
        except asyncio.TimeoutError:
            return OrderResult(ok=False, code="TIMEOUT", message="no close confirmation within 20 s")
        finally:
            c.cancel_wait(done)
        if failed := self._failed(msg):
            return failed
        p = msg["payload"]
        return OrderResult(ok=True, order_id=str(p.get("order", {}).get("orderId")), position_id=str(position_id),
                           price=p.get("order", {}).get("executionPrice"), latency_ms=(time.monotonic() - t0) * 1000, raw=p)

    async def cancel_order(self, order_id: str) -> OrderResult:
        t0 = time.monotonic()
        try:
            p = await self._req(M.CANCEL_ORDER_REQ, {"orderId": int(order_id)})
        except BrokerError as e:
            return OrderResult(ok=False, code=e.code, message=str(e), latency_ms=(time.monotonic() - t0) * 1000)
        ok = p.get("executionType") == M.ORDER_CANCELLED
        return OrderResult(ok=ok, order_id=str(order_id), code=None if ok else "UNABLE_TO_CANCEL_ORDER",
                           latency_ms=(time.monotonic() - t0) * 1000, raw=p)
