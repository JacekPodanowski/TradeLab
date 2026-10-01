"""The methods TradeLab already had before the evidence system, moved in (T-16), plus folds and halving."""
from __future__ import annotations

import math

from ...analyzer.stats import bh_qvalues, t_quantile
from ..gates import Step, run_steps
from ..stats import bh_threshold, paired_difference
from . import method


def _r(x, d: int = 2) -> str:
    return "-" if x is None else f"{x:+.{d}f}"


@method("floor")
def floor(s, p, ctx) -> Step:
    """At least `n` values: in the sample (of: sample), in the base, or in both."""
    need, of = int(p["n"]), p.get("of", "sample")
    have = {"sample": s.n, "base": s.base.n if s.base else 0}
    have["both"] = min(have["sample"], have["base"])
    n = have[of]
    what = "trades" if of == "sample" else f"trades ({of})"
    return Step(n >= need, f"{n} {what}" + ("" if n >= need else f" < {need}"), {"n": s.n})


@method("mean")
def mean(s, p, ctx) -> Step:
    """The sample's mean is above `above` (a plain sign check: "does it pay at all?")."""
    e = s.stats()["e"]
    bound = float(p.get("above", 0.0))
    ok = e is not None and e > bound
    return Step(ok, f"E {_r(e)}" + ("" if ok else f" ≤ {bound:g}"), {"e": e})


@method("effect")
def effect(s, p, ctx) -> Step:
    """|the effect an earlier step (or the caller) measured| ≥ min_r (a segment's R vs the rest)."""
    x = ctx["num"].get("effect", ctx.get("effect"))
    ok = x is not None and abs(x) >= float(p["min_r"])
    return Step(ok, f"effect {_r(x)}R" + ("" if ok else f" < {float(p['min_r']):.2f}"), {"effect": x})


@method("ci")
def ci(s, p, ctx) -> Step:
    """The day-clustered t interval of the mean at `conf` lies entirely above (side: above) or below `bound`.
    one_sided: true uses a one-sided bound at `conf` (a screen); the default is the two-sided interval."""
    st = s.stats()
    conf, side, bound = float(p["conf"]), p.get("side", "above"), float(p.get("bound", 0.0))
    e, se, k = st["e"], st["se"], st["k"]
    if e is None or se is None or k < 2:
        return Step(False, f"no interval ({st['n']} values)", {"e": e})
    q = conf if p.get("one_sided") else 0.5 + conf / 2
    h = t_quantile(q, k - 1) * se
    lo, hi = e - h, e + h
    num = {"e": e, "lo": lo, "hi": hi, "conf": conf, "se": se}
    label = f"{conf:.0%}{' one-sided' if p.get('one_sided') else ''}"
    if side == "above":
        return Step(lo > bound, f"E {_r(e)}, {label} low {_r(lo)} {'>' if lo > bound else '≤'} {bound:g}", num)
    return Step(hi < bound, f"E {_r(e)}, {label} high {_r(hi)} {'<' if hi < bound else '≥'} {bound:g}", num)


@method("flip")
def flip(s, p, ctx) -> Step:
    """Is the opposite trade worth a backtest (I-012)? Costs are paid on both sides, so the flip of a loser with
    E (after costs) and costs c per trade makes about −E − 2c. Uses the interval's top `hi` from an earlier `ci`
    step (the cautious end: the smallest loss the data allows) and the caller's `cost_r` (costs per trade, in R):
    passes when −hi − 2·cost_r ≥ margin_r. A loser that loses mostly to costs has a losing flip as well."""
    hi = ctx["num"].get("hi")
    cost = ctx.get("cost_r")
    if hi is None or cost is None:
        return Step(False, "flip: " + ("no interval" if hi is None else "costs per trade unknown"), {"cost_r": cost})
    margin = float(p.get("margin_r", 0.0))
    exp = -hi - 2 * float(cost)
    ok = exp >= margin
    return Step(ok, f"flip ≥ {_r(exp)}R after costs ({_r(float(cost))}R a trade, twice)" +
                ("" if ok else f" < {margin:.2f}"), {"flip_r": exp, "cost_r": float(cost)})


@method("paired")
def paired(s, p, ctx) -> Step:
    """The sample minus its base over the same days (day-clustered, covariance counted): d, se, one-sided p.
    Passes when d ≥ min_effect_r (and p ≤ max_p when given); the multiple-testing step decides significance."""
    if s.base is None or s.values is None or s.base.values is None:
        return Step(False, "paired: no base to compare with")
    d = paired_difference(s.values, s.days, s.base.values, s.base.days, float(p.get("conf", 0.90)))
    num = {"d": d["d"], "se_d": d["se"], "p": d["p"], "d_lo": d["lo"], "d_hi": d["hi"]}
    eff = float(p.get("min_effect_r", 0.0))
    if d["d"] is None:
        return Step(False, "paired: too few values", num)
    ok = d["d"] >= eff and (p.get("max_p") is None or (d["p"] is not None and d["p"] <= float(p["max_p"])))
    why = f"d {_r(d['d'])}R" + ("" if d["d"] >= eff else f" < {eff:.2f}") + \
          ("" if d["p"] is None else f" p={d['p']:.3g}")
    return Step(ok, why, num)


@method("ratio")
def ratio(s, p, ctx) -> Step:
    """The sample keeps at least `min` of its base's trades."""
    nb = s.base.n if s.base else 0
    ok = nb == 0 or s.n >= float(p["min"]) * nb
    return Step(ok, f"trades {s.n} of {nb}" + ("" if ok else f" < {float(p['min']):.0%}"))


def _pool_ps(ctx, extra_m: int) -> tuple[list, int | None]:
    """The pool's p-values in order (None = a test without a p-value), and the index of this subject's trial."""
    rows = ctx["ledger"].pool(ctx["pool"]) if ctx.get("ledger") is not None and ctx.get("pool") else []
    ps = [1.0] * extra_m + [r.get("p") for r in rows]
    tid = ctx.get("trial_id")
    idx = next((extra_m + i for i, r in enumerate(rows) if tid and r.get("id") == tid), None)
    return ps, idx


@method("bh")
def bh(s, p, ctx) -> Step:
    """Benjamini-Hochberg at `q` over every test in the pool (ctx.pool, from the ledger), plus ctx.extra_m tests
    counted as p = 1 (research jobs' sweeps, formations never tested yet). A test without a p-value counts in m.
    The subject's p is its trial's (ctx.trial_id), else the p an earlier step measured."""
    q = float(p["q"])
    extra = int(ctx.get("extra_m") or 0)
    ps, idx = _pool_ps(ctx, extra)
    mine = ps[idx] if idx is not None else ctx["num"].get("p", ctx.get("p"))
    if idx is None:
        ps = ps + [mine]
        idx = len(ps) - 1
    known = [(i, x) for i, x in enumerate(ps) if x is not None]
    m = len(ps)
    cut = bh_threshold([x for _, x in known], q, m)
    qs = dict(zip([i for i, _ in known], bh_qvalues([x for _, x in known], m=m)))
    qv = qs.get(idx)
    num = {"q": qv, "cut": cut, "m": m}
    if mine is None or qv is None:
        return Step(False, f"no p-value (BH over {m})", num)
    return Step(qv <= q, f"q {qv:.3g} {'≤' if qv <= q else '>'} {q:g} (BH over {m} tests)", num)


@method("neighbours")
def neighbours(s, p, ctx) -> Step:
    """A tuned value's neighbours (±1 step) and the parent's value all have E > 0, so it isn't a lucky spike.
    ctx.neighbours = [(label, E or None when it didn't run)], ctx.parent_e; passes when nothing was tuned."""
    if not ctx.get("tuned"):
        return Step(True, "no tuned param")
    bad = [f"{lab} E {_r(e)}" for lab, e in ctx.get("neighbours") or [] if e is None or e <= 0]
    if (ctx.get("parent_e") or 0) <= 0:
        bad.append(f"the parent's value E {_r(ctx.get('parent_e'))}")
    return Step(not bad, "neighbours positive" if not bad else "neighbours not positive: " + "; ".join(bad))


@method("oos")
def oos(s, p, ctx) -> Step:
    """Out of sample vs the base: E at least `min_e_improvement_r` better, at least `min_trade_ratio` of its
    trades, drawdown at most `max_dd_worsening` worse."""
    a, b = s.stats(), s.base.stats() if s.base else {"e": None, "n": 0, "max_dd_r": 0.0}
    imp, ratio_, worse = float(p["min_e_improvement_r"]), float(p["min_trade_ratio"]), float(p["max_dd_worsening"])
    dd_a, dd_b = -(a["max_dd_r"] or 0.0), -(b["max_dd_r"] or 0.0)
    bad = []
    if a["e"] is None or b["e"] is None or a["e"] < b["e"] + imp:
        bad.append(f"E {_r(b['e'])}→{_r(a['e'])} (needs +{imp:.2f})")
    if a["n"] < ratio_ * b["n"]:
        bad.append(f"trades {a['n']} < {ratio_:.0%} of {b['n']}")
    if dd_a > (1 + worse) * dd_b + 1e-9:
        bad.append(f"drawdown {dd_a:.1f}R vs {dd_b:.1f}R")
    num = {"e_new": a["e"], "e_base": b["e"], "n_new": a["n"], "n_base": b["n"], "dd_new": dd_a, "dd_base": dd_b}
    return Step(not bad, "; ".join(bad) if bad else f"E {_r(b['e'])}→{_r(a['e'])}", num)


@method("folds")
def folds(s, p, ctx) -> Step:
    """Walk-forward folds: at least `k` of the folds passed out of sample (ctx.folds = [True/False per fold],
    each fold's test already run with an embargo gap at its boundary; López de Prado 2018)."""
    fs = list(ctx.get("folds") or [])
    k = int(p["k"])
    good = sum(1 for f in fs if f)
    return Step(good >= k, f"{good} of {len(fs)} folds" + ("" if good >= k else f" < {k}"), {"folds_ok": good})


@method("halving")
def halving(s, p, ctx) -> Step:
    """Successive halving's cut (Jamieson & Talwalkar 2016): of ctx.of candidates ranked on the short window
    (ctx.rank, 0 = best), the best ceil(of / eta), at least `min_keep`, go on."""
    keep = keep_count(int(ctx["of"]), float(p["eta"]), int(p.get("min_keep", 1)))
    r = int(ctx["rank"])
    return Step(r < keep, f"rank {r + 1} of {ctx['of']} (keep {keep})", {"keep": keep})


def keep_count(n: int, eta: float, min_keep: int) -> int:
    return min(n, max(min_keep, math.ceil(n / max(eta, 1.0))))


@method("drawdown")
def drawdown(s, p, ctx) -> Step:
    """The sample's drawdown reached `r` (a negative number of R)."""
    dd = s.stats()["max_dd_r"]
    ok = dd is not None and s.n > 0 and dd <= float(p["r"])
    return Step(ok, f"drawdown {dd:.1f}R" if dd is not None else "no drawdown", {"max_dd_r": dd})


@method("bootstrap_better")
def bootstrap_better(s, p, ctx) -> Step:
    """P(E_sample > E_base) ≥ `p` by a day-cluster bootstrap, and the sample's E is higher."""
    from ...evolver.stats import p_better
    if s.base is None:
        return Step(False, "no base")
    new = list(zip(s.days, s.values))
    old = list(zip(s.base.days, s.base.values))
    d = s.stats()["e"] - s.base.stats()["e"] if s.n and s.base.n else None
    if d is None or d <= 0:
        return Step(False, f"d {_r(d)}R", {"d": d})
    pb = p_better(new, old, int(p.get("samples", 5000)))
    ok = pb is not None and pb >= float(p["p"])
    return Step(ok, f"P(better) {pb:.2f}" if pb is not None else "P(better) -", {"p_better": pb, "d": d})


@method("any")
def any_(s, p, ctx) -> Step:
    """Passes when one of its sub-steps passes (e.g. retire: E clearly < 0, or the drawdown limit)."""
    whys, waiting = [], False
    for meth, params in p["steps"]:
        res, why, _ = run_steps([(meth, params)], s, ctx)
        if res == "pass":
            return Step(True, why)
        waiting |= res == "continue"
        whys.append(why)
    return Step(None if waiting else False, " / ".join(w for w in whys if w))
