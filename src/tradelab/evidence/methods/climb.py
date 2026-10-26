"""The climb's rules (T-69, docs/EVOLUTION.md §4): is a variant *better* than the current best on the train window,
and does an evolution hold on the check window? The sample is the variant's trades, its base the current best's
(or, on check, the chain's base version's), over the same dates. And does the chain find more than the same climb
finds on shuffled prices (T-82, `climb_noise`: no sample, the gains come in the context)?

The swing score (T-120, owner 2026-10-12: on at once, no shadow step; evolver/score.py): `climb_score` judges a step
by profit at equal swing (the paired, sd-scaled daily gain), `climb_check` with `objective="score"` in the context
compares the check window's scores, and `switch_score` is the better-version rule (research/candidates.py). Their
context: `window` (start, end ISO: the weekdays are the zero days), `cost_r` (the variant's round trip a trade in R).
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


def series_of(values, days, window=None) -> dict:
    """A sample's daily series: R by exit day (`days` = the trades' exit days), over the window's weekdays."""
    from ...evolver.score import daily_series, weekdays
    return daily_series(list(zip(days or [], values or [])), weekdays(*window) if window else ())


def floors(n: int, total: float, cost_r, multiple: float, need_n: int) -> list[str]:
    """The absolute floors of the score rules: >= need_n trades, total > 0, the cost guard (evolver/score.cost_ok)."""
    from ...evolver.score import cost_ok
    bad = []
    if n < need_n:
        bad.append(f"{n} trades < {need_n}")
    if not total > 0:
        bad.append(f"total {total:+.1f}R not above 0")
    if n and not cost_ok(total / n, cost_r, multiple):
        bad.append(f"R/trade {total / n:+.3f} under {multiple:g}× its costs ({cost_r:.3f}R)")
    return bad


@method("climb_score")
def climb_score(s, p, ctx) -> Step:
    """Better than the base on the same dates by the swing score (T-120; the design's §2): the paired gain at equal
    swing (both daily series scaled to a daily sd of 1, the day-by-day difference) at least `z` standard errors, better
    or equal in at least `year_share` of the years, and the floors: >= `n` trades, total R > 0, R a trade after costs
    >= `cost_multiple` × the round trip (ctx `cost_r`). R a trade is free: the cost guard does its job."""
    from ...evolver.score import paired, score
    b = s.base
    if b is None or s.values is None or b.values is None or not s.values or not b.values:
        return Step(False, "no trades to compare")
    win = ctx.get("window")
    a_s, b_s = series_of(s.values, s.days, win), series_of(b.values, b.days, win)
    sn, sb = score(a_s), score(b_s)
    pr = paired(b_s, a_s)
    tn, tb = sum(s.values), sum(b.values)
    z, need = float(p["z"]), float(p["year_share"])
    num = {"total": tn, "total_base": tb, "mean": tn / len(s.values), "mean_base": tb / len(b.values),
           "score": sn, "score_base": sb, "z": pr and pr["z"], "year_share": pr and pr["year_share"]}
    bad = floors(len(s.values), tn, ctx.get("cost_r"), float(p.get("cost_multiple", 1.0)), int(p.get("n", 100)))
    if pr is None:
        bad.append("no swing to compare")
    else:
        if not pr["z"] >= z or pr["mean"] <= 0:
            bad.append(f"gain {pr['z']:+.2f} se < {z:g}")
        if (pr["year_share"] or 0.0) < need:
            good = sum(1 for r in pr["years"].values() if r["mean"] >= 0)
            bad.append(f"better in {good} of {len(pr['years'])} years")
    said = (f"score {_r(sb, 2)}→{_r(sn, 2)}" + (f", gain {pr['z']:+.2f} se, {pr['year_share']:.0%} of years"
                                                 if pr else "") + f"; total {tb:+.1f}→{tn:+.1f}R")
    return Step(not bad, "; ".join(bad) + f" ({said})" if bad else said, num)


@method("switch_score")
def switch_score(s, p, ctx) -> Step:
    """CLAUDE.md task F by the swing score (T-120): ctx `periods` = {period: {"new": {n, total, cost_r, series},
    "old": {...}}} for 3Y, 5Y and 10Y. The newer version: the floors in each (>= `n` trades, total > 0, the cost
    guard); a score in 3Y and 5Y not lower than the old one's by more than `tol` (owner, 2026-10-25: a safe gate that
    changes nothing recent may switch; they sit inside 10Y); on 10Y a paired gain >= `z` se."""
    from ...evolver.score import paired, score
    per = ctx.get("periods") or {}
    bad, num, said = [], {}, []
    for name in ("3Y", "5Y", "10Y"):
        x = per.get(name)
        if not x or not x.get("new") or not x.get("old"):
            return Step(False, f"{name} is not finished")
        a, b = x["new"], x["old"]
        for who, c in (("new", a), ("old", b)):
            if c["n"] < int(p.get("n", 100)):
                return Step(False, f"{name}: the {who} version has under {int(p.get('n', 100))} trades")
        sa, sb = score(a["series"]) if a.get("series") else None, score(b["series"]) if b.get("series") else None
        num[f"score_{name}"], num[f"score_old_{name}"] = sa, sb
        num[f"total_{name}"], num[f"total_old_{name}"] = a["total"], b["total"]
        bad += [f"{name}: {w}" for w in floors(a["n"], a["total"], a.get("cost_r"), float(p.get("cost_multiple", 1.0)),
                                               int(p.get("n", 100)))]
        if sa is None or sb is None:
            bad.append(f"{name}: no daily series")
            continue
        said.append(f"{name} score {sb:.2f}→{sa:.2f}")
        tol = float(p.get("tol", 0.0))
        if name != "10Y" and not sa >= sb - tol:
            bad.append(f"{name} score lower by more than {tol:g} ({sb:.2f}→{sa:.2f})")
        if name == "10Y":
            pr = paired(b["series"], a["series"])
            num["z"] = pr and pr["z"]
            if pr is None or not pr["z"] >= float(p["z"]) or pr["mean"] <= 0:
                bad.append(f"10Y gain {(pr or {}).get('z', 0.0):+.2f} se < {float(p['z']):g}")
            else:
                said.append(f"10Y gain {pr['z']:+.2f} se")
    why = ", ".join(said)
    return Step(not bad, "; ".join(bad) + (f" ({why})" if why else "") if bad else why, num)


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
    """On the check window: total R and R a trade both at least the base's (the base = the chain's start). With
    `objective="score"` in the context (T-120): the score at least the base's and the total above 0, so a quality
    filter (fewer, better trades) can hold on check too."""
    b = s.base
    if b is None or s.values is None or b.values is None or not s.values:
        return Step(False, "no trades on check")
    tn, tb = sum(s.values), sum(b.values)
    mn, mb = tn / len(s.values), (tb / len(b.values) if b.values else 0.0)
    if ctx.get("objective") == "score":
        from ...evolver.score import score
        win = ctx.get("window")
        sn, sb = score(series_of(s.values, s.days, win)), score(series_of(b.values, b.days, win)) if b.values else None
        ok = tn > 0 and sn is not None and (sb is None or sn >= sb - 1e-9)
        return Step(ok, f"check score {_r(sb, 2)}→{_r(sn, 2)}, total {tb:+.1f}→{tn:+.1f}R"
                    + ("" if ok else ": below the base"),
                    {"total": tn, "total_base": tb, "mean": mn, "mean_base": mb, "score": sn, "score_base": sb})
    ok = tn >= tb - 1e-9 and mn >= mb - 1e-9
    return Step(ok, f"check total {tb:+.1f}→{tn:+.1f}R, R/trade {_r(mb)}→{_r(mn)}" + ("" if ok else ": below the base"),
                {"total": tn, "total_base": tb, "mean": mn, "mean_base": mb})
