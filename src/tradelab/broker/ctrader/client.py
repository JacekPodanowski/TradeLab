"""cTrader Open API client: JSON over WebSocket (wss://demo|live.ctraderapi.com:5036).

- request(): sends one message and returns the first reply with the same clientMsgId. Error replies
  (ERROR_RES, OA_ERROR_RES, ORDER_ERROR_EVENT) raise BrokerError with the broker's error code.
- wait_for(): a future for the next message matching a predicate (execution events after an order).
- A heartbeat is sent every 10 s; the server drops silent connections after about 30 s.
- Rate limits: 50 requests/s in general and 5/s for history (trendbars, deals); we stay just below.
- When the socket drops, every waiting request fails with BrokerError("DISCONNECTED") and
  `connected` turns False. Reconnecting (and re-authorising) is the adapter's job.
"""
from __future__ import annotations

import asyncio
import itertools
import json
import logging
import os
import time
from typing import Awaitable, Callable

import websockets

from ..base import BrokerError
from . import messages as M

log = logging.getLogger("tradelab.ctrader")
Message = dict                       # {"payloadType": int, "payload": dict, "clientMsgId": str?}


class RateLimiter:
    """At most `rate` calls per second (a sliding one-second window)."""

    def __init__(self, rate: float):
        self.rate, self.stamps = rate, []
        self.lock = asyncio.Lock()

    async def wait(self) -> None:
        async with self.lock:
            while True:
                now = time.monotonic()
                self.stamps = [t for t in self.stamps if now - t < 1.0]
                if len(self.stamps) < self.rate:
                    self.stamps.append(now)
                    return
                await asyncio.sleep(1.0 - (now - self.stamps[0]) + 0.001)


def endpoint(env: str) -> str:
    """The WebSocket URL. CTRADER_URL overrides it (the fake server in tests and local runs)."""
    return os.environ.get("CTRADER_URL") or f"wss://{M.HOSTS[env]}:{M.JSON_PORT}"


class CTraderClient:
    def __init__(self, url: str, *, request_timeout: float = 20.0, heartbeat_s: float = 10.0,
                 general_rate: float = 45, history_rate: float = 4.5):
        self.url = url
        self.request_timeout = request_timeout
        self.heartbeat_s = heartbeat_s
        self.general = RateLimiter(general_rate)
        self.history = RateLimiter(history_rate)
        self.ws = None
        self.connected = False
        self.on_event: Callable[[Message], Awaitable[None] | None] | None = None
        self.on_disconnect: Callable[[str], None] | None = None
        self._ids = itertools.count(1)
        self._pending: dict[str, asyncio.Future] = {}
        self._waiters: list[tuple[Callable[[Message], bool], asyncio.Future]] = []
        self._tasks: list[asyncio.Task] = []

    # ---------------- connection ----------------
    async def connect(self, timeout: float = 15.0) -> None:
        try:
            self.ws = await asyncio.wait_for(
                websockets.connect(self.url, max_size=32 * 2**20, ping_interval=None, open_timeout=timeout), timeout)
        except (OSError, asyncio.TimeoutError, websockets.WebSocketException) as e:
            raise BrokerError(f"cannot connect to {self.url}: {e}", "CONNECT_FAILED") from e
        self.connected = True
        self._tasks = [asyncio.create_task(self._reader(), name="ctrader-reader"),
                       asyncio.create_task(self._heartbeat(), name="ctrader-heartbeat")]

    async def close(self) -> None:
        self.connected = False
        for t in self._tasks:
            t.cancel()
        if self.ws is not None:
            try:
                await self.ws.close()
            except Exception:
                pass
        self._fail_all("closed")

    def _fail_all(self, reason: str) -> None:
        err = BrokerError(f"connection {reason}", "DISCONNECTED")
        for fut in list(self._pending.values()) + [f for _, f in self._waiters]:
            if not fut.done():
                fut.set_exception(err)
        self._pending.clear()
        self._waiters.clear()

    async def _heartbeat(self) -> None:
        try:
            while self.connected:
                await asyncio.sleep(self.heartbeat_s)
                await self._send({"payloadType": M.HEARTBEAT_EVENT, "payload": {}})
        except (asyncio.CancelledError, BrokerError):
            pass

    async def _reader(self) -> None:
        reason = "lost"
        try:
            async for raw in self.ws:
                try:
                    msg = json.loads(raw)
                except ValueError:
                    log.warning("ctrader: unreadable message %.200s", raw)
                    continue
                self._dispatch(msg)
        except asyncio.CancelledError:
            reason = "closed"
            raise
        except websockets.WebSocketException as e:
            reason = f"lost ({e})"
        finally:
            was = self.connected
            self.connected = False
            self._fail_all(reason)
            if was and self.on_disconnect:
                self.on_disconnect(reason)

    def _dispatch(self, msg: Message) -> None:
        pt = msg.get("payloadType")
        if pt == M.HEARTBEAT_EVENT:
            return
        msg.setdefault("payload", {})
        fut = self._pending.pop(msg.get("clientMsgId") or "", None)
        if fut is not None and not fut.done():
            if pt in M.ERRORS:
                p = msg["payload"]
                fut.set_exception(BrokerError(p.get("description") or p.get("errorCode", "error"), p.get("errorCode")))
            else:
                fut.set_result(msg)
        for pred, wfut in list(self._waiters):
            if not wfut.done() and pred(msg):
                wfut.set_result(msg)
                self._waiters.remove((pred, wfut))
        if self.on_event is not None and fut is None:
            res = self.on_event(msg)
            if asyncio.iscoroutine(res):
                asyncio.ensure_future(res)

    # ---------------- messages ----------------
    async def _send(self, msg: dict) -> None:
        if not self.connected or self.ws is None:
            raise BrokerError("not connected", "DISCONNECTED")
        try:
            await self.ws.send(json.dumps(msg, separators=(",", ":")))
        except websockets.WebSocketException as e:
            raise BrokerError(f"send failed: {e}", "DISCONNECTED") from e

    async def send(self, payload_type: int, payload: dict) -> str:
        """Fire and forget; returns the clientMsgId used."""
        await (self.history if payload_type in M.HISTORY else self.general).wait()
        cid = f"tl{next(self._ids)}"
        await self._send({"clientMsgId": cid, "payloadType": payload_type, "payload": payload})
        return cid

    async def request(self, payload_type: int, payload: dict, timeout: float | None = None) -> Message:
        await (self.history if payload_type in M.HISTORY else self.general).wait()
        cid = f"tl{next(self._ids)}"
        fut = asyncio.get_running_loop().create_future()
        self._pending[cid] = fut
        try:
            await self._send({"clientMsgId": cid, "payloadType": payload_type, "payload": payload})
            return await asyncio.wait_for(fut, timeout or self.request_timeout)
        except asyncio.TimeoutError as e:
            raise BrokerError(f"no reply to payloadType {payload_type} within {timeout or self.request_timeout}s",
                              "TIMEOUT") from e
        finally:
            self._pending.pop(cid, None)

    def wait_for(self, predicate: Callable[[Message], bool]) -> asyncio.Future:
        """Register BEFORE sending the request whose follow-up events you need."""
        fut = asyncio.get_running_loop().create_future()
        self._waiters.append((predicate, fut))
        return fut

    def cancel_wait(self, fut: asyncio.Future) -> None:
        self._waiters = [(p, f) for p, f in self._waiters if f is not fut]
        if not fut.done():
            fut.cancel()
