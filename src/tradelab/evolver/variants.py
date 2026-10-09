"""Variants of a strategy version, only inside its `evolution` block (docs/EVOLUTION.md §4 step 3).

A change is {"path": "params.rr", "from": 1.5, "to": 1.75} (a `tune` param, one step),
{"path": "evolution.optional_filters.adx_min", "from": "off", "to": "on"} (an optional filter switched on, or off
again: "from": "on", "to": "off", the climb, T-69), or a
narrowing of what a strategy trades (market.avoid, market.timeframes, market.symbols: the lifecycle's handover,
docs/EVOLUTION.md §4a). The evolver can't invent rules, touch `python:`, or change anything else. The climb's
moves (one step of each tune param, each optional filter on or off) are climb.moves.

The `tune` it searches is the file's plus a default range for each stop or target param the file leaves out
(TSF 1.2, `strategy/params.py`, T-66); a variant that breaks one of the file's `evolution.constraints` isn't made.
"""
from __future__ import annotations

import copy
import hashlib
import json
from decimal import Decimal

from ..strategy import params as P

FILTER = "evolution.optional_filters."
MARKET = ("market.avoid", "market.timeframes", "market.symbols")
TUNE_DEFAULTS: dict = dict(P.DEFAULTS)     # control/evolution.yaml → tune_defaults (set by the search)


def set_tune_defaults(d: dict) -> None:
    TUNE_DEFAULTS.clear()
    TUNE_DEFAULTS.update(d)


def tune(doc: dict) -> dict:
    """The ranges the evolver may search: the file's `tune` plus the default stop and target ranges."""
    return P.effective_tune(doc, TUNE_DEFAULTS)


def _step(v, step, k: int):
    """v + k * step without float dust (0.1 + 0.05 = 0.15, not 0.15000000000000002)."""
    out = Decimal(str(v)) + k * Decimal(str(step))
    return int(out) if isinstance(v, int) and isinstance(step, int) else float(out)


def neighbour(doc: dict, name: str, value, k: int, half: bool = False):
    """The `tune` value k steps from `value` (k = ±1, ±2), or None outside the bounds / choices. `half`: steps of
    half the size (the climb's retry, T-69; a whole-number param keeps whole numbers, a choices list has none)."""
    spec = tune(doc).get(name) or {}
    if half:
        try:
            lo, hi, step = spec["min"], spec["max"], spec["step"]
        except (KeyError, TypeError):
            return None
        if isinstance(step, int) and isinstance(value, int):
            if step < 2:
                return None
            step = step // 2
        else:
            step = float(Decimal(str(step)) / 2)
        out = _step(value, step, k)
        return out if lo <= out <= hi else None
    if "choices" in spec:
        ch = list(spec["choices"])
        if value not in ch:
            return None
        i = ch.index(value) + k
        return ch[i] if 0 <= i < len(ch) else None
    try:
        lo, hi, step = spec["min"], spec["max"], spec["step"]
        out = _step(value, step, k)
    except (KeyError, TypeError, ArithmeticError):
        return None
    return out if lo <= out <= hi else None


def filters_on(doc: dict) -> set[str]:
    fl = doc.get("filters") or []
    items = [x for grp in fl.values() for x in (grp or [])] if isinstance(fl, dict) else fl
    return {x.get("name") for x in items if isinstance(x, dict)}


def apply(doc: dict, changes: list[dict]) -> dict:
    """A copy of `doc` with the changes made. Raises ValueError for a change outside the evolution block."""
    out = copy.deepcopy(doc)
    for c in changes:
        path = c["path"]
        if path.startswith("params."):
            name = path[len("params."):]
            if name not in tune(out):
                raise ValueError(f"{path} isn't a tune param")
            out.setdefault("params", {})[name] = c["to"]
        elif path.startswith(FILTER) and c["to"] in ("on", "off"):
            name = path[len(FILTER):]
            spec = next((f for f in (out.get("evolution") or {}).get("optional_filters") or []
                         if isinstance(f, dict) and f.get("name") == name), None)
            if spec is None:
                raise ValueError(f"{path} isn't an optional filter")
            if c["to"] == "on":
                _switch_on(out, spec)
            else:
                _switch_off(out, name)
        elif path in MARKET:
            key = path.split(".", 1)[1]
            old, new = list((out.get("market") or {}).get(key) or []), list(c["to"])
            if key == "avoid" and not set(old) <= set(new) or key != "avoid" and not (set(new) < set(old) and new):
                raise ValueError(f"{path}: the evolver only narrows what a strategy trades")
            out.setdefault("market", {})[key] = new
        else:
            raise ValueError(f"the evolver can't change {path}")
    return out


def run_changes(changes: list[dict]) -> list[dict]:
    """The changes a backtest of one track sees: a drop only removes tracks, so a kept track runs as before."""
    return [c for c in changes if c["path"] not in MARKET]


def tracks_after(tracks: list[list[str]], changes: list[dict]) -> list[list[str]]:
    """The search's tracks a variant still trades."""
    out = [list(t) for t in tracks]
    for c in changes:
        key = c["path"].split(".", 1)[1] if c["path"] in MARKET else None
        if key == "avoid":
            out = [t for t in out if f"{t[0]}@{t[1]}" not in set(c["to"])]
        elif key == "timeframes":
            out = [t for t in out if t[1] in set(c["to"])]
        elif key == "symbols":
            out = [t for t in out if t[0] in set(c["to"])]
    return out


def _switch_on(doc: dict, spec: dict) -> None:
    """Add the optional filter to `filters:`; a one-sided one moves the list into the {both, long, short} form."""
    item = {"name": spec["name"], "when": spec["when"]}
    fl = doc.get("filters") or []
    side = spec.get("side")
    if not side:
        if isinstance(fl, dict):
            fl.setdefault("both", []).append(item)
        else:
            fl = list(fl) + [item]
    else:
        if not isinstance(fl, dict):
            fl = {"both": list(fl)} if fl else {}
        fl.setdefault(side, []).append(item)
    doc["filters"] = fl


def _switch_off(doc: dict, name: str) -> None:
    """Take the optional filter `name` out of `filters:` again."""
    fl = doc.get("filters") or []
    if isinstance(fl, dict):
        doc["filters"] = {k: [x for x in (v or []) if not (isinstance(x, dict) and x.get("name") == name)]
                          for k, v in fl.items()}
        doc["filters"] = {k: v for k, v in doc["filters"].items() if v}
    else:
        doc["filters"] = [x for x in fl if not (isinstance(x, dict) and x.get("name") == name)]
    if not doc["filters"]:
        doc.pop("filters")


def label(changes: list[dict]) -> str:
    """rr 1.5→1.75; +adx_min"""
    parts = []
    for c in changes:
        if c["path"].startswith(FILTER):
            parts.append(("-" if c["to"] == "off" else "+") + c["path"][len(FILTER):])
        elif c["path"] == "market.avoid":
            parts.append("-" + ",".join(sorted(set(c["to"]) - set(c["from"]))))
        elif c["path"] in MARKET:
            parts.append(f"-{','.join(x for x in c['from'] if x not in c['to'])} ({c['path'].split('.')[1][:-1]})")
        else:
            parts.append(f"{c['path'].split('.', 1)[1]} {c['from']}→{c['to']}")
    return "; ".join(parts)


def fingerprint(obj) -> str:
    return hashlib.sha256(json.dumps(obj, sort_keys=True, separators=(",", ":"), default=str).encode()).hexdigest()[:16]
