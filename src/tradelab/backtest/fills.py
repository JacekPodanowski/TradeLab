"""Fills and exits on bid bars: the one place where the backtester and the shadow outcomes settle an order,
a stop and a target.

The bars are BID bars. A long buys at the ask (bid + spread) and sells at the bid; a short sells at the bid
and buys back at the ask, so its stop and target trigger on the ask (bid + spread). A stop (and a stop entry)
fills `slippage` worse than its price (a stop gapped through fills at the first price beyond it), a market
order `market_slip` x `slippage` worse (half by default), a limit (a take-profit, a limit entry) at its price
(T-75; broker execution statistics: stops slip against us far more often than market orders, limits don't).
The spread comes from config/costs.yaml (the bar's hour's factor applied by the engine): the bars carry none.

Inside a bar the order of events is unknown. `first_exit` settles it on the bar's M1 minutes; when one
minute touches both the stop and the target, the stop comes first (decided 2026-09-29) and the exit says
so, so the caller can count it. Without M1 minutes the bar itself is the "minute".
"""
from __future__ import annotations

from dataclasses import dataclass

import numpy as np

from ..execution.costs import Costs

SIGN = {"long": 1, "short": -1}
NO_COSTS = Costs("", 0.0, 0.0, 0.0)


@dataclass(frozen=True)
class Exit:
    time: float                     # unix seconds: the open of the minute (or bar) where it filled
    price: float                    # the fill, bid for a long, ask for a short
    kind: str                       # sl | tp
    settled: str = ""               # m1 = the bar touched both, M1 decided; stop_first = one minute touched both


def entry_fill(side: str, bid: float, c: Costs) -> float:
    """A market order at this bid price."""
    slip = c.slippage * c.market_slip
    return bid + c.spread + slip if side == "long" else bid - slip


def market_exit(side: str, bid: float, c: Costs) -> float:
    """Closing at market at this bid price."""
    slip = c.slippage * c.market_slip
    return bid - slip if side == "long" else bid + c.spread + slip


def stop_exit(side: str, bid: float, c: Costs) -> float:
    """A stop that the price opened beyond fills at this bid price, the full slippage worse."""
    return bid - c.slippage if side == "long" else bid + c.spread + c.slippage


def passed(side: str, bid: float, sl: float, tp: float | None, c: Costs) -> str:
    """At the fill: is the stop or the target already at or beyond the price that triggers it? ('' = no)"""
    s, trig = SIGN[side], bid + (0.0 if side == "long" else c.spread)
    if not s * (trig - sl) > 0:
        return "SL_PASSED"
    if tp is not None and not s * (tp - trig) > 0:
        return "TP_PASSED"
    return ""


def r_multiple(side: str, fill: float, exit_price: float, risk: float, c: Costs, carry: float = 0.0) -> float:
    """Net R: the price move minus the round-trip commission plus the swaps (`carry`, negative = paid), over the
    risk from the fill to the first stop."""
    return (SIGN[side] * (exit_price - fill) - c.commission + carry) / risk


def pending_fill(side: str, kind: str, price: float, bar: tuple[float, float, float, float],
                 minutes: tuple[np.ndarray, ...] | None, c: Costs) -> tuple[float, float, int] | None:
    """A stop or limit entry at `price` inside one bar: (time, fill, index of the fill minute) or None.

    A long buys at the ask (bid + spread), a short sells at the bid. A stop entry triggers once the price
    reaches it and fills `slippage` worse (at the open plus slippage when the bar opens beyond it); a limit
    fills at its price, or at the open when the bar opens better. The first M1 minute that reaches the price
    decides; without M1 the bar is the minute."""
    t0, o, h, lo = bar
    m = minutes if minutes is not None and len(minutes[0]) else         (np.array([t0]), np.array([o]), np.array([h]), np.array([lo]))
    sp = c.spread if side == "long" else 0.0
    t, mo, mh, ml = m
    if (side == "long") == (kind == "stop"):                      # long stop / short limit: the price rises to it
        hit = mh + sp >= price
        opened = mo + sp >= price
    else:                                                         # long limit / short stop: the price falls to it
        hit = ml + sp <= price
        opened = mo + sp <= price
    if not hit.any():
        return None
    k = int(np.argmax(hit))
    at = float(mo[k]) + sp if opened[k] else price                # gapped through: the minute's open
    slip = c.slippage if kind == "stop" else 0.0
    fill = at + slip if side == "long" else at - slip
    return float(t[k]), fill, k


def passive_fill(side: str, price: float, bar: tuple[float, float, float, float],
                 minutes: tuple[np.ndarray, ...] | None, c: Costs) -> tuple[float, float, int] | None:
    """A limit at the signal price (strategy/orders.py, T-158) inside one bar: (time, fill, index of the fill
    minute) or None. It fills only when a minute trades THROUGH the price: a long's when the ask (bid + spread)
    goes below it, a short's when the bid goes above it; a touch is no fill (the queue ahead of us takes it). The
    fill is the limit's price, never better, even when the minute opens beyond it (no slippage: a limit)."""
    t0, o, h, lo = bar
    m = minutes if minutes is not None and len(minutes[0]) else \
        (np.array([t0]), np.array([o]), np.array([h]), np.array([lo]))
    t, _, mh, ml = m
    hit = ml + c.spread < price if side == "long" else mh > price
    if not hit.any():
        return None
    k = int(np.argmax(hit))
    return float(t[k]), float(price), k


def first_exit(side: str, sl: float, tp: float | None, bar: tuple[float, float, float, float],
               minutes: tuple[np.ndarray, ...] | None, c: Costs) -> Exit | None:
    """The first fill of the bracket (sl, tp) inside one bar. `bar` = (open time, open, high, low) in bid
    prices; `minutes` = the bar's M1 (time, open, high, low) arrays, or None."""
    t0, o, h, lo = bar
    sl_hit, tp_hit = _touch1(side, sl, tp, h, lo, c)              # the bar first, in plain floats (the same IEEE
    if not sl_hit and not tp_hit:                                 # doubles as the arrays: most bars end here)
        return None
    if minutes is not None and len(minutes[0]):
        got = _walk(side, sl, tp, minutes, c)
        if got is not None:
            return Exit(got.time, got.price, got.kind, got.settled or ("m1" if sl_hit and tp_hit else ""))
    one = (np.array([t0]), np.array([o]), np.array([h]), np.array([lo]))
    return _walk(side, sl, tp, one, c)                            # no M1 (or M1 disagrees): the bar decides


def _touch1(side, sl, tp, h, lo, c) -> tuple[bool, bool]:
    """`_touches` for one bar of floats."""
    sp = 0.0 if side == "long" else c.spread
    if side == "long":
        return lo + sp <= sl, (h + sp >= tp) if tp is not None else False
    return h + sp >= sl, (lo + sp <= tp) if tp is not None else False


def _touches(side, sl, tp, m, c):
    _, _, h, lo = m
    sp = 0.0 if side == "long" else c.spread
    if side == "long":
        return lo + sp <= sl, (h + sp >= tp) if tp is not None else np.zeros(len(h), dtype=bool)
    return h + sp >= sl, (lo + sp <= tp) if tp is not None else np.zeros(len(h), dtype=bool)


def _walk(side: str, sl: float, tp: float | None, m: tuple[np.ndarray, ...], c: Costs) -> Exit | None:
    t, o = m[0], m[1]
    sl_hit, tp_hit = _touches(side, sl, tp, m, c)
    hit = sl_hit | tp_hit
    if not hit.any():
        return None
    k = int(np.argmax(hit))
    s = SIGN[side]
    trig = float(o[k]) + (0.0 if side == "long" else c.spread)
    if not s * (trig - sl) > 0:                                   # opened through the stop: the first price beyond it
        return Exit(float(t[k]), stop_exit(side, float(o[k]), c), "sl")
    if tp is not None and not s * (tp - trig) > 0:                # opened through the target: a limit fills at its price
        return Exit(float(t[k]), float(tp), "tp")
    stop = sl - s * c.slippage
    if sl_hit[k] and tp_hit[k]:
        return Exit(float(t[k]), stop, "sl", "stop_first")
    return Exit(float(t[k]), stop, "sl") if sl_hit[k] else Exit(float(t[k]), float(tp), "tp")
