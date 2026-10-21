"""The Trader's loop: heartbeat, broker connection, recording, standby rules, settings bundle.

What runs today:
- heartbeat every 10 s; the broker connection with retry and back-off
- every 30 s: account, open positions, pending orders, and new deals -> journal rows
- an equity snapshot row every 15 minutes
- the settings bundle: a pending bundle is applied at the next whole minute
- trading / standby: `can_open()` is the gate the order executor must pass
- the one-trader rule: every TradeLab order is labelled "tl:<node>:...". A position labelled by
  ANOTHER node that was opened after this Trader started trading means two Traders trade the same
  account, so this one goes to standby by itself.

- trading (execution/trading.py): on every bar close the bundle's strategies run, their positions are
  managed and their signals become orders through the risk and safety gates; after every poll, positions
  the broker closed become trade rows. A wall-clock jump (the PC slept) or a lost broker connection is a
  GAP: entries wait until the next poll has reconciled, and positions closed meanwhile are OFFLINE_.
"""
from __future__ import annotations

import asyncio
import logging
import shutil
import time
from dataclasses import asdict
from datetime import datetime, timedelta, timezone

from ..broker.base import Broker, BrokerError, NotConfigured
from ..broker.profiles import load_profile
from ..broker.registry import create_broker
from ..execution.trading import Trading
from .bundle import BundleStore
from .quotes import QuoteService
from .settings import TraderSettings
from .store import TraderStore, now_iso

LOST = ("DISCONNECTED", "CONNECT_FAILED")             # the socket dropped: reconnect, not an error

log = logging.getLogger("tradelab.trader")
UTC = timezone.utc
ENGINE = "trading: strategies from the bundle, market orders with SL/TP, fixed money risk"
EQUITY_EVERY_S = 900
LABEL_PREFIX = "tl"


def label_for(node: str, tag: str) -> str:
    """The broker label on every TradeLab order: tl:<node>:<strategy@version|track>."""
    return f"{LABEL_PREFIX}:{node}:{tag}"[:100]


def label_node(label: str) -> str | None:
    parts = (label or "").split(":")
    return parts[1] if len(parts) >= 3 and parts[0] == LABEL_PREFIX else None


def _iso(t: datetime) -> str:
    return t.astimezone(UTC).isoformat(timespec="milliseconds")


class TraderRuntime:
    def __init__(self, settings: TraderSettings, store: TraderStore, bundles: BundleStore, broker_factory=None):
        self.s, self.store, self.bundles = settings, store, bundles
        self.factory = broker_factory or self._default_factory
        self.broker: Broker | None = None
        self.broker_error: str | None = None
        self.account = None
        self.positions: list = []
        self.orders: list = []
        self.started_at = now_iso()
        self.last_poll: float = 0.0
        self.last_equity_row: float = 0.0
        self._retry_at = 0.0
        self._backoff = 5.0
        self._last_event: str | None = None
        self._stop = asyncio.Event()
        self._lost_at: float | None = None
        self.trading = Trading(self)
        self.quotes = QuoteService(self)
        if hb := store.get("last_heartbeat"):                 # the time the Trader was down is a gap too
            self.trading.note_gap(datetime.fromisoformat(hb).timestamp(), time.time())
        if not store.get("mode"):
            store.set("mode", settings.start_mode)
            store.set("mode_since", now_iso())
            store.set("mode_reason", "start mode (TRADER_START_MODE)")
            if settings.start_mode == "trading":
                store.set("trading_since", now_iso())

    # ---------------- mode ----------------
    @property
    def mode(self) -> str:
        return self.store.get("mode", "standby")

    def set_mode(self, mode: str, reason: str, by: str = "lab") -> bool:
        if mode not in {"trading", "standby"}:
            raise ValueError(mode)
        if mode == self.mode:
            return False
        self.store.set("mode", mode)
        self.store.set("mode_since", now_iso())
        self.store.set("mode_reason", reason)
        if mode == "trading":
            self.store.set("trading_since", now_iso())
        self.store.add("event", {"code": f"MODE_{mode.upper()}", "reason": reason, "by": by, "node": self.s.node})
        log.warning("mode -> %s (%s, by %s)", mode, reason, by)
        return True

    def can_open(self) -> tuple[bool, str]:
        """The gate every new order must pass (open positions are always managed)."""
        if self.mode != "trading":
            return False, f"standby: {self.store.get('mode_reason', '')}"
        if self.broker is None:
            return False, f"broker not connected: {self.broker_error or 'connecting'}"
        if self.bundles.current() is None:
            return False, "no settings bundle applied yet (the Lab sends it)"
        return True, "ok"

    # ---------------- loop ----------------
    def _default_factory(self) -> Broker:
        profile = load_profile(self.s.broker, self.s.root, profile_file=self.bundles.profile_file(self.s.broker))
        return create_broker(profile.require(), self.s.data)

    def _event(self, code: str, **data) -> None:
        """Record an event, but not the same broker event over and over."""
        key = code + str(data.get("error", ""))
        if code.startswith("BROKER_") and key == self._last_event:
            return
        self._last_event = key if code.startswith("BROKER_") else self._last_event
        self.store.add("event", {"code": code, "node": self.s.node, **data})

    def stop(self) -> None:
        self._stop.set()

    async def run(self) -> None:
        self._event("TRADER_STARTED", mode=self.mode, broker=self.s.broker or None, engine=ENGINE)
        last_hb = last_tick = time.time()
        while not self._stop.is_set():
            t = time.time()
            gap_s = float((self.trading.bot.get("system") or {}).get("gap_detect_s", 30))
            if t - last_tick > gap_s:                       # the loop didn't run: the PC slept
                self._event("GAP", start=_iso(datetime.fromtimestamp(last_tick, UTC)),
                            end=_iso(datetime.fromtimestamp(t, UTC)), seconds=round(t - last_tick))
                self.trading.note_gap(last_tick, t)
            last_tick = t
            if t - last_hb >= self.s.heartbeat_s:
                self.store.set("last_heartbeat", now_iso())
                last_hb = t
            await self._turn()
            try:
                await asyncio.wait_for(self._stop.wait(), 1.0)
            except asyncio.TimeoutError:
                pass
        await self._drop_broker()
        self._event("TRADER_STOPPED")

    async def _turn(self) -> None:
        """One pass of the loop: the bundle, the broker, the bar closes. A dropped socket in the middle of a step
        is a reconnect (BROKER_DISCONNECTED, then BROKER_CONNECTED: the BRIEF's reconnect count), not a LOOP_ERROR."""
        try:
            self._maybe_apply_bundle()
            await self._broker_step()
            if self.broker is not None:
                await self.trading.step()
            await self.quotes.step()
        except BrokerError as e:
            if e.code in LOST:
                await self._lost(e)
            else:
                log.exception("trader loop: %s", e)
                self._event("LOOP_ERROR", error=str(e)[:300])
        except Exception as e:                              # the loop must never die
            log.exception("trader loop: %s", e)
            self._event("LOOP_ERROR", error=str(e)[:300])

    async def _lost(self, e: BrokerError) -> None:
        """The broker connection is gone: note when, drop it, and connect again in 5 s (the gap is noted on the
        reconnect). A dropped socket is BROKER_DISCONNECTED (counted as a reconnect); anything else BROKER_LOST."""
        self.broker_error = str(e)
        self._event("BROKER_DISCONNECTED" if e.code in LOST else "BROKER_LOST", error=str(e)[:300])
        self._lost_at = self._lost_at or time.time()
        await self._drop_broker()
        self._retry_at = time.time() + 5

    def _maybe_apply_bundle(self) -> None:
        pending = self.bundles.dir / "pending.json"
        if not pending.exists():
            return
        if int(time.time() // 60) <= int(pending.stat().st_mtime // 60):
            return                                            # wait for the next bar close (whole minute)
        before = self.bundles.profile_file(self.s.broker) if self.s.broker else None
        old_profile = before.read_text(encoding="utf-8") if before else None
        meta = self.bundles.apply_pending()
        if meta:
            self._event("BUNDLE_APPLIED", sha256=meta["sha256"])
            after = self.bundles.profile_file(self.s.broker) if self.s.broker else None
            if after and after.read_text(encoding="utf-8") != old_profile and self.broker is not None:
                asyncio.ensure_future(self._drop_broker())      # reconnect with the new symbol map

    async def _drop_broker(self) -> None:
        b, self.broker = self.broker, None
        if b is not None:
            try:
                await b.close()
            except Exception:
                pass

    async def _broker_step(self) -> None:
        if not self.s.broker:
            self.broker_error = "BROKER is not set in .env"
            return
        if self.broker is None:
            if time.time() < self._retry_at:
                return
            try:
                b = self.factory()
                await b.connect()
            except NotConfigured as e:
                self.broker_error = str(e)
                self._retry_at = time.time() + 300
                self._event("BROKER_NOT_CONFIGURED", error=str(e))
                return
            except (BrokerError, OSError, asyncio.TimeoutError) as e:
                self.broker_error = str(e)
                self._retry_at = time.time() + self._backoff
                self._backoff = min(self._backoff * 2, 300)
                self._event("BROKER_ERROR", error=str(e)[:300])
                return
            self.broker, self.broker_error, self._backoff = b, None, 5.0
            self._event("BROKER_CONNECTED", broker=self.s.broker)
            if self._lost_at is not None:
                self.trading.note_gap(self._lost_at, time.time())
                self._lost_at = None
            self.last_poll = 0.0
        if time.time() - self.last_poll >= self.s.poll_s:
            await self.poll()

    async def poll(self) -> None:
        b = self.broker
        try:
            acc = await b.account()
            positions = await b.positions()
            orders = await b.orders()
            cursor = self.store.get("deal_cursor")
            since = (datetime.fromisoformat(cursor) - timedelta(minutes=10)) if cursor else datetime.now(UTC) - timedelta(days=2)
            asked = datetime.now(UTC)
            deals = await b.deals(since)
        except BrokerError as e:
            await self._lost(e)
            return
        self.last_poll = time.time()
        self.account, self.positions, self.orders = acc, positions, orders
        self.store.set_open_refs([p.position_id for p in positions])
        # every deal before `asked` is in: the next window starts 10 min before it, so the cursor never moves back
        # (it used to, by 10 min a poll on a quiet account) and an old deal can't outlive `seen` in the window (A-20)
        latest = max(asked, datetime.fromisoformat(cursor)) if cursor else asked
        for d in deals:
            latest = max(latest, d.time)
            if not self.store.seen(f"deal:{d.deal_id}"):
                row = asdict(d)
                row["time"] = _iso(d.time)
                self.store.add("deal", row, ref=d.position_id, time=_iso(d.time))
        self.store.set("deal_cursor", _iso(latest))
        if time.time() - self.last_equity_row >= EQUITY_EVERY_S:
            self.store.add("equity", {"balance": acc.balance, "equity": acc.equity, "currency": acc.currency,
                                      "positions": len(positions), "orders": len(orders)})
            self.last_equity_row = time.time()
        self._check_foreign(positions)
        try:
            await self.trading.sync_pending(orders, deals)      # stop / limit entries that filled become positions
            await self.trading.reconcile(positions)
            self.trading.reconciled()
        except BrokerError as e:
            self._event("RECONCILE_ERROR", error=str(e)[:300])

    def _check_foreign(self, positions) -> None:
        if self.mode != "trading":
            return
        since = self.store.get("trading_since")
        if not since:
            return
        since_t = datetime.fromisoformat(since)
        for p in positions:
            node = label_node(p.label)
            if node and node != self.s.node and p.open_time > since_t:
                self.set_mode("standby", f"position {p.position_id} was opened by Trader {node!r} after this Trader "
                                         "started trading: two Traders on one account", by="self")
                return

    # ---------------- data for the API ----------------
    async def bars(self, symbol: str, tf: str, start: datetime, end: datetime) -> list:
        if self.broker is None:
            raise BrokerError(f"broker not connected: {self.broker_error or 'connecting'}", "DISCONNECTED")
        return await self.broker.bars(symbol, tf, start, end)

    async def broker_symbols(self) -> list[str]:
        """The broker's own symbol names (read-only): to map a new symbol in config/brokers/ without a second login."""
        if self.broker is None:
            raise BrokerError(f"broker not connected: {self.broker_error or 'connecting'}", "DISCONNECTED")
        return await self.broker.broker_symbols()

    async def deals_for(self, position_id: str) -> list:
        """A position's deals at the broker (read-only; the Lab's `trader repair-trades`, I-014)."""
        if self.broker is None:
            raise BrokerError(f"broker not connected: {self.broker_error or 'connecting'}", "DISCONNECTED")
        return await self.broker.deals_for_position(position_id)

    def status(self) -> dict:
        hb = self.store.get("last_heartbeat")
        age = (datetime.now(UTC) - datetime.fromisoformat(hb)).total_seconds() if hb else None
        try:
            du = shutil.disk_usage(self.s.data)
            disk = {"used_pct": round(100 * du.used / du.total, 1), "free_bytes": du.free}
        except OSError:
            disk = {"used_pct": None, "free_bytes": None}
        journal = self.store.stats()
        flags = []
        if disk["used_pct"] is not None and disk["used_pct"] >= self.s.disk_warn_pct and journal["uncollected"]:
            flags.append("DISK_HIGH")
        ok, why = self.can_open()
        acc = self.account
        pnl = getattr(self.broker, "unrealized", None) or {}
        pending = self.bundles.pending()
        return {
            "node": self.s.node, "store_id": self.store.store_id, "started_at": self.started_at,
            "heartbeat_at": hb, "heartbeat_age_s": round(age, 1) if age is not None else None,
            "mode": self.mode, "mode_since": self.store.get("mode_since"), "mode_reason": self.store.get("mode_reason"),
            "can_open": ok, "can_open_reason": why, "engine": ENGINE,
            "broker": {"name": self.s.broker or None, "connected": self.broker is not None, "error": self.broker_error,
                       "latency_ms": round(getattr(self.broker, "last_latency_ms", 0) or 0, 1) if self.broker else None},
            "account": None if acc is None else {"id": acc.account_id, "login": acc.login, "demo": acc.is_demo,
                                                 "currency": acc.currency, "balance": acc.balance, "equity": acc.equity},
            "positions": [{"id": p.position_id, "symbol": p.logical, "side": p.side, "lots": p.lots, "label": p.label,
                           "profit": pnl.get(p.position_id)}                   # NOTE T-10: net unrealised P/L (open_r)
                          for p in self.positions],
            "orders": len(self.orders),
            "bundle": {"applied": self.bundles.current(), "pending": pending["sha256"] if pending else None},
            "trading": self.trading.status(), "quotes": self.quotes.status(), "journal": journal, "disk": disk, "flags": flags,
        }
