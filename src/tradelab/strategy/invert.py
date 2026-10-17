"""Invert a strategy: the opposite trade on the same signals (IDEAS.md I-012, T-22).

    invert(doc, parent="family@vN") -> dict          the inverted file (raises InvertError naming the rule)
    write(root, "family@vN", ledger=None) -> Path    strategies/<family>_inv/v1.tsf.yaml, validated, counted
    flip(doc, parent="family@vN") -> dict            the placebo's twin: the other direction, the same distances

Where the original goes long, the inverted strategy goes short on the same bar, and the other way round. Its
stop sits where the original's target was and its target where the original's stop was, so each inverted trade
is the original trade taken from the other side: before costs it wins exactly when the original loses. Both
levels are written as price expressions from the signal bar's close (the entry the engine measures levels from),
so they are computed once on the signal bar, as the original's were. R changes on the way (the new risk is the
old target distance), so the inverted result is never estimated by flipping the sign of R: it is backtested as
its own family. Costs are paid on both: E(inverted) ≈ −E(before costs) − costs, the gate `screen.invert`. Rounding
to the tick (the file's `rounding:`) can put a level one tick apart from the original's, and a minute that touches
both levels is settled stop first on both sides (pessimistic both ways), so the mirror is exact only up to those.

Everything else is kept: the filters (per-side filters swap sides), the exits that don't depend on the side
(time exit, flatten), signal exits (the original long's exit closes the inverted short), the session, the risk,
the search space (optional filters swap sides). Refused, with the rule named, when something has no clean mirror:
a stop or target that moves (break-even, trailing, manage rules, `update: each_bar`), no target (the inverse
would have no stop), `pips` levels, `mirror_of`, a Python `on_bar` hook, an override of the stop or target.

`drop_management=True` inverts the version as if its break-even, trailing and manage rules were off (named in
`lineage.changes`). Its matching evidence is the parent's `no_manage` shadow outcome (the same first bracket and
the strategy's own exits, no stop or target moves), not the real R: the gate is fed that column.
"""
from __future__ import annotations

import copy
from datetime import datetime, timezone
from pathlib import Path

import yaml

OPP = {"long": "short", "short": "long"}
SGN = {"long": "-", "short": "+"}          # the side's stop is below (long) / above (short) the entry
MOVING = ("break_even", "trailing", "manage")
FLIP_ORDER = {"stop": "limit", "limit": "stop", "market": "market"}


class InvertError(ValueError):
    """The strategy can't be inverted cleanly: the message names the rule."""


def _sided(v) -> dict:
    return v if isinstance(v, dict) and set(v) <= {"long", "short", "both"} and v else {"long": v, "short": v}


def _k(v) -> str:
    return f"({v})"


def _stop_expr(sl: dict, side: str) -> str:
    """The original stop price of `side`, as an expression evaluated on the signal bar (close = the entry)."""
    if "price" in sl:
        p = _sided(sl["price"])
        e = p.get(side, p.get("both"))
        if e is None:
            raise InvertError(f"close.stop_loss.price has no {side} side")
        return _k(e)
    if "atr" in sl:
        return f"(close {SGN[side]} {_k(sl['atr'])} * atr)"
    if "pct" in sl:
        return f"(close * (1 {SGN[side]} {_k(sl['pct'])} / 100))"
    raise InvertError("close.stop_loss: only price / atr / pct levels can be inverted (pips: the pip size isn't "
                      "an expression)")


def _target_expr(tp: dict, sl_expr: str, side: str) -> str:
    """The original target price of `side`."""
    away = "+" if side == "long" else "-"
    if "r" in tp:
        dist = f"(close - {sl_expr})" if side == "long" else f"({sl_expr} - close)"
        return f"(close {away} {_k(tp['r'])} * {dist})"
    if "price" in tp:
        p = _sided(tp["price"])
        e = p.get(side, p.get("both"))
        if e is None:
            raise InvertError(f"close.take_profit.price has no {side} side")
        return _k(e)
    if "atr" in tp:
        return f"(close {away} {_k(tp['atr'])} * atr)"
    if "pct" in tp:
        return f"(close * (1 {away} {_k(tp['pct'])} / 100))"
    raise InvertError("close.take_profit: only r / price / atr / pct levels can be inverted")


def _swap_filters(f):
    if isinstance(f, dict) and set(f) <= {"both", "long", "short"}:
        return {OPP.get(k, k): v for k, v in f.items()}
    return f


def _swap_side_items(items):
    out = []
    for it in items or []:
        if isinstance(it, dict) and it.get("side") in OPP:
            it = {**it, "side": OPP[it["side"]]}
        out.append(it)
    return out


def moving_rules(doc: dict) -> list[str]:
    """The rules that move the stop or the target (dropped by drop_management)."""
    cl = doc.get("close") or {}
    return [k for k in MOVING if cl.get(k)]


def _check(doc: dict, drop_management: bool = False) -> None:
    cl = doc.get("close") or {}
    for k in ([] if drop_management else moving_rules(doc)):
        raise InvertError(f"close.{k}: a rule that moves the stop or the target has no clean mirror (the original's "
                          f"stop move would be a target move to the loss side); use --drop-management to invert "
                          f"the version without it (judged on its no_manage shadow)")
    sl, tp = cl.get("stop_loss"), cl.get("take_profit")
    if not isinstance(sl, dict):
        raise InvertError("close.stop_loss is missing")
    if not isinstance(tp, dict):
        raise InvertError("close.take_profit is missing: the inverse's stop is the original's target")
    for name, lv in (("stop_loss", sl), ("take_profit", tp)):
        if lv.get("update") == "each_bar":
            raise InvertError(f"close.{name}.update: each_bar moves the level; it has no clean mirror")
    op = doc.get("open") or {}
    for side in ("long", "short"):
        if isinstance(op.get(side), dict) and op[side].get("mirror_of"):
            raise InvertError(f"open.{side}.mirror_of: the inverse would need `long: {{mirror_of: short}}`, which the "
                              f"engine doesn't support; write both sides out first")
    if "def on_bar" in str(doc.get("python") or ""):
        raise InvertError("python: on_bar emits its own signals and levels; they can't be inverted from the file")
    for key, ov in (doc.get("overrides") or {}).items():
        c = (ov or {}).get("close") or {}
        bad = [k for k in ("stop_loss", "take_profit", *MOVING) if k in c]
        if bad:
            raise InvertError(f"overrides.{key}.close.{bad[0]}: an override of the stop or target can't be inverted "
                              f"(the inverse levels are built from the base file's)")


def invertible(doc: dict) -> str | None:
    """"as_is", "drop_management" (only its moving rules stand in the way), or None."""
    for drop in (False, True):
        try:
            _check(doc, drop)
            return "drop_management" if drop else "as_is"
        except InvertError:
            continue
    return None


def invert(doc: dict, parent: str, today: str | None = None, drop_management: bool = False) -> dict:
    """The inverted strategy file (a dict) of `doc` (= `parent`, "family@vN")."""
    _check(doc, drop_management)
    out = copy.deepcopy(doc)
    dropped = moving_rules(doc) if drop_management else []
    for k in dropped:
        out["close"].pop(k)
    fam = parent.split("@")[0]
    meta = out.setdefault("meta", {})
    meta["id"], meta["version"] = f"{fam}_inv", 1
    meta["name"] = f"{meta.get('name') or fam} (inverted)"
    meta["created"] = today or datetime.now(timezone.utc).strftime("%Y-%m-%d")
    desc = str(meta.get("description") or "").strip().splitlines() or [""]
    meta["description"] = "\n".join([desc[0], f"Inverted {parent}: the opposite trade on the same signals, the stop at "
                                               f"the original's target and the target at its stop (I-012).", *desc[1:]])
    meta["tags"] = list(dict.fromkeys([*(meta.get("tags") or []), "inverted"]))
    meta["lineage"] = {"parent": parent, "origin": "invert", "changes": [
        {"path": f"close.{k}", "from": "on", "to": "off"} for k in dropped]}         # judged on the no_manage shadow

    op = out.get("open") or {}
    sides = [s for s in ("long", "short") if s in op]
    flipped = {}
    for side in sides:
        block = copy.deepcopy(op[side])
        order = block.get("order") if isinstance(block, dict) else None
        if isinstance(order, dict) and order.get("type") in FLIP_ORDER and order.get("price") not in (None, ""):
            order["type"] = FLIP_ORDER[order["type"]]           # a buy stop at P = a sell limit at P, and so on
        flipped[OPP[side]] = block
    for side in sides:
        op.pop(side)
    op.update(flipped)

    cl = out["close"]
    sl, tp = doc["close"]["stop_loss"], doc["close"]["take_profit"]
    new_sl, new_tp, lim = {}, {}, {}
    for side in sides:                                          # the original side's levels -> the opposite side
        s_expr = _stop_expr(sl, side)
        new_sl[OPP[side]] = _target_expr(tp, s_expr, side)
        new_tp[OPP[side]] = s_expr
        dist = f"(close - {s_expr})" if side == "long" else f"({s_expr} - close)"
        for x, cmp in (("min_atr", ">="), ("max_atr", "<=")):   # the original's stop limits keep the same trades
            if sl.get(x) is not None:
                lim.setdefault(OPP[side], []).append({"name": f"inv_{x}", "when": f"{dist} {cmp} {_k(sl[x])} * atr"})
    cl["stop_loss"] = {"price": new_sl}
    cl["take_profit"] = {"price": new_tp}
    if isinstance(cl.get("exit_when"), dict):
        cl["exit_when"] = _swap_filters(cl["exit_when"])

    f = out.get("filters")
    if lim:                                                     # per-side filters: the original's stop limits
        both = f if isinstance(f, list) else (f or {}).get("both", []) if isinstance(f, dict) else []
        per = _swap_filters(f) if isinstance(f, dict) else {}
        out["filters"] = {"both": list(both or []), **{s: list(per.get(s) or []) + lim.get(s, [])
                                                      for s in ("long", "short") if per.get(s) or lim.get(s)}}
    elif f is not None:
        out["filters"] = _swap_filters(f)
    for key, ov in (out.get("overrides") or {}).items():
        if isinstance(ov, dict) and "filters" in ov:
            ov["filters"] = _swap_filters(ov["filters"])
    ev = out.get("evolution")
    if isinstance(ev, dict) and ev.get("optional_filters"):
        ev["optional_filters"] = _swap_side_items(ev["optional_filters"])
    for ex in out.get("examples") or []:
        if isinstance(ex, dict) and isinstance(ex.get("expect"), dict):
            ex["expect"] = {OPP.get(k, k): v for k, v in ex["expect"].items()}
    return out


def _mirror(v, what: str) -> dict:
    """A price level per side -> the same distance from the signal bar's close on the opposite side."""
    p = _sided(v)
    out = {}
    for side in ("long", "short"):
        e = p.get(side, p.get("both"))
        if e is not None:
            out[OPP[side]] = f"(2 * close - {_k(e)})"
    if not out:
        raise InvertError(f"{what}.price has no side")
    return out


def flip(doc: dict, parent: str, today: str | None = None) -> dict:
    """The random-direction placebo's twin of `doc` (audit A-26): the same signals traded the other way, each
    trade's stop and target at the same distance from the entry as the original's, so its R is in the same unit
    (unlike `invert`, whose stop is the original's target). A research job `placebo` pairs the two trade lists and
    draws the direction at random. Distance levels (atr, pct, pips, r) and break-even and trailing (in R and ATR)
    carry over as they are; a price level is mirrored around the signal bar's close. Refused: `manage` rules and
    `update: each_bar` levels (expressions of the side), `mirror_of`, a Python `on_bar` hook, an override of the
    stop or target."""
    cl = doc.get("close") or {}
    if cl.get("manage"):
        raise InvertError("close.manage: its rules are written for one side; they have no clean flip")
    if not isinstance(cl.get("stop_loss"), dict):
        raise InvertError("close.stop_loss is missing")
    for name in ("stop_loss", "take_profit"):
        if isinstance(cl.get(name), dict) and cl[name].get("update") == "each_bar":
            raise InvertError(f"close.{name}.update: each_bar moves the level by a side's expression; no clean flip")
    op = doc.get("open") or {}
    for side in ("long", "short"):
        if isinstance(op.get(side), dict) and op[side].get("mirror_of"):
            raise InvertError(f"open.{side}.mirror_of: write both sides out first")
    if "def on_bar" in str(doc.get("python") or ""):
        raise InvertError("python: on_bar emits its own signals and levels; they can't be flipped from the file")
    for key, ov in (doc.get("overrides") or {}).items():
        c = (ov or {}).get("close") or {}
        bad = [k for k in ("stop_loss", "take_profit", "manage") if k in c]
        if bad:
            raise InvertError(f"overrides.{key}.close.{bad[0]}: an override of the stop or target can't be flipped")

    out = copy.deepcopy(doc)
    fam = parent.split("@")[0]
    meta = out.setdefault("meta", {})
    meta["id"], meta["version"] = f"{fam}_flip", 1
    meta["name"] = f"{meta.get('name') or fam} (direction flipped)"
    meta["created"] = today or datetime.now(timezone.utc).strftime("%Y-%m-%d")
    meta["lineage"] = {"parent": parent, "origin": "placebo", "changes": []}

    op = out.get("open") or {}
    sides = [s for s in ("long", "short") if s in op]
    flipped = {}
    for side in sides:
        block = copy.deepcopy(op[side])
        order = block.get("order") if isinstance(block, dict) else None
        if isinstance(order, dict) and order.get("type") in FLIP_ORDER and order.get("price") not in (None, ""):
            order["type"] = FLIP_ORDER[order["type"]]           # a buy stop at P = a sell limit at P
        flipped[OPP[side]] = block
    for side in sides:
        op.pop(side)
    op.update(flipped)

    cl = out["close"]
    for name in ("stop_loss", "take_profit"):
        if isinstance(cl.get(name), dict) and "price" in cl[name]:
            cl[name]["price"] = _mirror(cl[name]["price"], f"close.{name}")
    if isinstance(cl.get("exit_when"), dict):
        cl["exit_when"] = _swap_filters(cl["exit_when"])
    if out.get("filters") is not None:
        out["filters"] = _swap_filters(out["filters"])
    for ov in (out.get("overrides") or {}).values():
        if isinstance(ov, dict) and "filters" in ov:
            ov["filters"] = _swap_filters(ov["filters"])
    ev = out.get("evolution")
    if isinstance(ev, dict) and ev.get("optional_filters"):
        ev["optional_filters"] = _swap_side_items(ev["optional_filters"])
    out.pop("examples", None)                                   # golden examples describe the original's sides
    return out


def write(root: Path, parent: str, ledger=None, today: str | None = None, drop_management: bool = False) -> Path:
    """Write strategies/<family>_inv/v1.tsf.yaml from `parent` ("family@vN"), validate it, and count the flip as a
    variant tried in the parent family's pool (FDR). Refuses to overwrite an existing inverted family."""
    from .validate import validate_file
    root = Path(root)
    fam, _, ver = parent.partition("@v")
    if not fam or not ver.isdigit():
        raise InvertError(f"{parent!r}: give family@vN")
    src = root / "strategies" / fam / f"v{ver}.tsf.yaml"
    if not src.exists():
        raise InvertError(f"{src} doesn't exist")
    doc = yaml.safe_load(src.read_text(encoding="utf-8"))
    out = invert(doc, f"{fam}@v{ver}", today, drop_management)
    dst = root / "strategies" / f"{fam}_inv" / "v1.tsf.yaml"
    if dst.exists():
        raise InvertError(f"{dst} exists already: an inverted family is written once (fork it for a new version)")
    dst.parent.mkdir(parents=True, exist_ok=True)
    head = f"# Inverted from {fam}@v{ver} by `tradelab strategy invert` (IDEAS.md I-012). Backtest it as its own family.\n"
    dst.write_text(head + yaml.safe_dump(out, sort_keys=False, allow_unicode=True, width=110), encoding="utf-8")
    rep = validate_file(dst, root=root)
    if rep.errors:
        dst.unlink()
        try:
            dst.parent.rmdir()
        except OSError:
            pass
        raise InvertError("the inverted file doesn't validate: " + "; ".join(f"{e.code} {e.message}" for e in rep.errors))
    if ledger is not None:
        ledger.trial(f"evolver:{fam}", f"invert:{fam}_inv@v1", None, discovery=False, origin="invert",
                     parent=f"{fam}@v{ver}", dropped=moving_rules(doc) if drop_management else [])
    return dst
