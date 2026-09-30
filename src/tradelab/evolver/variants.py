"""Variants of a strategy version, only inside its `evolution` block (docs/EVOLUTION.md §4 step 3).

A change is {"path": "params.rr", "from": 1.5, "to": 1.75} (a `tune` param, one step) or
{"path": "evolution.optional_filters.adx_min", "from": "off", "to": "on"} (an optional filter switched on).
The evolver can't invent rules, touch `python:`, or change anything outside params and filters.
"""
from __future__ import annotations

import copy
import hashlib
import json
from decimal import Decimal

FILTER = "evolution.optional_filters."


def _step(v, step, k: int):
    """v + k * step without float dust (0.1 + 0.05 = 0.15, not 0.15000000000000002)."""
    out = Decimal(str(v)) + k * Decimal(str(step))
    return int(out) if isinstance(v, int) and isinstance(step, int) else float(out)


def neighbour(doc: dict, name: str, value, k: int):
    """The `tune` value k steps from `value` (k = ±1, ±2), or None outside the bounds / choices."""
    spec = ((doc.get("evolution") or {}).get("tune") or {}).get(name) or {}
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


def candidates(doc: dict) -> list[list[dict]]:
    """Every single-change variant of `doc`: each optional filter that is off switched on, then each `tune`
    param one step down and one step up. Frozen files (no `evolution:`) have none."""
    ev = doc.get("evolution") or {}
    params = doc.get("params") or {}
    out = []
    on = filters_on(doc)
    for f in ev.get("optional_filters") or []:
        if isinstance(f, dict) and f.get("name") and f["name"] not in on:
            out.append([{"path": FILTER + f["name"], "from": "off", "to": "on"}])
    for name in ev.get("tune") or {}:
        if name not in params:
            continue
        for k in (-1, 1):
            v = neighbour(doc, name, params[name], k)
            if v is not None:
                out.append([{"path": f"params.{name}", "from": params[name], "to": v}])
    return out


def max_changes(doc: dict, limits: dict) -> int:
    own = (doc.get("evolution") or {}).get("max_changes_per_version")
    cap = int(limits.get("max_changes_per_version") or 2)
    return min(cap, int(own)) if own else cap


def apply(doc: dict, changes: list[dict]) -> dict:
    """A copy of `doc` with the changes made. Raises ValueError for a change outside the evolution block."""
    out = copy.deepcopy(doc)
    for c in changes:
        path = c["path"]
        if path.startswith("params."):
            name = path[len("params."):]
            if name not in ((out.get("evolution") or {}).get("tune") or {}):
                raise ValueError(f"{path} isn't a tune param")
            out.setdefault("params", {})[name] = c["to"]
        elif path.startswith(FILTER) and c["to"] == "on":
            name = path[len(FILTER):]
            spec = next((f for f in (out.get("evolution") or {}).get("optional_filters") or []
                         if isinstance(f, dict) and f.get("name") == name), None)
            if spec is None:
                raise ValueError(f"{path} isn't an optional filter")
            _switch_on(out, spec)
        else:
            raise ValueError(f"the evolver can't change {path}")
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


def label(changes: list[dict]) -> str:
    """rr 1.5→1.75; +adx_min"""
    parts = []
    for c in changes:
        if c["path"].startswith(FILTER):
            parts.append("+" + c["path"][len(FILTER):])
        else:
            parts.append(f"{c['path'].split('.', 1)[1]} {c['from']}→{c['to']}")
    return "; ".join(parts)


def fingerprint(obj) -> str:
    return hashlib.sha256(json.dumps(obj, sort_keys=True, separators=(",", ":"), default=str).encode()).hexdigest()[:16]
