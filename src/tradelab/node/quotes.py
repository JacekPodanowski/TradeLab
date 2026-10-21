"""Live quotes from the Trader's own broker login, for the spread logger (GET /quotes). Off by default.

The Trader is the only program that logs in (docs/BROKER.md -> Who logs in), so the spread logger reads prices
through it instead of holding a token pair of its own. On: the Trader's broker watches the symbols both brokers
offer, and the other broker (Pepperstone when the Trader runs IC Markets) gets a second connection on the SAME
token file that never renews the pair (only the Trader does; it reloads the file when the pair changed).
Off: the extra connection is closed and the prices are unsubscribed, so it costs nothing. The switch is saved in
the Trader's store: POST /quotes {"on": true|false} or `tradelab spreads on|off`, no restart.
"""
from __future__ import annotations

import logging
import time
from datetime import timezone

log = logging.getLogger("tradelab.trader")
UTC = timezone.utc
RETRY_S = 60.0
KEEP_AGE_S = 3600.0                    # a price older than this is not served (market closed)


class QuoteService:
    def __init__(self, runtime, symbols=None, extra_factory=None, clock=time.time):
        self.rt = runtime
        self._symbols = symbols                    # callable -> [logical symbols]; default: common_symbols
        self._extra_factory = extra_factory        # callable(main_name) -> a not-yet-connected broker, or None
        self.clock = clock
        self.extra = None
        self.extra_name: str | None = None
        self.watching: dict[str, object] = {}      # "main" / "extra" -> the client its subscriptions were made on
        self.unwatched: dict[str, dict] = {}
        self.errors: dict[str, str] = {}
        self.retry_at = 0.0

    # ---------------- the switch ----------------
    @property
    def on(self) -> bool:
        return self.rt.store.get("quotes", "off") == "on"

    async def set(self, on: bool) -> bool:
        changed = on != self.on
        self.rt.store.set("quotes", "on" if on else "off")
        if not on:
            await self.stop()
        return changed

    async def stop(self) -> None:
        main = self.rt.broker
        if main is not None and "main" in self.watching:
            await self._unwatch(main)
        if self.extra is not None:
            try:
                await self.extra.close()
            except Exception:                      # noqa: BLE001
                pass
        self.extra, self.extra_name = None, None
        self.watching.clear()
        self.unwatched.clear()
        self.errors.clear()

    async def _unwatch(self, broker) -> None:
        unwatch = getattr(broker, "unwatch_spots", None)
        if unwatch is not None:
            try:
                await unwatch(self.symbols())
            except Exception:                      # noqa: BLE001 - a dropped socket already unsubscribed
                pass

    # ---------------- the loop step ----------------
    def symbols(self) -> list[str]:
        if self._symbols is not None:
            return self._symbols()
        from ..broker.spreads import common_symbols
        return common_symbols(self.rt.s.root)

    def _make_extra(self):
        if self._extra_factory is not None:
            return self._extra_factory(self.rt.s.broker)
        from ..broker.profiles import load_profile
        from ..broker.registry import create_broker
        from ..broker.spreads import BROKERS
        others = [b for b in BROKERS if b != self.rt.s.broker]
        if self.rt.s.broker not in BROKERS or not others:
            return None
        profile = load_profile(others[0], self.rt.s.root).require()
        if profile.platform != "ctrader" or profile.credentials.source != "CTRADER":
            raise RuntimeError(f"{others[0]} has its own login: the Trader only shares its own token pair")
        b = create_broker(profile, self.rt.s.data)
        b.can_refresh = False
        return b

    async def step(self) -> None:
        """Called every pass of the Trader's loop; does nothing (and holds nothing) while off."""
        if not self.on:
            if self.watching or self.extra is not None:
                await self.stop()
            return
        main = self.rt.broker
        if main is not None and hasattr(main, "watch_spots"):
            c = getattr(main, "client", None)
            if c is not None and c.connected and self.watching.get("main") is not c:
                try:
                    self.unwatched["main"] = await main.watch_spots(self.symbols())
                    self.watching["main"] = c
                    self.errors.pop("main", None)
                except Exception as e:             # noqa: BLE001 - never stop the Trader's loop for prices
                    self.errors["main"] = f"{type(e).__name__}: {e}"
        await self._step_extra()

    async def _step_extra(self) -> None:
        if self.clock() < self.retry_at:
            return
        try:
            if self.extra is None:
                self.extra = self._make_extra()
                if self.extra is None:
                    return
                self.extra_name = self.extra.name
            b = self.extra
            if b.client is None or not b.client.connected:
                self.watching.pop("extra", None)
                await b.close()
                await b.connect()
            if self.watching.get("extra") is not b.client:
                self.unwatched["extra"] = await b.watch_spots(self.symbols())
                self.watching["extra"] = b.client
            self.errors.pop("extra", None)
        except Exception as e:                     # noqa: BLE001 - the other broker down never touches trading
            self.errors["extra"] = f"{type(e).__name__}: {e}"
            self.retry_at = self.clock() + RETRY_S
            log.warning("quotes: second broker: %s", self.errors["extra"])

    # ---------------- what GET /quotes serves ----------------
    def snapshot(self) -> dict:
        now = self.clock()
        out: dict = {"on": self.on, "at": now, "brokers": {}, "errors": dict(self.errors)}
        if not self.on:
            return out
        pairs = [(self.rt.s.broker or "main", self.rt.broker, "main"), (self.extra_name, self.extra, "extra")]
        for name, b, key in pairs:
            if b is None or not name or not hasattr(b, "last_quote"):
                continue
            quotes = {}
            for s in self.symbols():
                q = b.last_quote(s)
                if q is None:
                    continue
                age = max(0.0, now - q.time.timestamp())
                if age <= KEEP_AGE_S:
                    quotes[s] = {"bid": q.bid, "ask": q.ask, "age_s": round(age)}
            out["brokers"][name] = {"quotes": quotes, "not_watched": self.unwatched.get(key, {})}
        return out

    def status(self) -> dict:
        return {"on": self.on, "second_broker": self.extra_name, "errors": dict(self.errors)}
