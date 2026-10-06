"""The evolver's statistics (docs/EVOLUTION.md): the evidence rule, the difference of two variants' E, the
Benjamini-Hochberg correction over every variant ever tried, and the bootstrap for promotion.

Episodes, not bars, are the unit: trades are clustered by their UTC exit day (analyzer.stats). Two variants
backtested on the same days share their market, so their difference is measured with the day-clustered
covariance of the two means (CR1 sandwich over the stacked means): a filter that removes a few trades gives a
small, honest standard error, and two unrelated noise runs give a large one.
"""
from __future__ import annotations

import math
from statistics import NormalDist

import numpy as np

from ..analyzer.stats import CONF, _t_within, summarize, t_quantile


def pooled(trades: list[tuple[str, float]]) -> dict:
    """analyzer.stats.summarize over [(exit ISO time, R)] in time order, clustered by exit day, plus the
    90% interval's half-width (`half`) and the drawdown as a positive number (`dd`)."""
    trades = sorted(trades)
    s = summarize([r for _, r in trades], [t[:10] for t, _ in trades])
    s["half"] = None if s["ci_hi"] is None else s["ci_hi"] - s["e"]
    s["dd"] = -s["max_dd_r"]
    return s


def resolves(s: dict, min_n: int) -> bool:
    """The evidence rule: at least `min_n` trades on the parent. The owner dropped the precision gate (the 95%
    half-width of E ≤ 0.1R) on 2026-09-30: whether a change helps is judged by the paired difference, BH, OOS
    and the holdout, at 90% confidence."""
    return s["n"] >= min_n


def p_greater(t: float, df: int) -> float:
    """One-sided P(T >= t) for Student's t with `df` degrees of freedom (the normal above 1000)."""
    if df < 1 or not math.isfinite(t):
        return 1.0 if not math.isfinite(t) or t <= 0 else 0.0
    tail = (1 - NormalDist().cdf(abs(t))) if df > 1000 else (1 - _t_within(abs(t), df)) / 2
    return tail if t > 0 else 1 - tail


def difference(new: list[tuple[str, float]], old: list[tuple[str, float]]) -> dict:
    """E(new) - E(old) per trade over the same period: {d, se, days, p, lo, hi}. The standard error is clustered
    by exit day across both variants (their covariance counts), the interval is 90% (CONF) with (days - 1) degrees of
    freedom, and p is one-sided (new better). se and p are None when there is too little to measure."""
    na, nb = len(new), len(old)
    if na < 2 or nb < 2:
        return {"d": None, "se": None, "days": 0, "p": None, "lo": None, "hi": None}
    ma, mb = sum(r for _, r in new) / na, sum(r for _, r in old) / nb
    ua: dict[str, float] = {}
    ub: dict[str, float] = {}
    for t, r in new:
        ua[t[:10]] = ua.get(t[:10], 0.0) + (r - ma)
    for t, r in old:
        ub[t[:10]] = ub.get(t[:10], 0.0) + (r - mb)
    days = set(ua) | set(ub)
    k = len(days)
    d = ma - mb
    if k < 2:
        return {"d": d, "se": None, "days": k, "p": None, "lo": None, "hi": None}
    c = k / (k - 1)
    va = c * sum(u * u for u in ua.values()) / (na * na)
    vb = c * sum(u * u for u in ub.values()) / (nb * nb)
    cov = c * sum(ua.get(g, 0.0) * ub.get(g, 0.0) for g in days) / (na * nb)
    se = math.sqrt(max(va + vb - 2 * cov, 0.0))
    if se == 0:
        return {"d": d, "se": 0.0, "days": k, "p": 0.0 if d > 0 else 1.0, "lo": d, "hi": d}
    h = t_quantile(0.5 + CONF / 2, k - 1) * se
    return {"d": d, "se": se, "days": k, "p": p_greater(d / se, k - 1), "lo": d - h, "hi": d + h}


def bh_threshold(pvalues: list[float], q: float) -> float:
    """Benjamini-Hochberg at level q: the largest p-value that is still a discovery (-1 = none)."""
    ps = sorted(p for p in pvalues if p is not None)
    m = len(ps)
    best = -1.0
    for k, p in enumerate(ps, 1):
        if p <= q * k / m:
            best = p
    return best


def p_better(new: list[tuple[str, float]], old: list[tuple[str, float]], samples: int, seed: int = 7) -> float | None:
    """P(E_new > E_old) by a day-cluster bootstrap of each variant (docs/EVOLUTION.md §4 step 6)."""
    rng = np.random.default_rng(seed)

    def draws(trades):
        days: dict[str, list[float]] = {}
        for t, r in trades:
            days.setdefault(t[:10], []).append(r)
        if len(days) < 2:
            return None
        sums = np.array([sum(v) for v in days.values()])
        counts = np.array([len(v) for v in days.values()], dtype=np.float64)
        idx = rng.integers(0, len(sums), size=(samples, len(sums)))
        return sums[idx].sum(axis=1) / counts[idx].sum(axis=1)

    a, b = draws(new), draws(old)
    if a is None or b is None:
        return None
    return float(np.mean(a > b))


def plateau(finalist_e: float | None, neighbour_es: list[float | None]) -> float | None:
    """The plateau score (tools audit A-27; CyberTraderX/overfit-detector `params.py` `parameter_stability`, MIT,
    the idea adapted): the mean E of the finalist's grid neighbours over the finalist's own E. >= 0.7 = a plateau
    (the neighbours earn most of what it earns), below = a spike. None when it can't be measured (no valid
    neighbour, or the finalist's E isn't above 0)."""
    es = [e for e in neighbour_es if e is not None]
    if not es or finalist_e is None or finalist_e <= 0:
        return None
    return (sum(es) / len(es)) / finalist_e


def spearman(xs: list[float], ys: list[float]) -> float | None:
    """Spearman's rank correlation of paired values (average ranks for ties); None with fewer than 3 pairs or
    no spread. Used to ask whether a search's in-sample ranking holds out of sample (>= 0.5: it holds)."""
    if len(xs) != len(ys) or len(xs) < 3:
        return None

    def ranks(v):
        order = sorted(range(len(v)), key=lambda i: v[i])
        r = [0.0] * len(v)
        i = 0
        while i < len(order):
            j = i
            while j + 1 < len(order) and v[order[j + 1]] == v[order[i]]:
                j += 1
            for k in range(i, j + 1):
                r[order[k]] = (i + j) / 2 + 1
            i = j + 1
        return r

    a, b = ranks(xs), ranks(ys)
    ma, mb = sum(a) / len(a), sum(b) / len(b)
    sab = sum((x - ma) * (y - mb) for x, y in zip(a, b))
    saa, sbb = sum((x - ma) ** 2 for x in a), sum((y - mb) ** 2 for y in b)
    if saa == 0 or sbb == 0:
        return None
    return sab / (saa * sbb) ** 0.5
