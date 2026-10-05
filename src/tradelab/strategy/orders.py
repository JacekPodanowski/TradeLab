"""Stop and limit entries (`open.<side>.order`): one reading for the backtester and the Trader (I-010, T-34), so a
strategy places the same order at the same price in both.

    order: {type: stop | limit, price: "<expression>", expire_bars: 3}

The price is the expression's value at the signal bar's close. A long's price is an ask price (a long stop
triggers when the ask reaches it), a short's a bid price. The order waits `expire_bars` bars after the signal
bar; a new signal on the same side replaces it.
"""
from __future__ import annotations

import math

from .engine import Track, _full
from .spec import SpecError


def entry_orders(doc: dict, track: Track) -> dict:
    """{side: {type, expire_bars, node}} of the stop and limit entries in one track's document (`track_doc`);
    market entries are left out. The price expressions compile now, so a bad one fails when the file loads."""
    out = {}
    for side, spec in ((doc.get("open") or {}).items()):
        if side not in ("long", "short") or not isinstance(spec, dict):
            continue
        o = spec.get("order") or {}
        kind = o.get("type", "market")
        if kind == "market":
            continue
        if kind not in ("stop", "limit"):
            raise SpecError("E_NOT_SUPPORTED", f"open.{side}.order: unknown type {kind!r}")
        if spec.get("mirror_of"):
            raise SpecError("E_NOT_SUPPORTED", f"open.{side}.order: {kind} orders on a mirrored side aren't backtested")
        if o.get("price") in (None, ""):
            raise SpecError("E_SCHEMA", f"open.{side}.order: a {kind} order needs price:")
        exp = o.get("expire_bars") or 1
        if isinstance(exp, str) and exp.startswith("$"):                 # a param, so the evolver can tune it
            exp = (doc.get("params") or {}).get(exp[1:])
        try:
            exp = int(exp)
        except (TypeError, ValueError):
            raise SpecError("E_SCHEMA", f"open.{side}.order.expire_bars: a whole number of bars or a $param, "
                                        f"not {o.get('expire_bars')!r}") from None
        out[side] = {"type": kind, "expire_bars": exp,
                     "node": track._c(str(o["price"]), f"open.{side}.order.price")}
    return out


def order_price(track: Track, spec: dict, j: int) -> float | None:
    """The order's price at bar `j` (after `track.prepare`), or None when the expression has no value there."""
    v = float(_full(track.env, spec["node"])[j])
    return None if math.isnan(v) else v


def reached(side: str, kind: str, price: float, bid: float, ask: float) -> bool:
    """Is the price already at or beyond the order's price? (a long stop / short limit waits for a rise to it)
    Then the order would fill at once: the backtester fills it at the next bar's open, the Trader at market."""
    px = ask if side == "long" else bid
    return px >= price if (side == "long") == (kind == "stop") else px <= price
