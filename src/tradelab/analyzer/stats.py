"""The numbers every report and the panel share: expectancy, a day-clustered confidence interval, PF, drawdown.

Episodes, not bars, are the unit (docs/EVOLUTION.md): trades that close on the same UTC day share the same
market, so they are not independent. The standard error is clustered by that day (the CR1 sandwich
estimator), and the interval uses Student's t with (days - 1) degrees of freedom. With one trading day there
is no interval at all. Below MIN_TRADES nothing is concluded: the numbers are shown, the verdicts are not.
"""
from __future__ import annotations

import math
from statistics import NormalDist

MIN_TRADES = 100          # nothing is concluded below this (docs/EVOLUTION.md §3)
RETIRE_MIN = 30           # retirement looks at the upper 90% bound from 30 trades on (§4 step 6)
CONF = 0.90               # every interval and verdict (owner 2026-09-30: 90% is enough for development)
Z = NormalDist().inv_cdf(0.5 + CONF / 2)   # 1.645: the per-trade (iid) half-width where days aren't known


def _t_within(t: float, df: int) -> float:
    """P(|T| <= t) for Student's t with integer df, in closed form (Abramowitz & Stegun 26.7.3 / 26.7.4)."""
    th = math.atan(t / math.sqrt(df))
    s, c2 = math.sin(th), math.cos(th) ** 2
    if df % 2:
        term = acc = math.cos(th) if df > 1 else 0.0
        for k in range(1, (df - 1) // 2):
            term *= c2 * (2 * k) / (2 * k + 1)
            acc += term
        return 2 / math.pi * (th + s * acc)
    term = acc = 1.0
    for k in range(1, df // 2):
        term *= c2 * (2 * k - 1) / (2 * k)
        acc += term
    return s * acc


def t_quantile(p: float, df: float) -> float:
    """Student's t quantile for p > 0.5 (no scipy): the exact distribution by bisection up to 1000 degrees of
    freedom (clusters are days, so df is whole), Cornish-Fisher above (error < 1e-6 there)."""
    if df <= 0:
        return math.nan
    df = round(df)
    if df <= 1000:
        target, lo, hi = 2 * p - 1, 0.0, 1.0
        while _t_within(hi, df) < target:
            hi *= 2
        for _ in range(60):
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if _t_within(mid, df) < target else (lo, mid)
        return (lo + hi) / 2
    z = NormalDist().inv_cdf(p)
    g1 = (z ** 3 + z) / 4
    g2 = (5 * z ** 5 + 16 * z ** 3 + 3 * z) / 96
    g3 = (3 * z ** 7 + 19 * z ** 5 + 17 * z ** 3 - 15 * z) / 384
    g4 = (79 * z ** 9 + 776 * z ** 7 + 1482 * z ** 5 - 1920 * z ** 3 - 945 * z) / 92160
    return z + g1 / df + g2 / df ** 2 + g3 / df ** 3 + g4 / df ** 4


def clustered_se(rs: list[float], groups: list) -> tuple[float | None, int]:
    """(standard error of the mean, number of clusters), clustered by `groups` (CR1); None below 2 clusters."""
    n = len(rs)
    if n == 0:
        return None, 0
    mean = sum(rs) / n
    sums: dict = {}
    for r, g in zip(rs, groups):
        sums[g] = sums.get(g, 0.0) + (r - mean)
    k = len(sums)
    if k < 2:
        return None, k
    var = k / (k - 1) * sum(u * u for u in sums.values()) / (n * n)
    return math.sqrt(var), k


def p_two_sided(t: float, df: int) -> float:
    """P(|T| >= |t|) for Student's t with df degrees of freedom (the normal above 1000); 1.0 when undefined."""
    if not math.isfinite(t) or df < 1:
        return 1.0
    if df > 1000:
        return 2 * (1 - NormalDist().cdf(abs(t)))
    return max(0.0, 1.0 - _t_within(abs(t), df))


def bh_qvalues(pvalues: list[float], m: int | None = None) -> list[float]:
    """Benjamini-Hochberg adjusted p-values (q) in the input order, over `m` tests (default: len); tests beyond
    the list (tried before, or not run yet) count as p = 1, so a small batch can't pass on a small total."""
    k = len(pvalues)
    m = max(m or k, k)
    order = sorted(range(k), key=lambda i: pvalues[i])
    q = [1.0] * k
    best = 1.0
    for rank in range(k, 0, -1):
        i = order[rank - 1]
        best = min(best, pvalues[i] * m / rank)
        q[i] = min(1.0, best)
    return q


def interval(mean: float, se: float | None, clusters: int, conf: float) -> tuple[float | None, float | None]:
    if se is None or clusters < 2:
        return None, None
    h = t_quantile(0.5 + conf / 2, clusters - 1) * se
    return mean - h, mean + h


def max_drawdown(rs: list[float]) -> float:
    """The deepest fall of the cumulative R curve from its running peak (0 or negative)."""
    peak = cum = dd = 0.0
    for r in rs:
        cum += r
        peak = max(peak, cum)
        dd = min(dd, cum - peak)
    return dd


def profit_factor(rs: list[float]) -> float | None:
    won = sum(r for r in rs if r > 0)
    lost = -sum(r for r in rs if r < 0)
    return won / lost if lost > 0 else None


def breakeven_wr(rs: list[float]) -> float | None:
    """The win rate (%) at which these wins and losses earn 0: average loss / (average win + average loss). A win
    rate is worth something only above it (owner, 2026-10-18: a 70% winner with 1R targets and 3R stops loses)."""
    won = [r for r in rs if r > 0]
    lost = [-r for r in rs if r < 0]
    if not won or not lost:
        return 0.0 if won else None
    w, l = sum(won) / len(won), sum(lost) / len(lost)
    return 100.0 * l / (w + l)


def summarize(rs: list[float], days: list | None = None) -> dict:
    """Metrics of R results in time order. `days` = the cluster of each trade (its UTC exit day); without it
    every trade is its own cluster (backtest cells that only report R per trade)."""
    n = len(rs)
    if n == 0:
        return {"n": 0, "wins": 0, "win_rate": None, "be_wr": None, "e": None, "sd": None, "se": None, "days": 0, "ci_lo": None,
                "ci_hi": None, "ci90_lo": None, "ci90_hi": None, "pf": None, "max_dd_r": 0.0, "e30": None,
                "total_r": 0.0, "conclusive": False}
    days = days if days is not None else list(range(n))
    e = sum(rs) / n
    sd = math.sqrt(sum((r - e) ** 2 for r in rs) / (n - 1)) if n > 1 else None
    se, k = clustered_se(rs, days)
    lo, hi = interval(e, se, k, CONF)
    lo90, hi90 = interval(e, se, k, 0.90)
    wins = sum(1 for r in rs if r > 0)
    return {"n": n, "wins": wins, "win_rate": 100.0 * wins / n, "be_wr": breakeven_wr(rs), "e": e, "sd": sd, "se": se, "days": k,
            "ci_lo": lo, "ci_hi": hi, "ci90_lo": lo90, "ci90_hi": hi90, "pf": profit_factor(rs),
            "max_dd_r": max_drawdown(rs), "e30": sum(rs[-30:]) / 30 if n >= 30 else None, "total_r": sum(rs),
            "conclusive": n >= MIN_TRADES}


def verdict(s: dict) -> str:
    """FAV / AVOID / OPEN from a summary: the gates decide.verdict and decide.verdict_avoid of
    control/evidence.yaml (from 100 trades, the whole 90% interval above / below 0; docs/EVIDENCE.md)."""
    if not s.get("n") or s.get("se") is None:
        return "OPEN"
    from ..evidence import Sample, gate
    smp = Sample.measured(s["n"], s.get("e"), s["se"], s.get("days") or s["n"], s.get("sd"), s.get("max_dd_r"))
    if gate("decide.verdict").test(smp, record=False):
        return "FAV"
    return "AVOID" if gate("decide.verdict_avoid").test(smp, record=False) else "OPEN"


def rnd(x, d: int = 2):
    return None if x is None or (isinstance(x, float) and not math.isfinite(x)) else round(x, d)
