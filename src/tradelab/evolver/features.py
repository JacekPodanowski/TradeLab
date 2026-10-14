"""The climb's invented filters (T-144, stage 1 of the swing score design §5; docs/EVOLUTION.md §4): Python proposes
from the engine's own vocabulary, the climb judges, the noise test checks that inventing beats luck.

    features  a fixed table: each feature one expression the engine computes (strategy/expr.py), with the indicators
              it needs (named `inv_*`, added to the file only when used): the meta-label features of
              research/metalabel.py that the engine can say, plus the H4 and D1 trend and the time of day:
                  vol       ATR 14 / ATR 100                      range20, range100  the close's place in the range
                  trend     (close - SMA 50) / ATR 14             body      (close - open) / ATR 14 (the last bar)
                  hour      hour_of_day() (local, 0-24)           weekday   day_of_week() (0 = Monday)
                  trend_h4  (close - EMA 50 on H4) / ATR 14       trend_d1  (close - EMA 20 on D1) / ATR 14
              (the meta-label's "recent", the track's last trades, isn't a bar value: no expression says it)
    measure   with_context(doc) adds every feature as a `learn.context` value; the climb backtests the current best
              that way (`context=True`: backtest/engine.py keeps each trade's values at its signal bar), so a cut is
              read in the very numbers the filter will later see
    propose   per feature, per side (both; long and short apart when the version trades both), a cut at the 20, 40,
              60 and 80% points of the trades' values, each way (keep >= the cut, or <= it); a trade whose value is
              unknown is cut too (an unknown condition is false). A cut counts only if it removes >= 15% of the
              trades and keeps >= 100; its worth = the kept trades' swing score - all trades' (evolver/score.py):
              are the trades it removes worse than the average? The best 3 with a gain, each on another feature,
              become the round's invented filters; every cut made is returned (each one is a ledger trial)
    a filter  {"path": "evolution.optional_filters.inv_<feature>[_long|_short]_<min|max>", "from": "off", "to": "on",
              "invented": {feature, op, cut, side}}: variants.apply attaches it (attach: its indicators, context
              timeframe and optional filter) and switches it on; the climb switches it off again like the file's
              own; the version's lineage keeps the `invented` mark

Pure functions over documents and trade rows: no files, no settings.
"""
from __future__ import annotations

import copy

from . import score as SC
from .stats import difference

PREFIX = "inv_"
INDICATORS = {
    "inv_atr14": {"fn": "atr", "length": 14},
    "inv_atr100": {"fn": "atr", "length": 100},
    "inv_sma50": {"fn": "sma", "source": "close", "length": 50},
    "inv_ema50_h4": {"fn": "ema", "source": "close", "length": 50, "tf": "H4"},
    "inv_ema20_d1": {"fn": "ema", "source": "close", "length": 20, "tf": "D1"},
}
FEATURES = {                          # name: (expression, the indicators it reads)
    "vol": ("inv_atr14 / inv_atr100", ("inv_atr14", "inv_atr100")),
    "range20": ("(close - lowest(low, 20)) / (highest(high, 20) - lowest(low, 20))", ()),
    "range100": ("(close - lowest(low, 100)) / (highest(high, 100) - lowest(low, 100))", ()),
    "trend": ("(close - inv_sma50) / inv_atr14", ("inv_sma50", "inv_atr14")),
    "body": ("(close - open) / inv_atr14", ("inv_atr14",)),
    "hour": ("hour_of_day()", ()),
    "weekday": ("day_of_week()", ()),
    "trend_h4": ("(close - inv_ema50_h4) / inv_atr14", ("inv_ema50_h4", "inv_atr14")),
    "trend_d1": ("(close - inv_ema20_d1) / inv_atr14", ("inv_ema20_d1", "inv_atr14")),
}
CUTS = (0.2, 0.4, 0.6, 0.8)
MIN_KEPT, MIN_REMOVED, BEST = 100, 0.15, 3


def key(feature: str) -> str:
    """The feature's learn.context key (and the prefix of its invented filters' names)."""
    return PREFIX + feature


def _needs(doc: dict, names) -> None:
    """Add the indicators `names` (and the context timeframe one reads) to `doc`, in place."""
    ind = doc.setdefault("indicators", {})
    m = doc.setdefault("market", {})
    tfs = set(m.get("timeframes") or []) | ({m["timeframe"]} if m.get("timeframe") else set())
    for n in names:
        ind.setdefault(n, dict(INDICATORS[n]))
        tf = INDICATORS[n].get("tf")
        if tf and tf not in tfs and tf not in (m.get("context_timeframes") or []):
            m["context_timeframes"] = list(m.get("context_timeframes") or []) + [tf]


def with_context(doc: dict) -> dict:
    """A copy of `doc` that records every feature at each signal (learn.context): the climb's features run."""
    out = copy.deepcopy(doc)
    _needs(out, dict.fromkeys(n for _, ns in FEATURES.values() for n in ns))
    ctx = out.setdefault("learn", {}).setdefault("context", {})
    for f, (expr, _) in FEATURES.items():
        ctx[key(f)] = expr
    return out


def name_of(inv: dict) -> str:
    side = f"_{inv['side']}" if inv.get("side") else ""
    return f"{key(inv['feature'])}{side}_{'min' if inv['op'] == '>=' else 'max'}"


def feature_of(name: str) -> str | None:
    """The feature an invented filter's name cuts on (None: not an invented filter)."""
    if not name.startswith(PREFIX):
        return None
    rest = name[len(PREFIX):]
    for end in ("_min", "_max"):
        if rest.endswith(end):
            rest = rest[:-len(end)]
            break
    else:
        return None
    for side in ("_long", "_short"):
        if rest.endswith(side):
            rest = rest[:-len(side)]
    return rest if rest in FEATURES else None


def _num(x: float) -> str:
    return format(round(float(x), 3), "g")


def when(inv: dict) -> str:
    expr = FEATURES[inv["feature"]][0]
    expr = expr if expr.endswith("()") else f"({expr})"
    return f"{expr} {inv['op']} {_num(inv['cut'])}"


def spec(inv: dict) -> dict:
    """The invented filter as an optional filter of the file (evolution.optional_filters)."""
    return {"name": name_of(inv), "when": when(inv), **({"side": inv["side"]} if inv.get("side") else {})}


def attach(doc: dict, inv: dict) -> dict:
    """Put the invented filter into `doc` (in place) as an optional filter, with what it reads; its spec."""
    _needs(doc, FEATURES[inv["feature"]][1])
    sp = spec(inv)
    opt = doc.setdefault("evolution", {}).setdefault("optional_filters", [])
    if not any(isinstance(f, dict) and f.get("name") == sp["name"] for f in opt):
        opt.append(sp)
    return sp


def change(inv: dict) -> dict:
    return {"path": f"evolution.optional_filters.{name_of(inv)}", "from": "off", "to": "on", "invented": dict(inv)}


def label(inv: dict) -> str:
    side = f" ({inv['side']})" if inv.get("side") else ""
    return f"{inv['feature']} {inv['op']} {_num(inv['cut'])}{side}"


def taken(doc: dict) -> set[str]:
    """The features an invented filter of `doc` already cuts on (a feature is invented once a chain)."""
    return {f for x in (doc.get("evolution") or {}).get("optional_filters") or [] if isinstance(x, dict)
            for f in [feature_of(str(x.get("name") or ""))] if f}


def _keeps(v, op: str, cut: float) -> bool:
    return v is not None and (v >= cut if op == ">=" else v <= cut)


def propose(rows: list[dict], days, skip=(), n_min: int = MIN_KEPT, removed_min: float = MIN_REMOVED,
            best: int = BEST) -> tuple[list[dict], list[dict]]:
    """(the invented filters to try, every cut made) from the current best's trades on train: `rows` =
    [{exit, r, side, ctx: {inv_<feature>: value}}], `days` = the window's days (the zero days of the score),
    `skip` = features already invented. Each cut: {feature, op, cut, side, kept, removed, score, gain, d, p}."""
    rows = [t for t in rows if t.get("r") is not None]
    n = len(rows)
    days = list(days)
    every = SC.score(SC.daily_series([(t["exit"], float(t["r"])) for t in rows], days))
    if every is None or n < n_min:
        return [], []
    pairs = [(t["exit"], float(t["r"])) for t in rows]
    sides = {t.get("side") for t in rows}
    scopes = [None] + (["long", "short"] if {"long", "short"} <= sides else [])
    out, seen = [], set()
    for f in FEATURES:
        if f in skip:
            continue
        k = key(f)
        for side in scopes:
            inside = [i for i, t in enumerate(rows) if side is None or t.get("side") == side]
            vals = sorted(v for i in inside if (v := (rows[i].get("ctx") or {}).get(k)) is not None)
            if len(vals) < 5:
                continue
            for q in CUTS:
                cut = round(float(vals[int(q * (len(vals) - 1))]), 3)
                for op in (">=", "<="):
                    gone = frozenset(i for i in inside if not _keeps((rows[i].get("ctx") or {}).get(k), op, cut))
                    if len(gone) < removed_min * n or n - len(gone) < n_min or gone in seen:
                        continue
                    seen.add(gone)
                    kept = [p for i, p in enumerate(pairs) if i not in gone]
                    sc = SC.score(SC.daily_series(kept, days))
                    d = difference(kept, pairs)
                    out.append({"feature": f, "op": op, "cut": cut, "side": side, "kept": len(kept),
                                "removed": len(gone), "score": None if sc is None else round(sc, 4),
                                "gain": None if sc is None else round(sc - every, 4), "d": d["d"], "p": d["p"]})
    pick, used = [], set()
    for c in sorted((c for c in out if (c["gain"] or 0.0) > 0), key=lambda c: -c["gain"]):
        if c["feature"] in used:
            continue
        used.add(c["feature"])
        pick.append({k: c[k] for k in ("feature", "op", "cut", "side")})
        if len(pick) >= best:
            break
    return pick, out


__all__ = ["FEATURES", "INDICATORS", "with_context", "attach", "change", "spec", "name_of", "feature_of", "label",
           "taken", "propose", "key"]
