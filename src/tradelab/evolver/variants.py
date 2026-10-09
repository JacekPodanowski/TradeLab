"""Variants of a strategy version, only inside its `evolution` block (docs/EVOLUTION.md §4 step 3).

A change is {"path": "params.rr", "from": 1.5, "to": 1.75} (a `tune` param, one step),
{"path": "evolution.optional_filters.adx_min", "from": "off", "to": "on"} (an optional filter switched on), or a
drop (docs/EVOLUTION.md §4a, T-14): {"path": "market.avoid", "from": [...], "to": [..., "EURUSD@M5"]} (a track),
{"path": "market.timeframes" | "market.symbols", "from": [...], "to": [... without one]}. Drops only narrow what a
strategy trades. The evolver can't invent rules, touch `python:`, or change anything else.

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


def neighbour(doc: dict, name: str, value, k: int):
    """The `tune` value k steps from `value` (k = ±1, ±2), or None outside the bounds / choices."""
    spec = tune(doc).get(name) or {}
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


def grid(doc: dict, name: str, points: int) -> list:
    """Up to `points` values of a `tune` param spread over its whole range, on its step lattice and both ends
    included (a choices list: every choice). [] when the param has no usable range."""
    spec = tune(doc).get(name) or {}
    if "choices" in spec:
        return list(spec["choices"])
    try:
        lo, hi, step = spec["min"], spec["max"], spec["step"]
        n = int(round((Decimal(str(hi)) - Decimal(str(lo))) / Decimal(str(step))))
    except (KeyError, TypeError, ArithmeticError):
        return []
    if points < 2 or n < 1:
        return []
    ks = range(n + 1) if n + 1 <= points else sorted({round(i * n / (points - 1)) for i in range(points)})
    return [v for v in (_step(lo, step, k) for k in ks) if lo <= v <= hi]


def candidates(doc: dict, grid_points: int = 0) -> list[list[dict]]:
    """Every single-change variant of `doc`: each optional filter that is off switched on, then each `tune`
    param one step down and one step up, then (grid_points ≥ 2, control/evolution.yaml search.grid_points) the
    param's coarse grid over its whole range, nearest first: a ±1 step never leaves a local hill, the grid
    looks across the range (the neighbours gate still checks a grid value's plateau). Frozen files (no
    `evolution:`) have none. A value that breaks one of the file's constraints is left out."""
    ev = doc.get("evolution") or {}
    params = doc.get("params") or {}
    out = []
    on = filters_on(doc)
    for f in ev.get("optional_filters") or []:
        if isinstance(f, dict) and f.get("name") and f["name"] not in on:
            out.append([{"path": FILTER + f["name"], "from": "off", "to": "on"}])
    tn = tune(doc)
    for name in tn:
        if name not in params:
            continue
        cur, seen = params[name], {params[name]}
        ok = lambda v: P.allowed(doc, {**params, name: v})      # noqa: E731
        for k in (-1, 1):
            v = neighbour(doc, name, cur, k)
            if v is not None and v not in seen and ok(v):
                seen.add(v)
                out.append([{"path": f"params.{name}", "from": cur, "to": v}])
        far = [v for v in grid(doc, name, grid_points) if v not in seen and ok(v)] if grid_points >= 2 else []
        spec = tn[name] or {}
        pos = (lambda v: list(spec["choices"]).index(v)) if "choices" in spec else (lambda v: v)
        try:
            far.sort(key=lambda v: abs(pos(v) - pos(cur)))
        except (TypeError, ValueError):
            pass
        for v in far:
            seen.add(v)
            out.append([{"path": f"params.{name}", "from": cur, "to": v}])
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
            if name not in tune(out):
                raise ValueError(f"{path} isn't a tune param")
            out.setdefault("params", {})[name] = c["to"]
        elif path.startswith(FILTER) and c["to"] == "on":
            name = path[len(FILTER):]
            spec = next((f for f in (out.get("evolution") or {}).get("optional_filters") or []
                         if isinstance(f, dict) and f.get("name") == name), None)
            if spec is None:
                raise ValueError(f"{path} isn't an optional filter")
            _switch_on(out, spec)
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


def drops(doc: dict, tracks: list[list[str]], verdicts: dict[str, str]) -> list[list[dict]]:
    """Single-change drops from the parent's per-track verdicts ({"EURUSD@M5": "AVOID", ...}, judged on ≥ 100
    trades): a symbol or a timeframe whose every track is AVOID goes as a whole, else each AVOID track. Never
    the last track."""
    m = doc.get("market") or {}
    syms, tfs = list(m.get("symbols") or []), list(m.get("timeframes") or [])
    bad = {k for k, v in verdicts.items() if v == "AVOID"}
    live = [f"{s}@{tf}" for s, tf in tracks]
    if not bad or set(live) <= bad:
        return []
    out, covered = [], set()
    for sym in sorted({t[0] for t in tracks}):
        mine = [k for k in live if k.startswith(sym + "@")]
        if mine and set(mine) <= bad and len(syms) > 1:
            out.append([{"path": "market.symbols", "from": syms, "to": [x for x in syms if x != sym]}])
            covered |= set(mine)
    for tf in sorted({t[1] for t in tracks}):
        mine = [k for k in live if k.endswith("@" + tf)]
        if mine and set(mine) <= bad and len(tfs) > 1 and not set(mine) <= covered:
            out.append([{"path": "market.timeframes", "from": tfs, "to": [x for x in tfs if x != tf]}])
            covered |= set(mine)
    avoid = list(m.get("avoid") or [])
    for k in sorted(bad - covered):
        if k in live:
            out.append([{"path": "market.avoid", "from": avoid, "to": avoid + [k]}])
    return out


def order(cands: list[list[dict]], findings: list[dict], doc: dict) -> list[list[dict]]:
    """The candidates the analyzer's kept segment findings point to first (docs/EVOLUTION.md §4 step 3, T-14).
    Every candidate is still tried; the order matters because the evolver's FDR (LORD++) is a stream: the first
    tests get the most alpha-wealth. findings = the parent's kept rows of results/data/findings.csv."""
    ev = doc.get("evolution") or {}
    filt = {f.get("name"): f for f in ev.get("optional_filters") or [] if isinstance(f, dict)}
    words = {"trend_reg": ("trend", "adx", "ema", "sma", "slope", "supertrend"),
             "vol_reg": ("atr", "vol", "range", "bb", "keltner", "squeeze"),
             "hour": ("time", "hour", "session", "window"), "wd": ("weekday", "day")}

    def score(ch: list[dict]) -> float:
        total = 0.0
        for f in findings:
            eff, dim, val = abs(float(f.get("effect") or 0)), f.get("dim"), str(f.get("value") or "")
            for c in ch:
                path = c["path"]
                if path in MARKET:
                    gone = set(c["from"]) - set(c["to"]) if path != "market.avoid" else set(c["to"]) - set(c["from"])
                    if dim == "symbol" and float(f.get("effect") or 0) < 0 and any(val == g.split("@")[0] for g in gone):
                        total += eff
                elif path.startswith(FILTER):
                    spec = filt.get(path[len(FILTER):]) or {}
                    text = f"{spec.get('name', '')} {spec.get('when', '')}".lower()
                    if dim == "side" and float(f.get("effect") or 0) < 0 and spec.get("side") == val:
                        total += eff
                    elif any(w in text for w in words.get(dim, ())):
                        total += eff
                elif path.startswith("params.") and f.get("kind") == "mfe":
                    name = path.split(".", 1)[1].lower()
                    if name in ("rr", "tp_r", "target_r") and c["to"] < c["from"] and \
                            dim in ("losers_mfe_1r", "winners_reach_tp"):
                        total += eff or 0.1
        return total

    ranked = sorted(enumerate(cands), key=lambda x: (-score(x[1]), x[0]))
    return [c for _, c in ranked]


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
        elif c["path"] == "market.avoid":
            parts.append("-" + ",".join(sorted(set(c["to"]) - set(c["from"]))))
        elif c["path"] in MARKET:
            parts.append(f"-{','.join(x for x in c['from'] if x not in c['to'])} ({c['path'].split('.')[1][:-1]})")
        else:
            parts.append(f"{c['path'].split('.', 1)[1]} {c['from']}→{c['to']}")
    return "; ".join(parts)


def fingerprint(obj) -> str:
    return hashlib.sha256(json.dumps(obj, sort_keys=True, separators=(",", ":"), default=str).encode()).hexdigest()[:16]
