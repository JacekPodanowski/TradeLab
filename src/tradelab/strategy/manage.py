"""Position-management invariants and price rounding (TSF 1.1 `close.manage`, `rounding`).

The engine enforces these whatever a rule asks (the partner project's findings #3 and #5):
- a stop only tightens, and always stays on the safe side of the current price;
- a target stays ahead of price and on the profit side of the entry, unless a rule explicitly allows
  the loss side; `only: tighten` / `only: extend` restrict the direction;
- a take-profit is rounded away from the entry by default, so rounding can never shrink R:R below
  what the rule asked for; comparisons use a tolerance.
"""
from __future__ import annotations

import math
from dataclasses import dataclass

SL_MODES = ("nearest_tick", "away_from_entry", "toward_entry")
TP_MODES = ("away_from_entry", "nearest_tick", "toward_entry")


@dataclass
class Rounding:
    take_profit: str = "away_from_entry"
    stop_loss: str = "nearest_tick"
    rr_tolerance: float = 1e-9

    @classmethod
    def from_doc(cls, d: dict | None) -> "Rounding":
        d = d or {}
        r = cls(d.get("take_profit", cls.take_profit), d.get("stop_loss", cls.stop_loss),
                float(d.get("rr_tolerance", cls.rr_tolerance)))
        if r.take_profit not in TP_MODES or r.stop_loss not in SL_MODES:
            raise ValueError(f"rounding: take_profit one of {TP_MODES}, stop_loss one of {SL_MODES}")
        return r


def round_price(x: float | None, digits: int, mode: str, entry: float) -> float | None:
    if x is None or (isinstance(x, float) and math.isnan(x)):
        return x
    tick = 10.0 ** -digits
    q = x / tick
    if mode == "nearest_tick":
        return round(round(q) * tick, digits)
    away = (mode == "away_from_entry") == (x >= entry)          # above entry and away -> up; below and away -> down
    n = math.ceil(q - 1e-9) if away else math.floor(q + 1e-9)
    return round(n * tick, digits)


def better_sl(side: str, cur: float | None, new: float, price: float) -> bool:
    """Is `new` a valid tighter stop? It must stay on the safe side of the price and only move in favour."""
    if new is None or math.isnan(new):
        return False
    if side == "long":
        return new < price and (cur is None or new > cur)
    return new > price and (cur is None or new < cur)


def tp_allowed(side: str, entry: float, cur: float | None, new: float, price: float, only: str | None = None,
               allow_loss_side: bool = False, tol: float = 1e-9) -> bool:
    if new is None or math.isnan(new):
        return False
    s = 1 if side == "long" else -1
    if not s * (new - price) > tol:                               # a target must be ahead of the price
        return False
    if not allow_loss_side and not s * (new - entry) > tol:       # ... and on the profit side of the entry
        return False
    if cur is not None and abs(new - cur) <= tol:
        return False
    if only == "tighten" and not (cur is not None and s * (cur - new) > tol):
        return False
    if only == "extend" and not (cur is None or s * (new - cur) > tol):
        return False
    return True


def rr(entry: float, sl: float, tp: float) -> float:
    return abs(tp - entry) / abs(entry - sl) if entry != sl else math.inf


def rr_at_least(entry: float, sl: float, tp: float, want: float, tol: float = 1e-9) -> bool:
    """R:R check with a tolerance (a TP rounded to the tick must not fail a 1.5 check as 1.4999)."""
    return rr(entry, sl, tp) >= want - tol
