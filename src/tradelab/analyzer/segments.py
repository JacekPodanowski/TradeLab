"""FINDINGS (docs/EVOLUTION.md §4 step 2): where a variant wins or loses, from its closed live trades.

1. Tags per trade, from the Lab's M1 bar cache, computed once and kept in data/analyzer/tags.json:
     mfe_r / mae_r   the best and the worst move between the fill and the exit, in R (bid bars)
     vol_reg         the symbol's D1 ATR(14) at entry against its last 252 closed days: low / mid / high tercile
     trend_reg       the D1 EMA(50) slope over 10 days, in ATR: up (> 0.5), down (< -0.5), else flat
   Only D1 bars closed before the entry are read (no lookahead); a trade the cache doesn't cover yet has none.
2. Segments per variant: entry hour (UTC), weekday, symbol, side, vol_reg, trend_reg and exit reason. A
   segment's effect = its E minus the E of the variant's other trades, with day-clustered errors. Benjamini-
   Hochberg runs over every segment tested in the family, times the family's variants ever tried (the
   evolver's registry, else the library's versions) against those with trades here: the untested count as
   p = 1. A finding is kept with >= MIN_SEG trades on both sides, |effect| >= MIN_EFFECT and q <= Q.
3. MFE/MAE issues (descriptive, no test): losers that first reached +1R (a target or break-even too far),
   and winners that rarely reach the first target (a target too far). Needs >= MIN_SEG trades.
"""
from __future__ import annotations

import json
import logging
import math
from datetime import datetime, timedelta, timezone
from pathlib import Path

import numpy as np

from .stats import bh_qvalues, clustered_se, p_two_sided

log = logging.getLogger("tradelab.analyzer")
UTC = timezone.utc
MIN_SEG = 15               # defaults; the numbers are the gate decide.segment_finding's (control/evidence.yaml)
MIN_EFFECT = 0.15          # R
Q = 0.10


def _limits() -> tuple[int, float, float]:
    """(trades per segment, effect in R, BH q) from the gate decide.segment_finding."""
    from ..evidence import gate
    g = gate("decide.segment_finding")
    return int(g.param("floor", "n", MIN_SEG)), float(g.param("effect", "min_r", MIN_EFFECT)), float(g.param("bh", "q", Q))
DIMS = ("hour", "wd", "symbol", "side", "vol_reg", "trend_reg", "exit")
LOSER_MFE_R = 1.0
LOSER_MFE_SHARE = 0.30     # losers that reached +1R first
TP_REACH_SHARE = 0.20      # winners rarely reach the first target
TAG_KEYS = ("mfe_r", "mae_r", "vol_reg", "trend_reg")


# ---------------- 1. tags ----------------
def _d1_tags(d1, t_in: datetime) -> tuple[str | None, str | None]:
    """`d1` = the symbol's D1 BarSeries; only the bars closed by `t_in` are read."""
    from ..strategy.indicators import atr, ema
    n = int(np.searchsorted(d1.close_time, t_in.timestamp(), side="right"))
    if n < 80:
        return None, None
    s = d1.slice(n)
    a = atr(s, 14)["value"]
    e = ema(s, "close", 50)["value"]
    now, hist = a[-1], a[-252:]
    hist = hist[np.isfinite(hist)]
    vol = None
    if math.isfinite(now) and len(hist) >= 60:
        q1, q2 = np.quantile(hist, [1 / 3, 2 / 3])
        vol = "low" if now <= q1 else "mid" if now <= q2 else "high"
    trend = None
    if len(e) > 10 and math.isfinite(e[-1]) and math.isfinite(e[-11]) and math.isfinite(now) and now > 0:
        slope = (e[-1] - e[-11]) / now
        trend = "up" if slope > 0.5 else "down" if slope < -0.5 else "flat"
    return vol, trend


def _d1(cache, symbol: str, trades: list[dict]):
    """The symbol's D1 bars from 420 days before its first trade to its last entry (never later)."""
    from ..strategy.series import BarSeries
    a = min(t["t_in"] for t in trades) - timedelta(days=420)
    z = max(t["t_in"] for t in trades)
    return BarSeries.from_bars(cache.load(symbol, "D1", a, z, until=z), "D1")


def _excursions(cache, t: dict) -> tuple[float | None, float | None]:
    risk = abs(t["px_in"] - t["sl0"])
    start = datetime.fromtimestamp((t["t_in"].timestamp() // 60) * 60, UTC)
    bars = cache.load(t["symbol"], "M1", start, t["t_out"])
    if not bars:
        return None, None
    hi, lo = max(b.high for b in bars), min(b.low for b in bars)
    if t["side"] == "long":
        return (hi - t["px_in"]) / risk, (lo - t["px_in"]) / risk
    return (t["px_in"] - lo) / risk, (t["px_in"] - hi) / risk


def one(t: dict, cache, d1) -> dict | None:
    """The tags of one clean trade, or None while the cache doesn't reach its exit."""
    if t["px_in"] is None or t["sl0"] is None or t["px_in"] == t["sl0"] or t["side"] not in ("long", "short"):
        return None
    if cache.covered_until(t["symbol"], t["t_in"]) < t["t_out"]:
        return None
    mfe, mae = _excursions(cache, t)
    vol, trend = _d1_tags(d1, t["t_in"])
    return {"mfe_r": None if mfe is None else round(mfe, 4), "mae_r": None if mae is None else round(mae, 4),
            "vol_reg": vol, "trend_reg": trend}


def tag(trades: list[dict], data: Path, cache=None) -> int:
    """Set mfe_r, mae_r, vol_reg, trend_reg on every trade the cache covers; returns how many carry them."""
    from .shadow import _cache
    p = data / "analyzer" / "tags.json"
    try:
        known = json.loads(p.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        known = {}
    cache = cache if cache is not None else _cache(data / "bars")
    todo: dict[str, list[dict]] = {}
    for t in trades if cache is not None else ():
        if t["id"] not in known and t.get("symbol") and cache.covered_until(t["symbol"], t["t_in"]) >= t["t_out"]:
            todo.setdefault(t["symbol"], []).append(t)                   # only what the cache can settle now
    added = 0
    for sym, ts_ in todo.items() if cache is not None else ():
        try:
            d1 = _d1(cache, sym, ts_)
        except Exception:
            log.exception("D1 bars of %s", sym)
            continue
        for t in ts_:
            try:
                got = one(t, cache, d1)
            except Exception:                                   # one odd trade must not stop the reports
                log.exception("tags of %s", t["id"])
                got = None
            if got is not None:
                known[t["id"]] = got
                added += 1
    for t in trades:
        got = known.get(t["id"]) or {}
        for k in TAG_KEYS:
            t[k] = got.get(k)
    if added:
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps(known), encoding="utf-8")
    return sum(1 for t in trades if t.get("mfe_r") is not None)


# ---------------- 2. segments ----------------
def _key(t: dict, dim: str):
    if dim == "hour":
        return t["t_in"].hour
    if dim == "wd":
        return ("Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun")[t["t_in"].weekday()]
    if dim == "exit":
        return t["exit"].removeprefix("OFFLINE_")
    return t.get(dim)


def _mean_se(ts_: list[dict]) -> tuple[float, float | None, int]:
    rs = [t["r"] for t in ts_]
    se, k = clustered_se(rs, [t["day"] for t in ts_])
    return sum(rs) / len(rs), se, k


def variants_tried(data: Path, library: dict) -> dict[str, int]:
    """{family: variants ever tried}: the evolver's registry plus the library's versions."""
    out = {fam: len((meta or {}).get("versions") or {}) for fam, meta in library.items()}
    p = data / "evolver" / "registry.jsonl"
    try:
        for ln in p.read_text(encoding="utf-8").splitlines():
            if ln.strip():
                fam = json.loads(ln).get("family")
                if fam:
                    out[fam] = out.get(fam, 0) + 1
    except (OSError, ValueError):
        pass
    return out


def findings(trades: list[dict], tried: dict[str, int] | None = None) -> list[dict]:
    """Every segment tested (kept or not) and every MFE/MAE issue, one row each."""
    tried = tried or {}
    min_seg, min_effect, q_level = _limits()
    by_var: dict[str, list[dict]] = {}
    for t in trades:
        by_var.setdefault(t["variant"], []).append(t)
    rows: list[dict] = []
    by_fam: dict[str, list[dict]] = {}
    for var, ts_ in sorted(by_var.items()):
        fam = ts_[0]["family"]
        for dim in DIMS:
            groups: dict = {}
            for t in ts_:
                k = _key(t, dim)
                if k is not None:
                    groups.setdefault(k, []).append(t)
            for val, seg in groups.items():
                rest = [t for k, g in groups.items() if k != val for t in g]
                if len(seg) < min_seg or len(rest) < min_seg:
                    continue
                e1, se1, k1 = _mean_se(seg)
                e0, se0, k0 = _mean_se(rest)
                se = math.sqrt(se1 ** 2 + se0 ** 2) if se1 is not None and se0 is not None else None
                eff = e1 - e0
                p = p_two_sided(eff / se, min(k1, k0) - 1) if se else 1.0
                row = {"variant": var, "family": fam, "kind": "segment", "dim": dim, "value": str(val), "n": len(seg),
                       "e": e1, "n_rest": len(rest), "e_rest": e0, "effect": eff, "se": se, "p": p, "q": None,
                       "kept": False, "note": ""}
                rows.append(row)
                by_fam.setdefault(fam, []).append(row)
        rows += _mfe_issues(var, fam, ts_)
    for fam, seg_rows in by_fam.items():
        n_vars = len({r["variant"] for r in seg_rows})
        scale = max(1.0, tried.get(fam, n_vars) / n_vars)
        qs = bh_qvalues([r["p"] for r in seg_rows], m=math.ceil(len(seg_rows) * scale))
        for r, q in zip(seg_rows, qs):
            r["q"] = q
            r["kept"] = abs(r["effect"]) >= min_effect and q <= q_level
    return rows


def _mfe_issues(var: str, fam: str, ts_: list[dict]) -> list[dict]:
    out = []
    losers = [t for t in ts_ if t["r"] < 0 and t.get("mfe_r") is not None]
    if len(losers) >= MIN_SEG:
        share = sum(1 for t in losers if t["mfe_r"] >= LOSER_MFE_R) / len(losers)
        out.append({"variant": var, "family": fam, "kind": "mfe", "dim": "losers_mfe_1r", "value": f"{share:.2f}",
                    "n": len(losers), "e": _median([t["mfe_r"] for t in losers]), "n_rest": None, "e_rest": None,
                    "effect": share, "se": None, "p": None, "q": None, "kept": share >= LOSER_MFE_SHARE,
                    "note": "losers first reached +1R: target or break-even too far"})
    with_tp = [t for t in ts_ if t.get("tp0") is not None]
    winners = [t for t in with_tp if t["r"] > 0]
    if len(winners) >= MIN_SEG:
        share = sum(1 for t in winners if t["exit"].removeprefix("OFFLINE_") == "TP") / len(winners)
        mfe = [t["mfe_r"] for t in winners if t.get("mfe_r") is not None]
        out.append({"variant": var, "family": fam, "kind": "mfe", "dim": "winners_reach_tp", "value": f"{share:.2f}",
                    "n": len(winners), "e": _median(mfe) if mfe else None, "n_rest": None, "e_rest": None,
                    "effect": share, "se": None, "p": None, "q": None, "kept": share < TP_REACH_SHARE,
                    "note": "winners rarely reach the first target: target too far (e = their median MFE)"})
    return out


def _median(xs: list[float]) -> float | None:
    xs = sorted(xs)
    if not xs:
        return None
    k = len(xs) // 2
    return xs[k] if len(xs) % 2 else (xs[k - 1] + xs[k]) / 2
