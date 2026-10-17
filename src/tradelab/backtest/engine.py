"""The backtester (README Phase 3): one strategy track over the Lab's M1 history, one month at a time.

    engine = BackfillEngine()
    state = engine.start(path, "EURUSD", "M15", start, end, warmup)       # warmup = {tf: [Bar]} before the period
    state = engine.run_month(state, {"M15": [...], "H1": [...], "M1": [...]})   # JSON in, JSON out, per month
    summary = engine.finish(state)                                          # {r, trades, pf, max_dd_r, sd_r, ...}

It implements the `Engine` protocol of research/backfill.py and runs the Trader's own strategy code
(strategy.engine.Track), acting on it the way the Trader does (execution/trading.py). On every bar:
  1. at the bar's OPEN: the closes and the entries decided at the previous close fill (a market order at the
     next price, never at the signal bar's close; a fill already beyond its stop or target is skipped and
     counted);
  2. inside the bar: the stops and targets (backtest/fills.py: bid bars, the cost model, M1 when the bar
     touches both, the stop first when one minute does);
  3. at the bar's CLOSE: `manage()` for every open position (close at the next open, or move SL/TP), then
     `entry()`; a signal becomes an order for the next bar's open.
R is measured from the fill to the first stop, net of spread, commission and slippage (execution/costs.py).
No loss limit, ever (owner, 2026-10-02): `risk.daily_loss_limit_r` and the safety limits are the Trader's live
safety; a backtest takes every trade the strategy would take, so it measures the raw edge and the worst days.
Every trade also carries its shadow outcomes, what management added or cost: static_bracket = the first SL
and TP untouched, held until one fills (none without a first TP: that would be buy-and-hold); no_manage = the same bracket with the strategy's own exits (time
exit, flatten, exit signal) but no stop or target moves. Both keep running after the real trade closes.
Every trade also says how far it went (T-69, the climb's hints; analyzer/segments.py measures live trades the same
way, on bid bars from the fill): `mfe_r` / `mae_r` = the best and the worst move from the fill to the exit, in R (on
the exit bar only the minutes up to the exit); `post_r` = the best move in the trade's direction after the exit,
from the exit price, for as long again as the trade was held (at least a minute): after a stop, did price come
back; after a target, how much further it ran; `risk` = the fill-to-first-stop distance in price (the trade's 1R:
the timing placebo puts a level stop's trades on one unit with it). A cell measured before them has none (its rows
are shorter).
With `context=True` (T-144, the climb's invented filters: evolver/features.py) every trade also keeps the values of
the file's `learn.context` at its signal bar, the engine's own numbers (`trade_context`, one dict a trade, in the
order of `trade_log`; None where a value was unknown); off, nothing changes.

The state keeps only the last N bars per timeframe (N from the warm-up plan) plus the bars not processed
yet: a main bar is processed once the month's M1 covers it, so a D1 bar opening on a month's last evening
waits for the next month. Positions, pending orders and the trade list live in the state as well, so a
month checkpoint gives exactly the result of one run.

Speed (2026-10-06, the same numbers: 44 real cells, 7,893 trades, every field compared with the old loop): a bar
with no position, pending order or shadow skips the fills and exits (nothing can happen in it); every bar's M1
range comes from one searchsorted a month; the bars are read as plain floats; the hourly spread factors are
computed for all rows at once (extra.spread_factors); entry() is asked only where it can decide (Track.may_enter).
A month works on float64 arrays; the state keeps JSON lists of only what it carries on (the trimmed tails and the
waiting bars' minutes), so no month converts its ~30k M1 minutes to lists and back.
"""
from __future__ import annotations

import math
import statistics
from datetime import datetime, timezone
from pathlib import Path

import numpy as np

from ..broker.base import Bar
from ..execution.costs import Costs, costs_for
from ..strategy import synthetic
from ..strategy.engine import InsufficientData, Position, Track
from ..strategy.orders import entry_orders, order_price
from ..strategy.series import BarSeries, split_key
from ..strategy.spec import load, track_doc
from ..symbols import trading_day
from .extra import NONE, Extra, carry, extra_for, spread_factors
from .fills import SIGN, entry_fill, first_exit, market_exit, passed, passive_fill, pending_fill, r_multiple

UTC = timezone.utc
STATE_VERSION = 1
COSTS_V = 3                                     # 3 (T-75): spread by session per symbol, slippage by order type;
                                                # 2 (T-10): swaps, spread by hour, stop/limit entries; 1 before
TRADE_FIELDS = ["open", "exit", "side", "r", "exit_reason", "static_bracket_r", "no_manage_r", "mfe_r", "mae_r", "post_r",
                "risk"]
SB, NM = 5, 6                                   # the shadow columns of a trade row
MFE, MAE, POST = 7, 8, 9                        # T-69: how far the trade went, and how far price went after it
RISK = 10                                       # the fill-to-first-stop distance in price: the trade's 1R
TWIN_FIELDS = ["fill", "signal"]                # only with `twin` (analyzer/twin.py, T-155): the fill price, the signal bar
STRATEGY_EXITS = {"FLATTEN", "TIME", "SIGNAL", "REVERSE", "END"}     # closes at market, not a stop or a target


def _iso(t: float) -> str:
    return datetime.fromtimestamp(t, UTC).isoformat(timespec="seconds")


def _rows(bars) -> list[list[float]]:
    if bars is None:
        return []
    if isinstance(bars, np.ndarray):                    # BarCache.load_rows: already rows, converted in C
        return bars.tolist()
    return [[b.time.timestamp(), b.open, b.high, b.low, b.close, b.volume] if isinstance(b, Bar) else list(map(float, b))
            for b in bars]


def _arr(bars) -> np.ndarray:
    """Bars as an (n, 6) float64 array: BarCache.load_rows' arrays as they are, Bars or rows converted."""
    if isinstance(bars, np.ndarray):
        return bars.astype(np.float64, copy=False).reshape(-1, 6)
    return np.asarray(_rows(bars), dtype=np.float64).reshape(-1, 6)


class BackfillEngine:
    costs_v = COSTS_V                               # the backfill re-runs cells measured under an older one

    def __init__(self, costs: dict[str, Costs] | None = None, root: Path | None = None,
                 extra: dict[str, Extra] | None = None):
        self.costs_override = costs or {}
        self.extra_override = extra or {}
        self.root = root
        self.twin = False                           # each trade row also carries TWIN_FIELDS (the demo's twin check)
        self._tracks: dict[tuple, Track] = {}
        self._prices: dict[tuple, dict] = {}

    # ---------------- the protocol ----------------
    def start(self, strategy_path: Path, symbol: str, tf: str, start: datetime, end: datetime,
              warmup: dict[str, list], context: bool = False) -> dict:
        from ..research.backfill import warmup_plan
        doc = load(strategy_path)
        track = self._track(str(strategy_path), symbol, tf, doc)          # compiles: a bad file fails the cell now
        d = track_doc(doc, symbol, tf)
        orders = self._orders(str(strategy_path), symbol, tf, track, d)
        c = self._costs(symbol)
        keep = {x: int(n) for x, n in warmup_plan(doc, symbol, tf).items()}
        keep = {x: n for x, n in keep.items() if x in set(track.needed_tfs() + track.needed_others()) | {tf}}
        bars = {x: _rows(warmup.get(x)) for x in keep}
        return {"v": STATE_VERSION, "path": str(strategy_path), "symbol": symbol, "tf": tf,
                "start": start.timestamp(), "end": end.timestamp(),
                "costs": {"spread": c.spread, "commission": c.commission, "slippage": c.slippage,
                          "market_slip": c.market_slip},
                "extra": self._extra(symbol).as_state(), "day": list(trading_day(symbol, self.root)), "orders": orders,
                "keep": keep, "bars": bars, "seen": len(bars[tf]), "m1": [], "done": start.timestamp(), "last": None,
                "positions": [], "pending": [], "shadows": [], "post": [], "today": [None, 0], "trades": [],
                "counts": {"skipped": {}, "exits": {}, "both_in_bar": 0, "stop_first": 0, "not_evaluated_bars": 0,
                           "signals": 0, "swap_r": 0.0},
                **({"context": sorted(track.learn), "trade_ctx": []} if context else {})}

    def run_month(self, state: dict, bars: dict[str, list]) -> dict:
        s = state
        tf = s["tf"]
        c = Costs(s["symbol"], **s["costs"])
        # the month works on arrays; the state keeps lists (JSON) of only what it carries to the next month (the
        # trimmed tails below): 2026-10-06, the same values (a list <-> float64 array round trip is exact)
        arrs = {}
        for x in s["keep"]:                                        # append the new bars to each tail
            old = np.asarray(s["bars"][x], dtype=np.float64).reshape(-1, 6)
            last = old[-1, 0] if len(old) else -math.inf
            add = _arr(bars.get(x))
            add = add[add[:, 0] > last]
            arrs[x] = np.concatenate([old, add]) if len(add) else old
            if x == tf:
                s["seen"] += len(add)
        prev = np.asarray(s["m1"], dtype=np.float64).reshape(-1, 4)
        if "M1" in bars:
            new_m1 = _arr(bars.get("M1"))
            last = prev[-1, 0] if len(prev) else -math.inf
            add = new_m1[new_m1[:, 0] > last][:, :4]
            m1 = np.concatenate([prev, add]) if len(add) else prev
            limit = float(new_m1[-1, 0]) + 60 if len(new_m1) else s["done"]   # only bars this month's M1 covers
        else:
            m1 = prev
            limit = math.inf

        track = self._track(s["path"], s["symbol"], tf)
        e = Extra.from_state(s.get("extra"))
        data = {x: _series(split_key(x)[1], rows, None if split_key(x)[0] else _spreads(rows, c.spread, e))
                for x, rows in arrs.items()}                       # another symbol's bars ("XAGUSD:H1"): no spread
        main = data[tf]
        try:
            if any(len(v) == 0 for x, v in data.items() if not split_key(x)[0]):   # before the symbol's first bar (BTC, XTI 10Y)
                raise InsufficientData("no bars yet")
            track.prepare(data)
            ready = True
        except InsufficientData:
            ready = False
        ct = main.close_time
        base = s["seen"] - len(main)                               # the global index of main[0]
        mt = m1[:, 0]
        # every bar's M1 range at once, and the bars as plain floats (2026-10-06: the same numbers, ~2x faster)
        lo_i = np.searchsorted(mt, main.time, "left").tolist()
        hi_i = np.searchsorted(mt, ct, "left").tolist()
        t0s, t1s, opens, highs, lows, closes = (main.time.tolist(), ct.tolist(), main.open.tolist(),
                                                main.high.tolist(), main.low.tolist(), main.close.tolist())
        spreads = main.spread.tolist() if e.hour_factors else None    # _series: c.spread x the hour's factor
        days = track.local.day.tolist() if ready else None
        for j in range(len(main)):
            t1 = t1s[j]
            if t1 <= s["done"] or t1 > limit:
                continue
            if s["positions"] or s["pending"] or s["shadows"] or s.get("post"):    # something can fill or exit
                t0 = t0s[j]
                a, b = lo_i[j], hi_i[j]
                minutes = (m1[a:b, 0], m1[a:b, 1], m1[a:b, 2], m1[a:b, 3]) if b > a else None
                bar = (t0, opens[j], highs[j], lows[j])
                cb = Costs(c.symbol, spreads[j], c.commission, c.slippage, c.market_slip) if spreads is not None else c
                self._at_open(s, bar, cb)
                self._inside(s, bar, minutes, cb)
            if ready:
                self._at_close(s, track, j, base + j, days[j], track.may_enter(j),   # in session and warm
                               (closes[j], spreads[j] if spreads is not None else c.spread))
            else:
                s["counts"]["not_evaluated_bars"] += 1
            s["done"], s["last"] = t1, [t1, closes[j]]

        # trim: the last N bars per timeframe, plus the main bars not processed yet and their M1 minutes
        waiting = int(np.sum(ct > s["done"]))
        for x, n in s["keep"].items():
            s["bars"][x] = arrs[x][-(n + (waiting if x == tf else 0)):].tolist()
        first = float(main.time[len(main) - waiting]) if waiting else math.inf
        s["m1"] = m1[m1[:, 0] >= first].tolist()
        return s

    def finish(self, state: dict) -> dict:
        s = state
        c = Costs(s["symbol"], **s["costs"])
        if s["last"]:
            t, px = s["last"]
            for p in list(s["positions"]):                         # the period ends: close at the last close
                self._close(s, p, t, market_exit(p["side"], px, c), "END", c)
            for sh in s["shadows"]:
                self._resolve(s, sh, market_exit(sh["side"], px, c), c, t)
        for q in s.get("post") or []:                              # the period ended before their time was up
            _settle(s, q)
        s["post"] = []
        open_static = sum(1 for sh in s["shadows"] if sh["col"] == SB)
        rs = [t[3] for t in s["trades"]]
        n = len(rs)
        wins, losses = sum(x for x in rs if x > 0), -sum(x for x in rs if x < 0)
        cum = peak = dd = 0.0
        for x in rs:
            cum += x
            peak = max(peak, cum)
            dd = max(dd, peak - cum)
        cnt = s["counts"]
        sb = [t[SB] for t in s["trades"] if t[SB] is not None]
        nm = [t[NM] for t in s["trades"] if t[NM] is not None]
        return {"r": round(sum(rs), 4), "trades": n,
                "pf": round(wins / losses, 3) if losses > 0 else None,
                "max_dd_r": round(dd, 4),
                "sd_r": round(statistics.stdev(rs), 4) if n >= 2 else None,
                "mean_r": round(sum(rs) / n, 4) if n else None,
                "win_rate": round(sum(1 for x in rs if x > 0) / n, 4) if n else None,
                "trades_r": rs,
                "exits": dict(sorted(cnt["exits"].items())),
                "skipped": sum(cnt["skipped"].values()), "skipped_why": cnt["skipped"],
                "unfilled": sum(1 for q in s["pending"] if q.get("type", "market") == "market"),
                "both_in_bar": cnt["both_in_bar"], "stop_first": cnt["stop_first"],
                "signals": cnt["signals"], "not_evaluated_bars": cnt["not_evaluated_bars"],
                "shadow": {"static_bracket_r": round(sum(sb), 4), "no_manage_r": round(sum(nm), 4),
                           "static_open_at_end": open_static,
                           "static_no_tp": sum(1 for t in s["trades"] if t[SB] is None)},
                "costs": s["costs"], "costs_v": COSTS_V, "extra": s.get("extra"),
                "swap_r": round(cnt.get("swap_r", 0.0), 4),
                "cost_r": round(cnt.get("cost_r", 0.0) / n, 4) if n else None,   # round trip per trade, in R (T-22)
                "pending_unfilled": sum(1 for q in s["pending"] if q.get("type", "market") != "market"),
                **({"passive": dict(cnt["passive"])} if "passive" in cnt else {}),
                "trade_fields": TRADE_FIELDS + (TWIN_FIELDS if self.twin else []), "trade_log": s["trades"],
                **({"trade_context": s["trade_ctx"]} if "trade_ctx" in s else {})}

    # ---------------- one bar ----------------
    def _at_open(self, s: dict, bar, c: Costs) -> None:
        t0, o = bar[0], bar[1]
        for p in [p for p in s["positions"] if p["closing"]]:       # closes decided at the last close
            _reach(p, o, o)
            self._close(s, p, t0, market_exit(p["side"], o, c), p["closing"], c, after=t0 - 1)
        for sh in [sh for sh in s["shadows"] if sh.get("closing")]:
            self._resolve(s, sh, market_exit(sh["side"], o, c), c, t0)
            s["shadows"].remove(sh)
        pending, s["pending"] = s["pending"], []
        for q in pending:
            if q.get("type", "market") != "market":                  # a stop or limit entry: waits for its price
                s["pending"].append(q)
                continue
            why = passed(q["side"], o, q["sl"], q["tp"], c)
            if why:
                self._skip(s, why)
                continue
            self._open(s, q, entry_fill(q["side"], o, c), t0)

    def _open(self, s: dict, q: dict, fill: float, t: float) -> dict:
        p = {"side": q["side"], "fill": fill, "risk": abs(fill - q["sl"]), "sl": q["sl"], "tp": q["tp"],
             "initial_sl": q["sl"], "initial_tp": q["tp"], "open_t": t, "signal_t": q["t"], "open_g": q["g"],
             "be_done": False, "sl_reason": "SL", "closing": None, "sb": None, "nm": None,
             **({"ctx": q.get("ctx") or {}} if "trade_ctx" in s else {})}
        s["positions"].append(p)
        day, n = s["today"]
        s["today"] = [q["day"], n + 1 if day == q["day"] else 1]
        return p

    def _skip(self, s: dict, why: str) -> None:
        s["counts"]["skipped"][why] = s["counts"]["skipped"].get(why, 0) + 1

    def _pending_entries(self, s: dict, bar, minutes, c: Costs) -> None:
        """Stop and limit entries: a fill at the open (gapped through) or inside the bar (the first M1 minute that
        reaches the price), then the new position's bracket on the rest of the bar, the fill minute included (the
        stop first when that minute touches both: the order inside it is unknown)."""
        keep = []
        for q in s["pending"]:
            if q.get("type", "market") == "market":
                keep.append(q)
                continue
            passive = q.get("passive")
            got = (passive_fill(q["side"], q["price"], bar, minutes, c) if passive else
                   pending_fill(q["side"], q["type"], q["price"], bar, minutes, c))
            if got is None:
                q["left"] -= 1
                if q["left"] > 0:
                    keep.append(q)
                elif passive and q.get("then") == "market":         # the wait is over: a market order at the next open
                    q["type"] = "market"
                    _tally(s, "to_market")
                    keep.append(q)
                elif passive:
                    _tally(s, "missed")
                    self._skip(s, "MISSED")
                else:
                    self._skip(s, "EXPIRED")
                continue
            t, fill, k = got
            bid = fill - c.spread if q["side"] == "long" else fill
            why = passed(q["side"], bid, q["sl"], q["tp"], c)
            if why:
                self._skip(s, why)
                continue
            if passive:
                _tally(s, "filled")
            p = self._open(s, q, fill, t)
            rest = tuple(x[k:] for x in minutes) if minutes is not None and len(minutes[0]) else None
            if rest is None:
                sub = (t, bar[1], bar[2], bar[3])
            else:
                sub = (t, float(rest[1][0]), float(rest[2].max()), float(rest[3].min()))
            self._bracket(s, p, sub, rest, c)
        s["pending"] = keep

    def _inside(self, s: dict, bar, minutes, c: Costs) -> None:
        if s.get("post"):
            _after(s, bar, minutes)
        for p in list(s["positions"]):
            self._bracket(s, p, bar, minutes, c)
        for sh in list(s["shadows"]):                               # first brackets still running after their trade
            x = first_exit(sh["side"], sh["sl"], sh["tp"], bar, minutes, c)
            if x is not None:
                self._resolve(s, sh, x.price, c, x.time)
                s["shadows"].remove(sh)
        self._pending_entries(s, bar, minutes, c)

    def _bracket(self, s: dict, p: dict, bar, minutes, c: Costs) -> None:
        e = first_exit(p["side"], p["sl"], p["tp"], bar, minutes, c)
        if p["sb"] is None or p["nm"] is None:                      # the first bracket, untouched
            x = first_exit(p["side"], p["initial_sl"], p["initial_tp"], bar, minutes, c)
            if x is not None:
                r = round(self._r(s, p, x.price, x.time, c), 4)
                p["sb"] = r if p["sb"] is None and p["initial_tp"] is not None else p["sb"]
                p["nm"] = r if p["nm"] is None else p["nm"]
        if e is None:
            _reach(p, bar[2], bar[3])
            return
        if minutes is not None and len(minutes[0]):              # the minutes up to the exit, the exit's included
            k = int(np.searchsorted(minutes[0], e.time, "right"))
            if k:
                _reach(p, float(minutes[2][:k].max()), float(minutes[3][:k].min()))
        else:
            _reach(p, bar[2], bar[3])
        if e.settled == "m1":
            s["counts"]["both_in_bar"] += 1
        elif e.settled == "stop_first":
            s["counts"]["both_in_bar"] += 1
            s["counts"]["stop_first"] += 1
        why = "TP" if e.kind == "tp" else (p["sl_reason"] if p["sl_reason"] in ("BE", "TRAIL") else "SL")
        self._close(s, p, e.time, e.price, why, c, after=e.time)
        if s["post"] and minutes is not None and len(minutes[0]):    # the rest of this bar, after the exit
            _after(s, bar, minutes, only=s["post"][-1])

    def _at_close(self, s: dict, track: Track, j: int, g: int, day: int | None = None, may: bool = True,
                  px: tuple[float, float] | None = None) -> None:
        """`px` = the bar's (bid close, spread): a limit at the signal price starts from it."""
        base = g - j
        for p in s["positions"]:
            if p["closing"]:
                continue
            ep = Position(p["side"], p["fill"], p["sl"], p["tp"], p["initial_sl"], p["open_g"] - base, p["signal_t"],
                          be_done=p["be_done"])
            for a in track.manage(j, ep):
                if a.kind == "close":
                    p["closing"] = a.reason
                    break
                if a.kind == "set_sl":
                    p["sl"], p["sl_reason"] = float(a.price), a.reason
                elif a.kind == "set_tp":
                    p["tp"] = float(a.price)
            p["be_done"] = bool(ep.be_done)
        for sh in s["shadows"]:                                     # no_manage: only the strategy's own exits
            if sh["col"] == NM and not sh.get("closing"):
                ep = Position(sh["side"], sh["fill"], sh["sl"], sh["tp"], sh["sl"], sh["open_g"] - base, sh["signal_t"])
                sh["closing"] = next((a.reason for a in track.manage(j, ep) if a.kind == "close"), None)
        if not may:                                                 # out of session or not warm: entry() is []
            return
        live = [p for p in s["positions"] if not p["closing"]]
        net = sum(SIGN[p["side"]] for p in live)
        day = int(track.local.day[j]) if day is None else int(day)
        today = s["today"][1] if s["today"][0] == day else 0
        for d in track.entry(j, {"position": (net > 0) - (net < 0), "trades_today": today}):
            if d.outcome != "signal":
                continue
            sig = d.signal
            s["counts"]["signals"] += 1
            if track.allow_reverse:                                 # an opposite signal closes and reverses
                for p in live:
                    if p["side"] != sig.side:
                        p["closing"] = "REVERSE"
            q = {"side": sig.side, "sl": float(sig.sl), "tp": None if sig.tp is None else float(sig.tp),
                 "t": float(sig.time), "g": g, "day": day}
            if "trade_ctx" in s:                                    # the learn.context values at the signal bar
                q["ctx"] = {k: (sig.context or {}).get(k) for k in s["context"]}
            spec = (s.get("orders") or {}).get(sig.side)
            if spec:                                                # a stop or limit entry at its price
                if spec.get("passive"):                             # a limit at the signal price: what a market
                    close, spread = px
                    price = (close + spread - spec["offset"] if sig.side == "long"     # order pays there, improved
                             else close + spec["offset"])
                else:
                    price = self._price(s, track, sig.side, j)
                if price is None:
                    self._skip(s, "NO_PRICE")
                    continue
                s["pending"] = [x for x in s["pending"] if x["side"] != sig.side
                                or (x.get("type", "market") == "market" and not x.get("passive"))]
                q.update(type=spec["type"], price=price, left=int(spec["expire_bars"]))
                if spec.get("passive"):
                    q.update(passive=True, then=spec["then"])
            s["pending"].append(q)

    def _r(self, s: dict, p: dict, price: float, t: float, c: Costs, count: bool = False) -> float:
        """Net R of a position closed at `price` at `t`, the swap of every rollover held included."""
        sw = carry(Extra.from_state(s.get("extra")), p["side"], p["open_t"], t, tuple(s.get("day") or (1020, "America/New_York")))
        if count and sw:
            s["counts"]["swap_r"] = s["counts"].get("swap_r", 0.0) + sw / p["risk"]
        return r_multiple(p["side"], p["fill"], price, p["risk"], c, sw)

    def _close(self, s: dict, p: dict, t: float, price: float, reason: str, c: Costs, after: float | None = None) -> None:
        r = round(self._r(s, p, price, t, c, count=True), 4)
        sg, risk = SIGN[p["side"]], p["risk"]
        hi, lo = p.get("hi"), p.get("lo")
        mfe = mae = None
        if hi is not None and risk > 0:
            best, worst = (hi, lo) if sg > 0 else (lo, hi)
            mfe, mae = round(sg * (best - p["fill"]) / risk, 4), round(sg * (worst - p["fill"]) / risk, 4)
        s["counts"]["cost_r"] = s["counts"].get("cost_r", 0.0) + c.round_trip() / p["risk"]   # T-22: the flip gate
        if p["nm"] is None and reason in STRATEGY_EXITS:
            p["nm"] = r                                             # the strategy's own exit: no_manage leaves too
        s["trades"].append([_iso(p["open_t"]), _iso(t), p["side"], r, reason, p["sb"], p["nm"], mfe, mae, None,
                            round(risk, 10)] + ([p["fill"], _iso(p["signal_t"])] if self.twin else []))
        if "trade_ctx" in s:
            s["trade_ctx"].append(p.get("ctx") or {})
        if after is not None and risk > 0:                          # how far price goes after the exit (post_r)
            s.setdefault("post", []).append({"k": len(s["trades"]) - 1, "sign": sg, "ref": price, "risk": risk,
                                             "from": after, "until": t + max(t - p["open_t"], 60.0), "best": None})
        s["counts"]["exits"][reason] = s["counts"]["exits"].get(reason, 0) + 1
        for col, key in ((SB, "sb"), (NM, "nm")):                   # a moved stop or target closed it: they run on
            if p[key] is None and not (col == SB and p["initial_tp"] is None):     # no first target: no bracket
                s["shadows"].append({"k": len(s["trades"]) - 1, "col": col, "side": p["side"], "fill": p["fill"],
                                     "risk": p["risk"], "sl": p["initial_sl"], "tp": p["initial_tp"], "open_t": p["open_t"],
                                     "open_g": p["open_g"], "signal_t": p["signal_t"], "closing": None})
        s["positions"].remove(p)

    def _resolve(self, s: dict, sh: dict, price: float, c: Costs, t: float) -> None:
        held = sh if "open_t" in sh else {**sh, "open_t": t}           # a shadow from an older state: no swap
        s["trades"][sh["k"]][sh["col"]] = round(self._r(s, held, price, t, c), 4)

    # ---------------- helpers ----------------
    def _costs(self, symbol: str) -> Costs:
        return self.costs_override.get(symbol) or costs_for(symbol, self.root)

    def _extra(self, symbol: str) -> Extra:
        if symbol in self.extra_override:
            return self.extra_override[symbol]
        return NONE if symbol in self.costs_override else extra_for(symbol, self.root)

    def _orders(self, path: str, symbol: str, tf: str, track: Track, d: dict) -> dict:
        """{side: {type, expire_bars}} of the stop and limit entries; their price expressions compile now
        (strategy/orders.py: the same reading as the Trader's)."""
        specs = entry_orders(d, track, passive_ok=True)
        self._prices[(path, symbol, tf)] = specs
        return {side: ({k: o[k] for k in ("type", "passive", "offset", "expire_bars", "then")} if o.get("passive")
                       else {"type": o["type"], "expire_bars": o["expire_bars"]}) for side, o in specs.items()}

    def _price(self, s: dict, track: Track, side: str, j: int) -> float | None:
        key = (s["path"], s["symbol"], s["tf"])
        if key not in self._prices:
            self._orders(s["path"], s["symbol"], s["tf"], track, track_doc(load(s["path"]), s["symbol"], s["tf"]))
        return order_price(track, self._prices[key][side], j)

    def _track(self, path: str, symbol: str, tf: str, doc: dict | None = None) -> Track:
        key = (path, symbol, tf)
        if key not in self._tracks:
            if len(self._tracks) > 16:
                self._tracks.clear()
            _, digits, point, pip = synthetic.units(symbol)
            self._tracks[key] = Track(doc if doc is not None else load(path), symbol, tf, point=point, pip=pip, digits=digits)
        return self._tracks[key]


def _reach(p: dict, hi: float, lo: float) -> None:
    """The highest and lowest bid a position has seen since its fill."""
    p["hi"] = hi if p.get("hi") is None else max(p["hi"], hi)
    p["lo"] = lo if p.get("lo") is None else min(p["lo"], lo)


def _after(s: dict, bar, minutes, only: dict | None = None) -> None:
    """The bar's minutes after each closed trade's exit and before its time is up: the best move in its direction."""
    keep = []
    for q in [only] if only is not None else list(s["post"]):
        if bar[0] > q["until"]:
            _settle(s, q)
            continue
        if minutes is not None and len(minutes[0]):
            t = minutes[0]
            m = (t > q["from"]) & (t <= q["until"])
            if m.any():
                hi, lo = float(minutes[2][m].max()), float(minutes[3][m].min())
            else:
                hi = lo = None
        else:
            hi, lo = bar[2], bar[3]
        if hi is not None:
            x = q["sign"] * ((hi if q["sign"] > 0 else lo) - q["ref"]) / q["risk"]
            q["best"] = x if q["best"] is None else max(q["best"], x)
        keep.append(q)
    if only is None:
        s["post"] = keep
    elif not keep:
        s["post"].remove(only)


def _tally(s: dict, what: str) -> None:
    """Limits at the signal price: filled, turned into a market order (then: market), or missed (then: skip)."""
    n = s["counts"].setdefault("passive", {"filled": 0, "to_market": 0, "missed": 0})
    n[what] += 1


def _settle(s: dict, q: dict) -> None:
    row = s["trades"][q["k"]]
    if q["best"] is not None and len(row) > POST:
        row[POST] = round(max(q["best"], 0.0), 4)


def _spreads(rows: list[list[float]], spread: float, e: Extra):
    """The spread of every bar: the base spread x its hour's factor (one constant without factors)."""
    if not e.hour_factors:
        return spread
    t = np.asarray(rows, dtype=np.float64).reshape(-1, 6)[:, 0]
    return spread * spread_factors(e, t)                       # the same products, every row at once


def _series(tf: str, rows: list[list[float]], spread) -> BarSeries:
    a = np.asarray(rows, dtype=np.float64).reshape(-1, 6)
    return BarSeries.from_arrays(tf, a[:, 0], a[:, 1], a[:, 2], a[:, 3], a[:, 4], a[:, 5], spread=spread)
