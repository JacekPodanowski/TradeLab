"""Stop and limit entries (`open.<side>.order`): one reading for the backtester and the Trader (I-010, T-34), so a
strategy places the same order at the same price in both.

    order: {type: stop | limit, price: "<expression>", expire_bars: 3}

The price is the expression's value at the signal bar's close. A long's price is an ask price (a long stop
triggers when the ask reaches it), a short's a bid price. The order waits `expire_bars` bars after the signal
bar; a new signal on the same side replaces it.

    order: {type: limit, offset_ticks: 1, wait_bars: 3, then: market | skip}

A limit at the signal price (the Execution Lab, T-158): no `price:`; the limit sits `offset_ticks` ticks (the
symbol's point) better than what a market order would pay at the signal bar's close (the ask for a long, the bid
for a short). It fills only when a later M1 minute trades through it (backtest/fills.py `passive_fill`: a touch is
no fill) and waits `wait_bars` bars; then a market order at the next open (`then: market`) or no trade (`skip`,
the default, counted as MISSED). Only the backtester and validate read it (`passive_ok`): the Trader refuses the
file's track until it places them (T-160).
"""
from __future__ import annotations

import math

from .engine import Track, _full
from .spec import SpecError


def entry_orders(doc: dict, track: Track, passive_ok: bool = False) -> dict:
    """{side: {type, expire_bars, node}} of the stop and limit entries in one track's document (`track_doc`);
    market entries are left out. The price expressions compile now, so a bad one fails when the file loads.
    A limit at the signal price is {type: limit, passive: True, offset, expire_bars, then} (offset in price), read
    only with `passive_ok` (the backtester, validate); without it a SpecError."""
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
        if kind == "limit" and o.get("price") in (None, "") and ("offset_ticks" in o or "wait_bars" in o):
            out[side] = _passive(doc, side, o, track, passive_ok)
            continue
        for k in PASSIVE_KEYS:
            if k in o:
                raise SpecError("E_SCHEMA", f"open.{side}.order.{k}: only for a limit at the signal price "
                                            f"(type: limit, no price:)")
        if o.get("price") in (None, ""):
            raise SpecError("E_SCHEMA", f"open.{side}.order: a {kind} order needs price:")
        exp = _whole(doc, side, o, "expire_bars", 1) or 1
        out[side] = {"type": kind, "expire_bars": exp,
                     "node": track._c(str(o["price"]), f"open.{side}.order.price")}
    return out


PASSIVE_KEYS = ("offset_ticks", "wait_bars", "then")


def _passive(doc: dict, side: str, o: dict, track: Track, passive_ok: bool) -> dict:
    if not passive_ok:
        raise SpecError("E_NOT_SUPPORTED", f"open.{side}.order: a limit at the signal price is backtested only; "
                                           f"the Trader doesn't place it yet (T-160)")
    if "expire_bars" in o:
        raise SpecError("E_SCHEMA", f"open.{side}.order: a limit at the signal price waits wait_bars:, not expire_bars:")
    then = o.get("then", "skip")
    if then not in ("market", "skip"):
        raise SpecError("E_SCHEMA", f"open.{side}.order.then: market or skip, not {then!r}")
    wait = _whole(doc, side, o, "wait_bars", 1)
    ticks = _whole(doc, side, o, "offset_ticks", 0)
    if wait < 1 or ticks < 0:
        raise SpecError("E_SCHEMA", f"open.{side}.order: wait_bars >= 1 and offset_ticks >= 0, "
                                    f"not {wait} and {ticks}")
    return {"type": "limit", "passive": True, "offset": ticks * track.point, "expire_bars": wait, "then": then}


def _whole(doc: dict, side: str, o: dict, key: str, default: int) -> int:
    """A whole number of bars or ticks, or a $param (so the evolver can tune it)."""
    v = o.get(key)
    v = default if v is None or v == "" else v
    if isinstance(v, str) and v.startswith("$"):
        v = (doc.get("params") or {}).get(v[1:])
    if isinstance(v, bool) or not isinstance(v, (int, float, str)):
        v = None
    try:
        n = int(v)
        if float(v) != n:
            raise ValueError
    except (TypeError, ValueError):
        raise SpecError("E_SCHEMA", f"open.{side}.order.{key}: a whole number or a $param, "
                                    f"not {o.get(key)!r}") from None
    return n


def order_price(track: Track, spec: dict, j: int) -> float | None:
    """The order's price at bar `j` (after `track.prepare`), or None when the expression has no value there."""
    v = float(_full(track.env, spec["node"])[j])
    return None if math.isnan(v) else v


def reached(side: str, kind: str, price: float, bid: float, ask: float) -> bool:
    """Is the price already at or beyond the order's price? (a long stop / short limit waits for a rise to it)
    Then the order would fill at once: the backtester fills it at the next bar's open, the Trader at market."""
    px = ask if side == "long" else bid
    return px >= price if (side == "long") == (kind == "stop") else px <= price
