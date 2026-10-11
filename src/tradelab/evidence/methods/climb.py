"""The climb's rules (T-69, docs/EVOLUTION.md §4): is a variant *better* than the current best on the train window,
and does an evolution hold on the check window? The sample is the variant's trades, its base the current best's
(or, on check, the chain's base version's), over the same dates. And does the chain find more than the same climb
finds on shuffled prices (T-82, `climb_noise`: no sample, the gains come in the context)?
"""
from __future__ import annotations

from ..gates import Step
from . import method


def _r(x, d: int = 3) -> str:
    return "?" if x is None else f"{x:+.{d}f}"


def _years(values, days) -> dict[str, float]:
    out: dict[str, float] = {}
    for v, d in zip(values, days):
        y = str(d)[:4]
        out[y] = out.get(y, 0.0) + float(v)
    return out


@method("climb_better")
def climb_better(s, p, ctx) -> Step:
    """Better than the base on the same dates, the biggest total R the goal (owner, 2026-10-11): total R higher, R a
    trade not lower (the owner's check), the paired gain of total R at least `z` day-clustered standard errors, and
    better or equal (total R) in at least `year_share` of the years that have trades. The trade count is free: more
    trades at the same R a trade is a bigger total."""
    b = s.base
    if b is None or s.values is None or b.values is None or not s.values or not b.values:
        return Step(False, "no trades to compare")
    tn, tb = sum(s.values), sum(b.values)
    mn, mb = tn / len(s.values), tb / len(b.values)
    d = _total_difference(s.values, s.days, b.values, b.days)
    yn, yb = _years(s.values, s.days), _years(b.values, b.days)
    years = sorted(set(yn) | set(yb))
    good = sum(1 for y in years if yn.get(y, 0.0) >= yb.get(y, 0.0) - 1e-9)
    share = good / len(years) if years else 0.0
    z, need = float(p["z"]), float(p["year_share"])
    num = {"total": tn, "total_base": tb, "mean": mn, "mean_base": mb, "d": d["d"], "se_d": d["se"],
           "ratio": len(s.values) / len(b.values), "year_share": share}
    bad = []
    if not tn > tb:
        bad.append(f"total {tb:+.1f}→{tn:+.1f}R")
    if not mn >= mb - 1e-9:
        bad.append(f"R/trade {_r(mb)}→{_r(mn)}")
    if d["se"] is None or d["d"] < z * d["se"] or d["d"] <= 0:
        bad.append(f"gain {d['d']:+.1f}R < {z:g} se ({_r(d['se'], 1)})")
    if share < need:
        bad.append(f"better in {good} of {len(years)} years")
    why = "; ".join(bad) if bad else (f"total {tb:+.1f}→{tn:+.1f}R, R/trade {_r(mb)}→{_r(mn)}, gain {d['d']:+.1f}R "
                                      f"± {_r(d['se'], 1)}, {good} of {len(years)} years")
    return Step(not bad, why, num)


def _total_difference(a, a_days, b, b_days) -> dict:
    """total(a) - total(b) over the same dates: {d, se}. The day is the cluster: each day's R of a minus b's, the
    standard error of their sum over every day either traded (None under 2 days)."""
    g: dict = {}
    for day, r in zip(a_days, a):
        g[day] = g.get(day, 0.0) + float(r)
    for day, r in zip(b_days, b):
        g[day] = g.get(day, 0.0) - float(r)
    k, d = len(g), sum(g.values())
    if k < 2:
        return {"d": d, "se": None}
    m = d / k
    return {"d": d, "se": (k * sum((x - m) ** 2 for x in g.values()) / (k - 1)) ** 0.5}


@method("climb_noise")
def climb_noise(s, p, ctx) -> Step:
    """The chain's gain (R a base trade on train) against the gains of the same climb on `paths` shuffled price
    paths (ctx: gain, nulls): p = (1 + nulls at least as good) / (paths + 1) <= `alpha`, every path run. Fails as
    soon as so many nulls are at least as good that the bar can't be met (the rest need not run)."""
    gain, nulls = ctx.get("gain"), list(ctx.get("nulls") or [])
    paths, alpha = int(p["paths"]), float(p["alpha"])
    if gain is None:
        return Step(False, "no gain to test")
    k = sum(1 for x in nulls if x >= gain - 1e-9)
    pv = (1 + k) / (paths + 1)
    best = max(nulls) if nulls else None
    num = {"gain": gain, "k": k, "paths_run": len(nulls), "p": pv, "null_best": best}
    said = (f"gain {_r(gain)}R a trade; {k} of {len(nulls)} shuffled paths at least as good (best {_r(best)}), "
            f"p {'≥ ' if len(nulls) < paths else ''}{pv:.3f}")
    if pv > alpha:
        return Step(False, f"{said} > {alpha:g}", num)
    if len(nulls) < paths:
        return Step(False, f"{said}: {paths - len(nulls)} paths still to run", num)
    return Step(True, f"{said} ≤ {alpha:g}", num)


@method("climb_check")
def climb_check(s, p, ctx) -> Step:
    """On the check window: total R and R a trade both at least the base's (the base = the chain's start)."""
    b = s.base
    if b is None or s.values is None or b.values is None or not s.values:
        return Step(False, "no trades on check")
    tn, tb = sum(s.values), sum(b.values)
    mn, mb = tn / len(s.values), (tb / len(b.values) if b.values else 0.0)
    ok = tn >= tb - 1e-9 and mn >= mb - 1e-9
    return Step(ok, f"check total {tb:+.1f}→{tn:+.1f}R, R/trade {_r(mb)}→{_r(mn)}" + ("" if ok else ": below the base"),
                {"total": tn, "total_base": tb, "mean": mn, "mean_base": mb})
