"""Shadow outcomes of one trade (TSF `shadow:`, decided 2026-09-29): what management added or cost.

    outcomes("long", entry, sl, tp, m1_bars, until, costs=costs_for("XAUUSD"))
    -> {"static_bracket_r": ..., "no_manage_r": ..., "static_bracket_exit": "TP", "no_manage_exit": "UNTIL", ...}

- static_bracket_r: the first SL and TP left untouched and held until one fills, however long that takes
  (still open at the end of the bars: marked at the last close, exit OPEN; None, exit NO_TP, without a first
  TP: held to the stop only, it would measure buy-and-hold, not management);
- no_manage_r: the same bracket with the strategy's own exits but no stop or target moves: closed at market
  at `until` when neither level filled first. `until` is when the strategy itself would have closed the trade
  (its time exit, flatten or exit signal): the real exit time when that is why the real trade closed; when a
  moved stop or target closed it, the caller passes the time exit or flatten deadline, or None.
  (The backtester computes both itself, running the strategy's exits on the unmanaged position.)

`entry` is the real fill and `sl` / `tp` the first bracket; R is measured from the fill to that stop, like the
real trade. `m1_bars` are bid M1 bars (broker.base.Bar or a BarSeries) starting at the first whole minute
after the fill. Fills follow backtest/fills.py: a short's levels trigger on the ask, a stop fills with
slippage, a target at its price, and the stop comes first when one minute touches both (`stop_first`).
Without `costs` the result is the plain price move in R (no spread, commission or slippage).
"""
from __future__ import annotations

from datetime import datetime

import numpy as np

from ..execution.costs import Costs
from ..strategy.series import BarSeries
from .fills import NO_COSTS, _walk, market_exit, r_multiple


def outcomes(side: str, entry: float, sl: float, tp: float | None, m1_bars, until: datetime | float | None,
             *, costs: Costs | None = None) -> dict:
    c = costs or NO_COSTS
    risk = abs(entry - sl)
    if side not in ("long", "short") or not risk > 0:
        raise ValueError(f"shadow outcomes need a side and a stop away from the entry (side={side!r}, risk={risk})")
    t, o, h, lo, cl = _arrays(m1_bars)
    u = until.timestamp() if isinstance(until, datetime) else until
    out = {"static_bracket_r": None, "static_bracket_exit": None, "no_manage_r": None, "no_manage_exit": None,
           "stop_first": False}
    if not len(t):
        return out
    r = lambda px: round(r_multiple(side, entry, px, risk, c), 4)          # noqa: E731
    e = _walk(side, sl, tp, (t, o, h, lo), c)
    if tp is None:
        out.update(static_bracket_exit="NO_TP")
    elif e is not None:
        out.update(static_bracket_r=r(e.price), static_bracket_exit=e.kind.upper(), stop_first=e.settled == "stop_first")
    else:
        out.update(static_bracket_r=r(market_exit(side, float(cl[-1]), c)), static_bracket_exit="OPEN")
    if e is not None and (u is None or e.time < u):
        out.update(no_manage_r=r(e.price), no_manage_exit=e.kind.upper(), stop_first=e.settled == "stop_first")
    elif u is not None:
        k = int(np.searchsorted(t, u, "left"))                  # the market at `until`: that minute's open
        px = float(o[k]) if k < len(t) else float(cl[k - 1]) if k else float(o[0])
        out.update(no_manage_r=r(market_exit(side, px, c)), no_manage_exit="UNTIL")
    else:                                                       # no exit of its own and none reached: still open
        out.update(no_manage_r=r(market_exit(side, float(cl[-1]), c)), no_manage_exit="OPEN")
    return out


def _arrays(bars) -> tuple[np.ndarray, ...]:
    if isinstance(bars, BarSeries):
        return bars.time, bars.open, bars.high, bars.low, bars.close
    a = np.asarray([[b.time.timestamp(), b.open, b.high, b.low, b.close] for b in bars], dtype=np.float64).reshape(-1, 5)
    return a[:, 0], a[:, 1], a[:, 2], a[:, 3], a[:, 4]
