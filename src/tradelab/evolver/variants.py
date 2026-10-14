"""Variants of a strategy version, only inside its `evolution` block (docs/EVOLUTION.md §4 step 3).

A change is {"path": "params.rr", "from": 1.5, "to": 1.75} (a `tune` param, one step),
{"path": "evolution.optional_filters.adx_min", "from": "off", "to": "on"} (an optional filter switched on, or off
again: "from": "on", "to": "off", the climb, T-69), a
narrowing of what a strategy trades (market.avoid, market.timeframes, market.symbols: the lifecycle's handover,
docs/EVOLUTION.md §4a) or a widening of it (the climb's two widening moves, T-121, the swing score design §4):

    add a group      {"path": "market.symbols", "from": [...], "to": [... + the group's], "group": "fx"}: a group of
                     config/symbol_groups.yaml not yet traded (at least half of its usable symbols are new), all its
                     usable symbols at once (active in control/symbols.yaml, bars over the whole train window), so
                     the climb can't pick the one lucky symbol
    add a timeframe  {"path": "market.timeframes", "from": [...], "to": [... + one]}: the neighbour of a timeframe
                     it trades on the engine's ladder M1, M5, M15, M30, H1, H4, on every symbol it trades (each with bars
                     over the whole train window)

A widening adds tracks (`tracks_after`); a kept track runs as before, and an added one runs the same document. An
invented filter (T-144, evolver/features.py) is an optional filter switched on whose change also says what it is
(`"invented": {feature, op, cut, side}`): apply() first puts it into the file's `evolution.optional_filters` (with the
indicators it reads), so the version written keeps it and the climb can switch it off again. The evolver invents
nothing else (no exits or entries yet), never touches `python:` or anything else. The climb's moves (one step of each
tune param, each optional filter on or off, the widenings, the invented filters) are climb.moves.

The `tune` it searches is the file's plus a default range for each stop or target param the file leaves out
(TSF 1.2, `strategy/params.py`, T-66); a variant that breaks one of the file's `evolution.constraints` isn't made.
"""
from __future__ import annotations

import copy
import hashlib
import json
from decimal import Decimal
from pathlib import Path

import yaml

from ..strategy import params as P
from ..strategy.spec import TRADING_TFS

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
            if spec is None and c.get("invented") and c["to"] == "on":
                from .features import attach, name_of
                if name_of(c["invented"]) != name:
                    raise ValueError(f"{path}: the invented filter's name doesn't match what it cuts")
                spec = attach(out, c["invented"])
            if spec is None:
                raise ValueError(f"{path} isn't an optional filter")
            if c["to"] == "on":
                _switch_on(out, spec)
            else:
                _switch_off(out, name)
        elif path in MARKET:
            key = path.split(".", 1)[1]
            m = out.setdefault("market", {})
            old, new = market_list(m, key), list(c["to"])
            if key == "avoid" and not set(old) <= set(new) or key != "avoid" and not (
                    set(new) < set(old) and new or set(new) > set(old)):
                raise ValueError(f"{path}: the evolver only narrows or widens what a strategy trades")
            if key == "timeframes":
                m.pop("timeframe", None)
            m[key] = new
        else:
            raise ValueError(f"the evolver can't change {path}")
    return out


def market_list(market: dict, key: str) -> list[str]:
    """market.<key> as a list (`timeframes` falls back to the single `timeframe`)."""
    if key == "timeframes" and not market.get("timeframes") and market.get("timeframe"):
        return [market["timeframe"]]
    return list(market.get(key) or [])


def run_changes(changes: list[dict]) -> list[dict]:
    """The changes a backtest of one track sees: a drop only removes tracks and a widening only adds them, so every
    track runs the same document as before."""
    return [c for c in changes if c["path"] not in MARKET]


def tracks_after(tracks: list[list[str]], changes: list[dict], avoid=()) -> list[list[str]]:
    """The search's tracks a variant trades: a narrowing drops some; a widening adds the new symbols on every
    timeframe traded, or the new timeframe on every symbol traded (never a track in `avoid`: the base's
    market.avoid, as "SYMBOL@TF")."""
    out = [list(t) for t in tracks]
    skip = set(avoid)
    for c in changes:
        key = c["path"].split(".", 1)[1] if c["path"] in MARKET else None
        syms = list(dict.fromkeys(t[0] for t in out))
        tfs = list(dict.fromkeys(t[1] for t in out))
        if key == "avoid":
            out = [t for t in out if f"{t[0]}@{t[1]}" not in set(c["to"])]
        elif key == "timeframes" and set(c["to"]) > set(c["from"]):
            out += [[s, tf] for tf in c["to"] if tf not in tfs and tf not in c["from"] for s in syms
                    if f"{s}@{tf}" not in skip]
        elif key == "timeframes":
            out = [t for t in out if t[1] in set(c["to"])]
        elif key == "symbols" and set(c["to"]) > set(c["from"]):
            out += [[s, tf] for s in c["to"] if s not in syms and s not in c["from"] for tf in tfs
                    if f"{s}@{tf}" not in skip]               # only what it adds: never the file's inactive symbols
        elif key == "symbols":
            out = [t for t in out if t[0] in set(c["to"])]
    return out


def widenings(doc: dict, groups: dict[str, list[str]], usable) -> list[dict]:
    """The climb's widening moves from `doc` (see the top): each group not yet traded with its usable symbols
    added, each neighbour timeframe added. `groups` = {tag: [symbols]} (config/symbol_groups.yaml), `usable(symbol)`
    = active, with bars over the whole train window."""
    m = doc.get("market") or {}
    syms, tfs = market_list(m, "symbols"), market_list(m, "timeframes")
    out, seen = [], set()
    for tag, members in groups.items():
        ok = [x for x in dict.fromkeys(members) if x in syms or usable(x)]
        new = [x for x in ok if x not in syms]
        if not new or 2 * len(new) < len(ok) or frozenset(new) in seen:
            continue                                    # traded, mostly traded, or the same symbols as a group before
        seen.add(frozenset(new))
        out.append({"path": "market.symbols", "from": syms, "to": syms + new, "group": tag})
    near = {TRADING_TFS[i + k] for i, x in enumerate(TRADING_TFS) if x in tfs for k in (-1, 1)
            if 0 <= i + k < len(TRADING_TFS)}
    rank = (lambda x: TRADING_TFS.index(x) if x in TRADING_TFS else len(TRADING_TFS))
    for tf in sorted(near - set(tfs), key=rank) if all(usable(x) for x in syms) else ():
        out.append({"path": "market.timeframes", "from": tfs, "to": sorted(tfs + [tf], key=rank)})
    return out


def symbol_groups(root) -> dict[str, list[str]]:
    """config/symbol_groups.yaml as {tag: [symbols]} ({} without the file)."""
    try:
        doc = yaml.safe_load((Path(root) / "config" / "symbol_groups.yaml").read_text(encoding="utf-8")) or {}
    except (OSError, yaml.YAMLError):
        return {}
    return {str(k): [str(x) for x in v.get("symbols") or []] for k, v in (doc.get("groups") or {}).items()
            if isinstance(v, dict)}


def covers(ranges: list[list[float]], a: float, b: float, slack_s: float = 7 * 86400) -> bool:
    """Bars over the whole window [a, b) (epoch seconds): the coverage ranges leave no gap longer than `slack_s`
    (a holiday, a quiet week of the download) inside it, nor at either end."""
    cur = a
    for s, e in sorted(ranges):
        if e <= cur:
            continue
        if s - cur > slack_s:
            return False
        cur = max(cur, e)
        if cur >= b:
            return True
    return b - cur <= slack_s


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
        if c["path"].startswith(FILTER) and c.get("invented") and c["to"] == "on":
            from .features import label as inv_label
            parts.append(f"+{c['path'][len(FILTER):]} [invented: {inv_label(c['invented'])}]")
        elif c["path"].startswith(FILTER):
            parts.append(("-" if c["to"] == "off" else "+") + c["path"][len(FILTER):])
        elif c["path"] == "market.avoid":
            parts.append("-" + ",".join(sorted(set(c["to"]) - set(c["from"]))))
        elif c["path"] in MARKET and set(c["to"]) > set(c["from"]):
            what = f"group {c['group']}: " if c.get("group") else ""
            parts.append(f"+{what}{','.join(x for x in c['to'] if x not in c['from'])} ({c['path'].split('.')[1][:-1]})")
        elif c["path"] in MARKET:
            parts.append(f"-{','.join(x for x in c['from'] if x not in c['to'])} ({c['path'].split('.')[1][:-1]})")
        else:
            parts.append(f"{c['path'].split('.', 1)[1]} {c['from']}→{c['to']}")
    return "; ".join(parts)


def fingerprint(obj) -> str:
    return hashlib.sha256(json.dumps(obj, sort_keys=True, separators=(",", ":"), default=str).encode()).hexdigest()[:16]
