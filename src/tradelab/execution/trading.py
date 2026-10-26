"""The Trader's trading: the bundle's strategies run on every bar close, and L3 acts on what they return.

    trading = Trading(runtime)           # the runtime owns the broker, the journal store and the bundle
    await trading.step()                 # every loop tick; acts once a minute, SETTLE_S after the minute ends
    await trading.reconcile(positions)   # after every poll: positions the broker closed -> trade rows

On a bar close, for every track (strategy x symbol x timeframe) whose bar just closed:
  1. its open positions are managed first: `manage()` on every bar since the last one managed (after a
     sleep or an outage this catches up an overdue flatten, time exit or trailing stop), then ONE change at
     the broker per position (close, or new SL/TP);
  2. then `entry()` on the bar that just closed. A signal becomes a market order only through the gates:
     can_open (trading mode, broker, bundle) -> live lock -> no gap recovery -> not stale -> spread ->
     stop still valid at the current price -> size (fixed money risk, rounded down) -> safety limits -> place.
Every decision (taken or not), order, stop change, close and closed trade is a journal row the Lab collects.
A signal is never executed twice (client id + `seen`), and never late: a stale one is recorded as STALE.
"""
from __future__ import annotations

import asyncio
import hashlib
import json
import logging
import math
import os
import time
from dataclasses import dataclass, field
from datetime import datetime, timezone

import numpy as np
import yaml

from ..broker.base import TF_MINUTES, BrokerError, OrderRequest
from ..market.bar_cache import bucket
from ..market.feed import LiveBars
from ..strategy import synthetic
from ..strategy.engine import InsufficientData, Position as EnginePosition, Track
from ..strategy.series import BarSeries
from ..strategy.orders import entry_orders, order_price, reached
from ..strategy.spec import SpecError, load as load_doc, track_doc, tracks as doc_tracks
from ..symbols import active_symbols, trading_day
from .risk import Book, Safety, Sizing, check, conversion_pair, quote_currency, size

log = logging.getLogger("tradelab.trading")
UTC = timezone.utc
SETTLE_S = 3                        # the broker's bar is complete a moment after the minute ends
SIDE = {"long": "buy", "short": "sell"}
SIGN = {"long": 1, "short": -1}
RATE_LIMITED = "BLOCKED_PAYLOAD_TYPE"   # cTrader: "You are being rate limited"
RATE_PAUSE_S = 2.0
FRESH_QUOTE_S = 1.0                 # a market order older than this prices from a new quote (tools audit A-25)
NEAR_LEVEL = 0.25                   # an exit this close to SL/TP (x the initial risk) counts as that level


def iso(t: float) -> str:
    return datetime.fromtimestamp(t, UTC).isoformat(timespec="seconds")


def file_sha(text: str) -> str:
    return hashlib.sha256(text.replace("\r\n", "\n").encode()).hexdigest()


@dataclass
class Live:
    key: str                        # strategy@vN|SYMBOL@TF: the journal's and the label's track name
    strategy: str
    symbol: str
    tf: str
    track: Track
    need: dict                      # bars per timeframe (the backfill's warm-up plan)
    orders: dict = field(default_factory=dict)   # side -> a stop or limit entry (strategy/orders.py); else market


class Trading:
    def __init__(self, runtime):
        self.rt = runtime
        self.store = runtime.store
        self.sha: str | None = None
        self.live: list[Live] = []
        self.skipped: list[str] = []
        self.bot: dict = {}
        self.safety = Safety()
        self.sizing = Sizing()
        self.feed: LiveBars | None = None
        self._feed_broker = None
        self.last_minute: int | None = None
        self.gap_until = 0.0            # entries wait for a poll that reconciled after a gap
        self.gaps: list[tuple[float, float]] = [tuple(g) for g in json.loads(self.store.get("gaps") or "[]")]
        self._said: set[str] = set()
        self._orphans_for: str | None = None   # the bundle whose orphaned waiting entries were cancelled
        self.archived: set[str] = set()        # families the portfolio marks archived: their positions close
        self.sizes: dict[str, float] = {}      # a family's `size:` on its portfolio line (the small-sample route: 0.25)
        self._archived_for: str | None = None  # the bundle whose archived families' positions were closed
        self._quotes: dict = {}          # one quote per symbol per bar close (quotes subscribe to spots: rate limits)

    # ---------------- the bundle ----------------
    def load(self) -> None:
        cur = self.rt.bundles.current()
        sha = cur["sha256"] if cur else None
        if sha == self.sha:
            return
        self.sha, self.live, self.skipped = sha, [], []
        if not sha:
            return
        from ..research.backfill import warmup_plan
        root = self.rt.bundles.files_dir
        self.bot = _yaml(root / "control" / "bot.yaml")
        port = _yaml(root / "control" / "portfolio.yaml")
        self.archived = set(port.get("archived") or [])
        self.sizes = portfolio_sizes(port)
        self.safety = Safety.load(root / "control" / "safety.yaml")
        self.sizing = Sizing.load(root / "control" / "sizing.yaml")
        active = active_symbols(root)
        versions = {}
        for p in sorted((root / "strategies").glob("*/v*.tsf.yaml")):
            rel = p.relative_to(root).as_posix()
            try:
                doc = load_doc(p)
            except (OSError, SpecError) as e:
                self.skipped.append(f"{rel}: {e}")
                continue
            if doc.get("python"):
                self.skipped.append(f"{rel}: has a python: block (not run on the Trader)")
                continue
            meta = doc.get("meta") or {}
            versions[f"{meta.get('id')}@v{meta.get('version')}"] = file_sha(p.read_text(encoding="utf-8"))
            for sym, tf in doc_tracks(doc):
                if active is not None and sym not in active:
                    continue
                try:
                    _, digits, point, pip = synthetic.units(sym)
                    t = Track(doc, sym, tf, point=point, pip=pip, digits=digits)
                    need = {k: v for k, v in warmup_plan(doc, sym, tf).items() if k in TF_MINUTES}
                    orders = entry_orders(track_doc(doc, sym, tf), t)
                except (SpecError, ValueError, KeyError, TypeError) as e:
                    self.skipped.append(f"{rel} {sym}@{tf}: {e}")
                    continue
                self.live.append(Live(f"{t.id}|{sym}@{tf}", t.id, sym, tf, t, need, orders))
        self.rt._event("TRADING_LOADED", sha256=sha, tracks=len(self.live), versions=versions, skipped=self.skipped[:20])

    # ---------------- the clock ----------------
    @staticmethod
    def due(x: Live, minute: int) -> bool:
        """Did `x`'s bar close when this minute began? (the minute before it and this one fall in different bars)"""
        day = trading_day(x.symbol) if x.tf in ("H4", "D1") else None
        return bucket(minute - 60, x.tf, day) != bucket(minute, x.tf, day)

    def note_gap(self, start: float, end: float) -> None:
        """The Trader was asleep or cut off: entries wait for the next reconciling poll; closes in the gap are OFFLINE_."""
        self.gaps = [g for g in self.gaps if g[1] > end - 7 * 86400] + [(start, end)]
        self.store.set("gaps", json.dumps(self.gaps))             # a restart must not forget them (a stop hit asleep)
        self.gap_until = math.inf

    def reconciled(self) -> None:
        self.gap_until = 0.0

    async def step(self, now: float | None = None) -> None:
        now = now or time.time()
        minute = int(now // 60) * 60
        if self.last_minute is None:
            self.last_minute = minute                   # start on the next whole minute
            return
        if minute <= self.last_minute or now - minute < SETTLE_S:
            return
        missed = (minute - self.last_minute) // 60 - 1
        self.last_minute = minute
        self.load()
        b = self.rt.broker
        if b is None:
            return
        if self._orphans_for != self.sha:                 # a bundle without a track: its waiting entries go (they
            await self._cancel_orphans()                  # would wait for the broker's expiry, aged by nobody)
        if self._archived_for != self.sha:                # an archived family (tradelab archive): its positions close
            await self._close_archived(minute)
        if not self.live:
            return
        if missed > 0:
            self.rt._event("NOT_EVALUATED", start=iso(minute - 60 * (missed + 1)), end=iso(minute - 60), minutes=missed,
                           reason="the Trader's loop didn't run (asleep, busy or disconnected)")
        if self.feed is None or self._feed_broker is not b:
            self.feed, self._feed_broker = LiveBars(b), b
        due = [x for x in self.live if self.due(x, minute)]
        if not due:
            return
        positions = {p.position_id: p for p in await b.positions()}
        self.rt.account = await b.account()             # the safety limits read equity as of now, not the last poll
        at = datetime.fromtimestamp(minute, UTC)        # (a stop hit since then is a loss already: TB-1 #3)
        self._quotes = {}
        for x in due:
            try:
                try:
                    await self._bar_close(x, at, positions)
                except BrokerError as e:
                    if e.code != RATE_LIMITED:
                        raise
                    await asyncio.sleep(RATE_PAUSE_S)              # the broker asked us to slow down: once more
                    await self._bar_close(x, at, positions)
            except BrokerError as e:
                if e.code in ("DISCONNECTED", "CONNECT_FAILED"):
                    raise                               # the connection, not the track: the runtime reconnects
                self._say(f"err:{x.key}:{e.code}", "TRACK_ERROR", key=x.key, error=str(e)[:300])
            except Exception as e:                      # one bad track must not stop the others
                log.exception("track %s", x.key)
                self._say(f"err:{x.key}:{type(e).__name__}", "TRACK_ERROR", key=x.key, error=f"{type(e).__name__}: {e}"[:300])

    def _say(self, once: str, code: str, **data) -> None:
        """An event once per distinct problem (not every minute)."""
        if once not in self._said:
            self._said.add(once)
            self.rt._event(code, **data)

    # ---------------- one bar close ----------------
    async def _bar_close(self, x: Live, at: datetime, positions: dict) -> None:
        b = self.rt.broker
        data = {tf: BarSeries.from_bars(await self.feed.get(x.symbol, tf, n, at), tf) for tf, n in x.need.items()}
        main = data[x.tf]
        if not len(main) or main.close_time[-1] != at.timestamp():
            return                                       # no bar closed now: the market is shut
        quote = await self._quote(x.symbol)
        main.spread[-1] = quote.spread                   # spread filters read the current spread
        try:
            x.track.prepare(data)
        except InsufficientData as e:
            self._say(f"data:{x.key}", "NOT_EVALUATED", key=x.key, reason=str(e))
            return
        i = len(main) - 1
        tracked = self.store.tracked()
        mine = {pid: m for pid, m in tracked.items() if m["key"] == x.key and pid in positions}
        for pid, m in mine.items():
            await self._manage(x, i, pid, positions[pid], m)
        await self._age_pending(x, at)
        open_now = [m for m in self.store.tracked().values() if m["key"] == x.key and not m.get("closing")]
        net = sum(SIGN[m["side"]] for m in open_now)
        st = {"position": (net > 0) - (net < 0), "trades_today": self._today(x, i)}
        for d in x.track.entry(i, st):
            row = {"key": x.key, "strategy": x.strategy, "symbol": x.symbol, "tf": x.tf, "bar_time": iso(d.time),
                   "side": d.side, "stages": d.stages, "context": d.context}
            if d.outcome != "signal":
                self.store.add("decision", {**row, "outcome": d.code})
                continue
            s = d.signal
            code, extra = await self._open(x, s, i, quote)
            row.update(outcome=code, entry=s.entry, sl=s.sl, tp=s.tp, reason=s.reason, **extra)
            self.store.add("decision", row, ref=extra.get("position_id"))

    def _today(self, x: Live, i: int, add: int = 0) -> int:
        return self._count_day(x.key, int(x.track.local.day[i]), add)

    def _count_day(self, key: str, day: int, add: int = 0) -> int:
        k = f"today:{key}"
        d, n = (self.store.get(k) or "0:0").split(":")
        n = int(n) if int(d) == day else 0
        if add:
            self.store.set(k, f"{day}:{n + add}")
        return n + add

    # ---------------- opening ----------------
    async def _open(self, x: Live, s, i: int, quote) -> tuple[str, dict]:
        b, rt = self.rt.broker, self.rt
        ok, why = rt.can_open()
        if not ok:
            return "NOT_TRADING", {"why": why}
        acc = rt.account
        if acc is None:
            return "NO_ACCOUNT", {}
        mode = self.bot.get("mode", "demo")
        if not acc.is_demo and not (mode == "live" and os.environ.get("ALLOW_LIVE", "").strip().lower() == "true"):
            rt.set_mode("standby", "the account is LIVE, but live trading isn't unlocked (mode: live + ALLOW_LIVE=true)", by="self")
            return "LIVE_LOCKED", {}
        if time.time() < self.gap_until:
            return "GAP_RECOVERY", {}
        stale = int((self.bot.get("system") or {}).get("stale_signal_bars", 1))
        age = time.time() - s.time
        if age > stale * TF_MINUTES[x.tf] * 60 + SETTLE_S + 30:
            return "STALE", {"age_s": round(age)}
        risk_cfg = self.bot.get("risk") or {}
        atr = float(x.track.env.series["atr"][i]) if "atr" in x.track.env.series else math.nan
        msa = risk_cfg.get("max_spread_atr")
        if msa and atr == atr and quote.spread > float(msa) * atr:
            return "SPREAD", {"spread": quote.spread, "atr": atr}
        sgn = SIGN[s.side]
        spec, price = x.orders.get(s.side), None
        if spec:                                          # a stop or limit entry (I-010): the backtester's rules
            price = order_price(x.track, spec, i)
            if price is None:
                return "NO_PRICE", {}
            await self._replace_pending(x.key, s.side)    # a new signal replaces the side's waiting order
            if reached(s.side, spec["type"], price, quote.bid, quote.ask):
                spec = None                               # already there: the backtester fills at the next open; here at market
        timing = {}
        if not spec:                                      # a market order: its slippage is measured from a quote taken
            q0 = quote                                    # now, not the bar close's (A-25: the open moves in seconds)
            quote = await self._fresh_quote(x.symbol, quote)
            side_px = (lambda q: q.ask) if sgn > 0 else (lambda q: q.bid)
            timing = {"quote_age_s": round(time.time() - quote.time.timestamp(), 2),
                      "drift": sgn * (side_px(quote) - side_px(q0))}   # what the delay since the bar close cost
        entry = price if spec else (quote.ask if sgn > 0 else quote.bid)
        if not sgn * (entry - s.sl) > 0:
            return "SL_PASSED", {"price": entry}
        if s.tp is not None and not sgn * (s.tp - entry) > 0:
            return "TP_PASSED", {"price": entry}
        info = await b.symbol(x.symbol)
        to_acc = await self._to_account(x.symbol)
        if to_acc is None:
            return "NO_CONVERSION", {"currency": quote_currency(x.symbol)}
        equity = acc.equity if acc.equity is not None else acc.balance
        per = float(risk_cfg.get("per_trade", 100))
        risk_money = equity * per / 100 if risk_cfg.get("mode") == "percent" else per
        risk_money *= self.sizing.weight(x.strategy.split("@")[0])   # equal-swing sizing (control/sizing.yaml), 1.0 while off
        cap = risk_money * 1.5           # a share below never makes the minimum lot refused where a normal trade takes it
        risk_money *= self.sizes.get(x.strategy.split("@")[0], 1.0)  # the portfolio line's size: (small-sample route)
        sl, tp = info.round_price(s.sl), (info.round_price(s.tp) if s.tp is not None else None)
        sz = size(risk_money, entry, sl, info, to_acc, max_risk=cap)
        if sz.code:
            return sz.code, {"risk": round(sz.risk, 2)}
        book = self._book(equity)
        if lim := check(self.safety, book, sz.risk, sz.lots):
            if lim == "KILL_DRAWDOWN":
                rt.set_mode("standby", f"kill switch: equity {equity:,.0f} is {self.safety.kill_drawdown_pct}% below "
                            f"its peak {book.peak_equity:,.0f}", by="self")
            return lim, {"lots": sz.lots, "risk": round(sz.risk, 2)}
        if mode == "paper":
            self._today(x, i, add=1)
            return "PAPER", {"lots": sz.lots, "risk": round(sz.risk, 2)}
        from ..node.runtime import label_for
        cid = hashlib.sha1(f"{rt.s.node}|{x.key}|{s.time}|{s.side}".encode()).hexdigest()[:20]
        if self.store.seen(f"signal:{cid}"):
            return "DUPLICATE", {}
        if spec:
            return await self._place_pending(x, s, i, spec, info.round_price(price), sz, sl, tp, info, to_acc, quote, cid)
        req = OrderRequest(x.symbol, SIDE[s.side], sz.lots, sl=sl, tp=tp, label=label_for(rt.s.node, x.key),
                           comment=x.strategy, client_id=cid)
        res = await b.place(req)
        slip = sgn * (res.price - entry) if res.price is not None else None
        self.store.add("order", {"key": x.key, "symbol": x.symbol, "side": s.side, "lots": sz.lots, "sl": sl, "tp": tp,
                                 "client_id": cid, "ok": res.ok, "code": res.code, "message": res.message[:300],
                                 "latency_ms": res.latency_ms, "bid": quote.bid, "ask": quote.ask, "price": res.price,
                                 "slippage": slip, **timing}, ref=res.position_id)
        if not res.ok:
            return f"ORDER_{res.code or 'FAILED'}", {"message": res.message[:200]}
        fill = res.price if res.price is not None else entry
        risk_fill = sz.lots * abs(fill - sl) * info.lot_size * to_acc
        m = {"key": x.key, "strategy": x.strategy, "symbol": x.symbol, "tf": x.tf, "side": s.side, "lots": sz.lots,
             "entry": fill, "signal_entry": s.entry, "sl": res.sl if res.sl is not None else sl,
             "tp": res.tp if res.tp is not None else tp, "initial_sl": sl, "initial_tp": tp, "risk_money": risk_fill,
             "planned_risk": sz.risk, "spread": quote.spread, "slippage": slip, "open_bar": s.time, "last_bar": s.time,
             "opened_at": iso(time.time()), "be_done": False, "sl_reason": "SL", "reason": s.reason,
             "context": s.context, "lot_size": info.lot_size, "to_account": to_acc}
        self.store.track_put(res.position_id, m)
        self.store.add("open", {"position_id": res.position_id, **m}, ref=res.position_id)
        self._today(x, i, add=1)
        if res.code == "STOPS_MISSING":
            await self._fix_stops(res.position_id, m)
        return "OPENED", {"position_id": res.position_id, "lots": sz.lots, "risk": round(risk_fill, 2)}

    # ---------------- stop and limit entries (I-010, T-34) ----------------
    def pending(self) -> dict[str, dict]:
        """The stop and limit entries waiting at the broker: order_id -> what becomes the tracked position."""
        return json.loads(self.store.get("pending_orders") or "{}")

    def _pending_set(self, d: dict) -> None:
        self.store.set("pending_orders", json.dumps(d))

    async def _place_pending(self, x: Live, s, i: int, spec: dict, price: float, sz, sl, tp, info, to_acc, quote,
                             cid: str) -> tuple[str, dict]:
        """Place the entry at its price with the stop and target attached. It waits `expire_bars` bars (counted at
        each bar close, like the backtester); the broker's own expiry, a bar later, is the safety net."""
        from ..node.runtime import label_for
        b = self.rt.broker
        bars = int(spec["expire_bars"])
        expires = datetime.fromtimestamp(s.time + (bars + 1) * TF_MINUTES[x.tf] * 60, UTC)
        req = OrderRequest(x.symbol, SIDE[s.side], sz.lots, kind=spec["type"], price=price, sl=sl, tp=tp,
                           label=label_for(self.rt.s.node, x.key), comment=x.strategy, expires=expires, client_id=cid)
        res = await b.place(req)
        self.store.add("order", {"key": x.key, "symbol": x.symbol, "side": s.side, "lots": sz.lots, "sl": sl, "tp": tp,
                                 "type": spec["type"], "price": price, "expire_bars": bars, "client_id": cid,
                                 "ok": res.ok, "code": res.code, "message": res.message[:300], "order_id": res.order_id,
                                 "latency_ms": res.latency_ms, "bid": quote.bid, "ask": quote.ask})
        if not res.ok:
            return f"ORDER_{res.code or 'FAILED'}", {"message": res.message[:200]}
        d = self.pending()
        d[str(res.order_id)] = {
            "key": x.key, "strategy": x.strategy, "symbol": x.symbol, "tf": x.tf, "side": s.side, "type": spec["type"],
            "price": price, "lots": sz.lots, "sl": sl, "tp": tp, "left": bars, "signal_entry": s.entry,
            "planned_risk": sz.risk, "spread": quote.spread, "open_bar": s.time, "day": int(x.track.local.day[i]),
            "placed_at": time.time(), "reason": s.reason, "context": s.context, "lot_size": info.lot_size,
            "to_account": to_acc}
        self._pending_set(d)
        return "PENDING", {"order_id": res.order_id, "type": spec["type"], "price": price, "lots": sz.lots,
                           "risk": round(sz.risk, 2)}

    async def _cancel_pending(self, oid: str, m: dict, why: str) -> bool:
        """Cancel one waiting entry. False when the broker no longer has it (filled or gone: the poll decides)."""
        res = await self.rt.broker.cancel_order(oid)
        if not res.ok:
            return False
        d = self.pending()
        d.pop(oid, None)
        self._pending_set(d)
        self.store.add("decision", {"key": m["key"], "strategy": m["strategy"], "symbol": m["symbol"], "tf": m["tf"],
                                    "bar_time": iso(float(m["open_bar"])), "side": m["side"], "outcome": why,
                                    "order_id": oid, "type": m["type"], "price": m["price"]})
        return True

    async def _cancel_orphans(self) -> None:
        """Waiting entries of tracks the current bundle no longer has (a family removed or paused): CANCELLED."""
        keys = {x.key for x in self.live}
        done = True
        for oid, m in self.pending().items():
            if m["key"] not in keys and not await self._cancel_pending(oid, m, "CANCELLED"):
                done = False                              # filled or gone meanwhile: the poll decides; retry next time
        if done:
            self._orphans_for = self.sha

    async def _close_archived(self, minute: float) -> None:
        """Open positions of families the portfolio lists under `archived:` close now (reason ARCHIVED)."""
        done = True
        if self.archived:
            positions = {p.position_id for p in await self.rt.broker.positions()}
            for pid, m in self.store.tracked().items():
                if pid in positions and m["key"].split("@")[0] in self.archived and not m.get("closing"):
                    await self._close(pid, m, "ARCHIVED", minute)
                    done = done and m.get("closing") == "ARCHIVED"   # a refused close is tried again next minute
        if done:
            self._archived_for = self.sha

    async def _replace_pending(self, key: str, side: str) -> None:
        for oid, m in self.pending().items():
            if m["key"] == key and m["side"] == side:
                await self._cancel_pending(oid, m, "REPLACED")

    async def _age_pending(self, x: Live, at: datetime) -> None:
        """At each bar close after its signal bar an entry has one bar less; at none left it is cancelled (EXPIRED)."""
        d = self.pending()
        for oid, m in d.items():
            if m["key"] != x.key or at.timestamp() <= float(m["open_bar"]) or m.get("aged_to", 0) >= at.timestamp():
                continue
            m["left"], m["aged_to"] = int(m["left"]) - 1, at.timestamp()
            self._pending_set({**self.pending(), oid: m})
            if m["left"] <= 0:
                await self._cancel_pending(oid, m, "EXPIRED")

    async def sync_pending(self, orders: list, deals: list) -> int:
        """After each poll: an entry the broker no longer holds either filled (its deal names the order) and
        becomes a tracked position, or was cancelled or expired at the broker. Returns the number filled."""
        d = self.pending()
        if not d:
            return 0
        waiting = {str(o.order_id) for o in orders}
        filled = 0
        for oid, m in list(d.items()):
            if oid in waiting:
                continue
            fills = [x for x in deals if str(x.order_id) == oid and not x.closing]
            if not fills:                                 # not in this poll's window: ask from the order's start
                try:
                    more = await self.rt.broker.deals(datetime.fromtimestamp(float(m["placed_at"]) - 60, UTC))
                except BrokerError:
                    continue                              # try again on the next poll
                fills = [x for x in more if str(x.order_id) == oid and not x.closing]
            cur = self.pending()
            cur.pop(oid, None)
            self._pending_set(cur)
            if not fills:
                self.store.add("decision", {"key": m["key"], "strategy": m["strategy"], "symbol": m["symbol"],
                                            "tf": m["tf"], "bar_time": iso(float(m["open_bar"])), "side": m["side"],
                                            "outcome": "ORDER_GONE", "order_id": oid, "type": m["type"],
                                            "price": m["price"]})
                continue
            self._filled(oid, m, fills)
            filled += 1
        return filled

    def _filled(self, oid: str, m: dict, fills: list) -> None:
        lots = sum(f.lots for f in fills)
        fill = sum(f.price * f.lots for f in fills) / (lots or 1.0)
        at = min(f.time for f in fills).timestamp()
        pid = str(fills[0].position_id)
        sgn = SIGN[m["side"]]
        day = trading_day(m["symbol"]) if m["tf"] in ("H4", "D1") else None
        t = {"key": m["key"], "strategy": m["strategy"], "symbol": m["symbol"], "tf": m["tf"], "side": m["side"],
             "lots": lots, "entry": fill, "signal_entry": m["signal_entry"], "sl": m["sl"], "tp": m["tp"],
             "initial_sl": m["sl"], "initial_tp": m["tp"],
             "risk_money": lots * abs(fill - float(m["sl"])) * float(m["lot_size"]) * float(m["to_account"]),
             "planned_risk": m["planned_risk"], "spread": m["spread"], "slippage": sgn * (fill - float(m["price"])),
             "open_bar": m["open_bar"],                       # bars held count from the signal bar, as in the backtester
             "last_bar": float(bucket(int(at // 60) * 60, m["tf"], day)),   # managed from the bar it filled in
             "opened_at": iso(at), "be_done": False, "sl_reason": "SL", "reason": m["reason"], "context": m["context"],
             "lot_size": m["lot_size"], "to_account": m["to_account"], "order_id": oid, "order_type": m["type"],
             "order_price": m["price"]}
        self.store.track_put(pid, t)
        self.store.add("open", {"position_id": pid, **t}, ref=pid)
        self._count_day(m["key"], int(m["day"]), add=1)        # a trade of the signal's day, counted at the fill

    async def _fix_stops(self, pid: str, m: dict) -> None:
        """The broker holds no stop for a position we just opened: set it, or close the position. Never unprotected."""
        b = self.rt.broker
        res = await b.modify_position(pid, sl=m["initial_sl"], tp=m["initial_tp"])
        if res.ok:
            self.rt._event("STOPS_RESENT", position_id=pid, key=m["key"])
            return
        m["closing"] = "NO_STOPS"
        self.store.track_put(pid, m)
        closed = await b.close_position(pid)
        self.rt._event("STOPS_MISSING_CLOSED", position_id=pid, key=m["key"], error=res.message[:200], closed=closed.ok)

    async def _quote(self, symbol: str):
        if symbol not in self._quotes:
            self._quotes[symbol] = await self.rt.broker.quote(symbol)
        return self._quotes[symbol]

    async def _fresh_quote(self, symbol: str, quote):
        """The quote again when the bar close's one is over FRESH_QUOTE_S old (the old one if the broker fails)."""
        if time.time() - quote.time.timestamp() <= FRESH_QUOTE_S:
            return quote
        try:
            self._quotes[symbol] = await self.rt.broker.quote(symbol)
        except BrokerError as e:
            if e.code in ("DISCONNECTED", "CONNECT_FAILED"):
                raise
            return quote
        return self._quotes[symbol]

    async def _to_account(self, symbol: str) -> float | None:
        pair = conversion_pair(quote_currency(symbol))
        if pair is None:
            return 1.0
        name, invert = pair
        try:
            q = await self._quote(name)
        except BrokerError:
            return None
        mid = (q.bid + q.ask) / 2
        return 1 / mid if invert else mid

    def _book(self, equity: float) -> Book:
        day = datetime.now(UTC).strftime("%Y-%m-%d")
        peak = max(float(self.store.get("equity_peak") or 0), equity)
        self.store.set("equity_peak", peak)
        if self.store.get("day_start_date") != day:
            self.store.set("day_start_date", day)
            self.store.set("day_start_equity", equity)
        open_risk, n = 0.0, 0
        for m in self.store.tracked().values():
            n += 1
            if SIGN[m["side"]] * (float(m["sl"]) - float(m["entry"])) < 0:      # the stop is still on the loss side
                open_risk += float(m["risk_money"])
        for m in self.pending().values():                                      # a waiting entry may fill any minute
            n += 1
            open_risk += float(m["planned_risk"])
        return Book(equity, peak, float(self.store.get("day_start_equity") or equity), open_risk,
                    max(n, len(self.rt.positions)))

    # ---------------- managing ----------------
    async def _manage(self, x: Live, i: int, pid: str, bpos, m: dict) -> None:
        if m.get("closing"):
            return
        b = self.rt.broker
        ct = x.track.main.close_time
        start = int(np.searchsorted(ct, float(m["last_bar"]), side="right"))
        if start > i:
            return
        cur_sl = bpos.sl if bpos.sl is not None else float(m["sl"])
        cur_tp = bpos.tp if bpos.tp is not None else m.get("tp")
        ep = EnginePosition(m["side"], float(m["entry"]), cur_sl, cur_tp, float(m["initial_sl"]),
                            max(0, int(np.searchsorted(ct, float(m["open_bar"]), side="left"))), float(m["open_bar"]),
                            be_done=bool(m.get("be_done")))
        close, sl_why, tp_why = None, None, None
        for j in range(start, i + 1):                    # catch up every bar since the last one managed
            for a in x.track.manage(j, ep):
                if a.kind == "close":
                    close = (a.reason, float(ct[j]))
                elif a.kind == "set_sl":
                    ep.sl, sl_why = a.price, a.reason
                elif a.kind == "set_tp":
                    ep.tp, tp_why = a.price, a.reason
            if close:
                break
        m["last_bar"], m["be_done"] = float(ct[i]), ep.be_done
        if close:
            await self._close(pid, m, close[0], close[1])
            return
        if ep.sl != cur_sl or ep.tp != cur_tp:
            res = await b.modify_position(pid, sl=ep.sl if ep.sl != cur_sl else None, tp=ep.tp if ep.tp != cur_tp else None)
            self.store.add("manage", {"position_id": pid, "key": x.key, "action": "modify", "sl": ep.sl, "tp": ep.tp,
                                      "sl_reason": sl_why, "tp_reason": tp_why, "ok": res.ok, "code": res.code,
                                      "bar_time": iso(float(ct[i]))}, ref=pid)
            if res.ok:
                m["sl"], m["tp"] = ep.sl, ep.tp
                if sl_why:
                    m["sl_reason"] = sl_why
            elif res.code and "STOP" in res.code.upper():  # the market already passed the new stop: it would have hit
                await self._close(pid, m, "STOP_PASSED", float(ct[i]))
                return
        self.store.track_put(pid, m)

    async def _close(self, pid: str, m: dict, reason: str, bar_time: float) -> None:
        m["closing"] = reason
        self.store.track_put(pid, m)
        res = await self.rt.broker.close_position(pid)
        self.store.add("manage", {"position_id": pid, "key": m["key"], "action": "close", "reason": reason, "ok": res.ok,
                                  "code": res.code, "bar_time": iso(bar_time)}, ref=pid)
        if not res.ok and res.code != "POSITION_NOT_FOUND":
            m.pop("closing", None)                        # try again on the next bar
            self.store.track_put(pid, m)

    # ---------------- closed positions -> trades ----------------
    async def reconcile(self, positions: list) -> int:
        """Positions TradeLab opened that the broker no longer holds become one `trade` row each (R from the
        money result against the risk at the fill). Returns the number of trades written."""
        b = self.rt.broker
        live = {p.position_id for p in positions}
        n = 0
        for pid, m in self.store.tracked().items():
            if pid in live:
                continue
            try:
                deals = await b.deals_for_position(pid)
            except BrokerError as e:
                self._say(f"recon:{pid}", "RECONCILE_ERROR", position_id=pid, error=str(e)[:200])
                continue
            fig = close_figures(m, deals)
            if fig is None:
                continue                                  # not in the deal history yet: next poll
            exit_t = fig.pop("exit_t")
            reason = m.get("closing") or self._exit_reason(m, fig["exit"])
            if any(a <= exit_t <= z for a, z in self.gaps) and not m.get("closing"):
                reason = "OFFLINE_" + reason
            risk = float(m["risk_money"]) or math.nan
            self.store.add("trade", {
                "position_id": pid, "key": m["key"], "strategy": m["strategy"], "symbol": m["symbol"], "tf": m["tf"],
                "side": m["side"], "lots": m["lots"], "entry": m["entry"], "exit": fig["exit"], "initial_sl": m["initial_sl"],
                "initial_tp": m["initial_tp"], "sl": m["sl"], "tp": m.get("tp"), "open_time": iso(float(m["open_bar"])),
                "opened_at": m["opened_at"], "exit_time": fig["exit_time"], "pnl": fig["pnl"], "commission": fig["commission"],
                "swap": fig["swap"], "risk_money": round(risk, 2), "r": fig["r"], "price_r": fig["price_r"],
                "exit_reason": reason, "spread_entry": m.get("spread"), "slippage": m.get("slippage"),
                "reason": m.get("reason"), "context": m.get("context")}, ref=pid, time=fig["exit_time"])
            self.store.track_drop(pid)
            n += 1
        return n

    @staticmethod
    def _exit_reason(m: dict, px: float) -> str:
        risk = abs(float(m["entry"]) - float(m["initial_sl"])) or 1.0
        near = []
        if m.get("sl") is not None:
            near.append((abs(px - float(m["sl"])), m.get("sl_reason") or "SL"))
        if m.get("tp") is not None:
            near.append((abs(px - float(m["tp"])), "TP"))
        if near:
            d, why = min(near)
            if d <= NEAR_LEVEL * risk:
                return why if why in ("TP", "BE", "TRAIL") else "SL"
        return "MANUAL"

    def status(self) -> dict:
        return {"bundle": self.sha[:12] if self.sha else None, "tracks": len(self.live), "skipped": len(self.skipped),
                "open": len(self.store.tracked()), "pending": len(self.pending()), "gap_recovery": self.gap_until > time.time(),
                "last_bar_check": iso(self.last_minute) if self.last_minute else None}


def close_figures(m: dict, deals) -> dict | None:
    """A closed position's figures from its broker deals: the exit price (lot-weighted over the closing deals), the
    exit time (the last closing deal), P/L = profit + commission + swap of every deal, commission, swap, R against
    `risk_money` and price R against the initial stop. None while no closing deal is known. `m` needs side, entry,
    initial_sl and risk_money: the reconciler's tracked position, or a trade row (`trader repair-trades`, I-014)."""
    closing = [d for d in deals if d.closing]
    if not closing:
        return None
    lots = sum(d.lots for d in closing) or 1.0
    exit_px = sum(d.price * d.lots for d in closing) / lots
    exit_t = max(d.time for d in closing).timestamp()
    pnl = sum(d.profit + d.commission + d.swap for d in deals)
    risk = float(m.get("risk_money") or 0) or math.nan
    dist = abs(float(m["entry"]) - float(m["initial_sl"])) or math.nan
    return {"exit": exit_px, "exit_t": exit_t, "exit_time": iso(exit_t), "pnl": round(pnl, 2),
            "commission": round(sum(d.commission for d in deals), 2), "swap": round(sum(d.swap for d in deals), 2),
            "r": round(pnl / risk, 4) if risk == risk else None,
            "price_r": round(SIGN[m["side"]] * (exit_px - float(m["entry"])) / dist, 4) if dist == dist else None}


def portfolio_sizes(port: dict) -> dict[str, float]:
    """{family: size} of the portfolio lines with a `size:` in (0, 1] (owner, 2026-10-18: a strategy on the small-sample
    route trades at a share of the normal risk until it has enough trades); anything else is ignored, so a typo can
    never size a family up."""
    out = {}
    for fam, e in ((port or {}).get("families") or {}).items():
        v = e.get("size") if isinstance(e, dict) else None
        if isinstance(v, (int, float)) and not isinstance(v, bool) and 0 < v <= 1:
            out[str(fam)] = float(v)
    return out


def _yaml(p) -> dict:
    try:
        return yaml.safe_load(open(p, encoding="utf-8").read()) or {}
    except (OSError, yaml.YAMLError):
        return {}
