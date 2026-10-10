"""The evidence system's statistics (docs/EVIDENCE.md §4). Pure functions, no I/O.

Episodes, not bars: every estimate is clustered by its day key (the CR1 sandwich of analyzer.stats), and the
degrees of freedom are (days - 1).
"""
from __future__ import annotations

import math
from itertools import combinations
from statistics import NormalDist

from ..analyzer.stats import _t_within, clustered_se, t_quantile

N01 = NormalDist()
EULER = 0.5772156649015329


def p_greater(t: float, df: int) -> float:
    """One-sided P(T >= t) for Student's t with `df` degrees of freedom (the normal above 1000)."""
    if df < 1 or not math.isfinite(t):
        return 1.0 if not math.isfinite(t) or t <= 0 else 0.0
    tail = (1 - N01.cdf(abs(t))) if df > 1000 else (1 - _t_within(abs(t), df)) / 2
    return tail if t > 0 else 1 - tail


def mean_se(values: list[float], days: list | None) -> tuple[float | None, float | None, int]:
    """(mean, day-clustered SE, clusters); every value its own cluster without days."""
    n = len(values)
    if n == 0:
        return None, None, 0
    days = days if days is not None else list(range(n))
    se, k = clustered_se(values, days)
    return sum(values) / n, se, k


def paired_difference(a: list[float], a_days: list, b: list[float], b_days: list, conf: float = 0.90) -> dict:
    """mean(a) - mean(b) over the same period: {d, se, days, p, lo, hi}. The standard error is clustered by day
    across both samples (their covariance counts: two variants trading the same days share their market), the
    interval is two-sided at `conf` with (days - 1) degrees of freedom, and p is one-sided (a better)."""
    na, nb = len(a), len(b)
    if na < 2 or nb < 2:
        return {"d": None, "se": None, "days": 0, "p": None, "lo": None, "hi": None}
    ma, mb = sum(a) / na, sum(b) / nb
    ua: dict = {}
    ub: dict = {}
    for g, r in zip(a_days, a):
        ua[g] = ua.get(g, 0.0) + (r - ma)
    for g, r in zip(b_days, b):
        ub[g] = ub.get(g, 0.0) + (r - mb)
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
    h = t_quantile(0.5 + conf / 2, k - 1) * se
    return {"d": d, "se": se, "days": k, "p": p_greater(d / se, k - 1), "lo": d - h, "hi": d + h}


def bh_threshold(pvalues: list[float], q: float, m: int | None = None) -> float:
    """Benjamini-Hochberg at level q over m tests (default: the p-values given): the largest p-value that is
    still a discovery (-1 = none)."""
    ps = sorted(p for p in pvalues if p is not None)
    m = max(m or len(ps), len(ps))
    best = -1.0
    for k, p in enumerate(ps, 1):
        if p <= q * k / m:
            best = p
    return best


# ---------------- sequential: always-valid confidence sequences ----------------
def cs_halfwidth(se: float, k: int, alpha: float, t_star: float = 100.0) -> float:
    """Half-width of a two-sided (1 - alpha) asymptotic confidence sequence after k clusters, for an estimate
    with standard error `se` (Waudby-Smith, Arbour, Sinha, Kennedy & Ramdas 2021, the normal mixture of
    Robbins; Howard et al. 2021). It holds at every k at once, so it may be checked after every day. rho is
    tuned to be tightest near k = t_star."""
    if k < 2 or se is None:
        return math.inf
    sigma = se * math.sqrt(k)
    rho2 = (-2 * math.log(alpha) + math.log(-2 * math.log(alpha) + 1)) / t_star
    a = k * rho2 + 1
    return sigma * math.sqrt(2 * a / (k * k * rho2) * math.log(math.sqrt(a) / alpha))


# ---------------- online FDR: LORD++ ----------------
LORD_C = 0.07720838                                   # Javanmard & Montanari's gamma, as in the onlineFDR package


def lord_gamma(j: int) -> float:
    """gamma_j, a non-increasing sequence summing to 1 (j = 1, 2, ...)."""
    return LORD_C * math.log(max(j, 2)) / (j * math.exp(math.sqrt(math.log(j)))) if j >= 1 else 0.0


def lord_levels(ps: list[float | None], can: list[bool], alpha: float, w0: float) -> tuple[list[float], list[bool]]:
    """LORD++ (Ramdas, Yang, Wainwright & Jordan 2017) over a stream of tests in time order: the level alpha_t
    of each test and whether it is a discovery. A test with `can` False (or p None) spends its level but can't
    be a discovery. FDR <= alpha at every time, and each discovery earns back wealth for the tests after it."""
    levels, found, taus = [], [], []
    for t, (p, c) in enumerate(zip(ps, can), 1):
        a = lord_gamma(t) * w0
        if taus:
            a += (alpha - w0) * lord_gamma(t - taus[0])
            a += alpha * sum(lord_gamma(t - tau) for tau in taus[1:])
        levels.append(a)
        hit = bool(c) and p is not None and p <= a
        found.append(hit)
        if hit:
            taus.append(t)
    return levels, found


# ---------------- proportions ----------------
def _binom_cdf(k: int, n: int, p: float) -> float:
    return sum(math.comb(n, i) * p ** i * (1 - p) ** (n - i) for i in range(0, k + 1))


def clopper_pearson(k: int, n: int, conf: float) -> tuple[float, float]:
    """One-sided exact bounds (lower, upper) of a proportion k/n, each at `conf`."""
    if n == 0:
        return 0.0, 1.0

    def solve(f, lo=0.0, hi=1.0):
        for _ in range(60):
            mid = (lo + hi) / 2
            if f(mid):
                hi = mid
            else:
                lo = mid
        return (lo + hi) / 2
    a = 1 - conf
    upper = 1.0 if k == n else solve(lambda p: _binom_cdf(k, n, p) <= a)
    lower = 0.0 if k == 0 else solve(lambda p: 1 - _binom_cdf(k - 1, n, p) >= a)
    return lower, upper


# ---------------- the holdout exam ----------------
def moments(values: list[float]) -> tuple[float, float, float, float]:
    """(mean, sd, skewness, kurtosis (not excess)) of a sample."""
    n = len(values)
    m = sum(values) / n
    var = sum((x - m) ** 2 for x in values) / n
    sd = math.sqrt(var)
    if sd == 0:
        return m, 0.0, 0.0, 3.0
    g3 = sum((x - m) ** 3 for x in values) / n / sd ** 3
    g4 = sum((x - m) ** 4 for x in values) / n / sd ** 4
    return m, math.sqrt(var * n / (n - 1)) if n > 1 else sd, g3, g4


def expected_max_sr(n_trials: int, var_sr: float) -> float:
    """The Sharpe the best of n_trials unskilled strategies reaches by luck (Bailey & López de Prado 2014)."""
    if n_trials <= 1 or var_sr <= 0:
        return 0.0
    return math.sqrt(var_sr) * ((1 - EULER) * N01.inv_cdf(1 - 1 / n_trials)
                                + EULER * N01.inv_cdf(1 - 1 / (n_trials * math.e)))


def deflated_sharpe(values: list[float], n_trials: int, var_sr: float | None) -> dict:
    """The Deflated Sharpe Ratio: P(the true per-trade Sharpe > the best-of-n luck level), correcting for the
    number of trials, the sample length, skewness and fat tails. var_sr: the variance of the trials' Sharpe
    estimates (None: the null's 1 / (T - 1))."""
    t = len(values)
    if t < 3:
        return {"dsr": None, "sr": None, "sr0": None, "trials": n_trials}
    m, sd, g3, g4 = moments(values)
    if sd == 0:
        return {"dsr": 1.0 if m > 0 else 0.0, "sr": None, "sr0": None, "trials": n_trials}
    sr = m / sd
    v = var_sr if var_sr and var_sr > 0 else 1 / (t - 1)
    sr0 = expected_max_sr(n_trials, v)
    den = 1 - g3 * sr + (g4 - 1) / 4 * sr * sr
    z = (sr - sr0) * math.sqrt(t - 1) / math.sqrt(max(den, 1e-12))
    return {"dsr": N01.cdf(z), "sr": sr, "sr0": sr0, "trials": n_trials, "skew": g3, "kurt": g4}


PBO_MAX_BLOCKS = 16          # C(16, 8) = 12,870 splits (the paper's S = 16); C(36, 18) would be 9 billion


def _group(v: list[float], k: int) -> list[float]:
    """`v` (one value per month) as k contiguous blocks of nearly equal length, each its mean."""
    n, out, i = len(v), [], 0
    for j in range(k):
        size = n // k + (1 if j < n % k else 0)
        out.append(sum(v[i:i + size]) / size)
        i += size
    return out


def pbo(matrix: dict[str, list[float]], blocks: int | None = None) -> dict:
    """The Probability of Backtest Overfitting by combinatorially symmetric cross-validation (Bailey, Borwein,
    López de Prado & Zhu 2017). matrix = {variant: [performance per time block]} (same blocks for all). For every
    half of the blocks as in-sample, the in-sample best variant's rank out of sample; PBO = the share of splits
    where it lands in the bottom half (logit <= 0). More than `blocks` (default 16) months are merged into that
    many contiguous blocks, so the number of splits stays bounded (T-15: a 36-month window)."""
    names = list(matrix)
    if len(names) < 2:
        return {"pbo": None, "why": "fewer than 2 variants", "splits": 0, "variants": len(names)}
    n = min(len(v) for v in matrix.values())
    s = min(n, blocks or PBO_MAX_BLOCKS)
    s -= s % 2
    if s < 4:
        return {"pbo": None, "why": f"{s} time blocks (needs 4)", "splits": 0, "variants": len(names)}
    cols = {k: _group(v[:n], s) for k, v in matrix.items()}
    below, splits, logits = 0, 0, []
    for ins in combinations(range(s), s // 2):
        outs = [i for i in range(s) if i not in ins]
        perf_in = {k: sum(v[i] for i in ins) / len(ins) for k, v in cols.items()}
        perf_out = {k: sum(v[i] for i in outs) / len(outs) for k, v in cols.items()}
        best = max(names, key=lambda k: (perf_in[k], k))
        rank = 1 + sum(1 for k in names if perf_out[k] < perf_out[best])      # 1 = worst out of sample
        w = rank / (len(names) + 1)
        lam = math.log(w / (1 - w))
        logits.append(lam)
        below += lam <= 0
        splits += 1
    return {"pbo": below / splits, "splits": splits, "variants": len(names), "blocks": s,
            "median_logit": sorted(logits)[len(logits) // 2]}


def direction_placebo(pairs: list[tuple[float, float]], draws: int = 2000, seed: int = 0) -> dict:
    """The random-direction placebo (tools audit A-26): `pairs` = (R as traded, R of the same signal traded the
    other way with the same distances), one per signal both took. Each draw takes one of the two at random for
    every signal (a coin per signal: the strategy's timing, a random direction); p = (1 + draws whose mean R is
    at least the real one) / (draws + 1), one-sided. A real direction edge has a small p; p near 0.5 = the
    direction carries nothing beyond when the strategy trades (a paired sign-flip permutation test)."""
    import numpy as np
    n = len(pairs)
    if n == 0:
        return {"n": 0, "real": None, "flipped": None, "median": None, "p95": None, "p": None, "draws": draws}
    a = np.array([p[0] for p in pairs], dtype=float)
    b = np.array([p[1] for p in pairs], dtype=float)
    real = float(a.mean())
    rng = np.random.default_rng(seed)
    means = np.empty(draws)
    for i in range(0, draws, 200):                              # in blocks: a 10-year track has ~2,500 signals
        k = min(200, draws - i)
        pick = rng.random((k, n)) < 0.5
        means[i:i + k] = np.where(pick, a, b).mean(axis=1)
    beaten = int(np.sum(means >= real - 1e-12))
    return {"n": n, "real": round(real, 4), "flipped": round(float(b.mean()), 4),
            "median": round(float(np.median(means)), 4), "p95": round(float(np.quantile(means, 0.95)), 4),
            "p": round((1 + beaten) / (draws + 1), 4), "draws": draws}


def timing_placebo(real: dict[str, list[float]], pool: dict[str, list[float]], draws: int = 2000,
                   seed: int = 0) -> dict:
    """The random-moment placebo: does a version's entry moment beat entering at any moment its filters allow?
    `real` = its trades' R per track, `pool` = the R of the same version entering whenever it is flat and its
    filters pass (the `anytime` twin: the same filters, stop, target and exits), per track. Each draw takes, on
    every track, as many trades from the pool as the version took there (without replacement; with it when the
    pool is smaller), so the symbol and timeframe mix is kept; p = (1 + draws whose mean R is at least the real
    one) / (draws + 1), one-sided. A long-only version in a market that rose beats the direction placebo by the
    drift alone; this one asks whether its trigger adds anything to that drift."""
    import numpy as np
    tracks = [k for k, v in real.items() if v and pool.get(k)]
    n = sum(len(real[k]) for k in tracks)
    m = sum(len(pool[k]) for k in tracks)
    if n == 0:
        return {"n": 0, "pool": m, "real": None, "anytime": None, "median": None, "p95": None, "p": None,
                "draws": draws}
    rng = np.random.default_rng(seed)
    sums = np.zeros(draws)
    for k in tracks:
        a, size = np.asarray(pool[k], dtype=float), len(real[k])
        for i in range(0, draws, 200):                          # in blocks: a 10-year pool has thousands of trades
            k_ = min(200, draws - i)
            if len(a) >= size:
                idx = np.argsort(rng.random((k_, len(a))), axis=1)[:, :size]
            else:
                idx = rng.integers(0, len(a), (k_, size))
            sums[i:i + k_] += a[idx].sum(axis=1)
    means = sums / n
    rmean = float(sum(sum(real[k]) for k in tracks) / n)
    beaten = int(np.sum(means >= rmean - 1e-12))
    return {"n": n, "pool": m, "real": round(rmean, 4),
            "anytime": round(float(sum(sum(pool[k]) for k in tracks) / m), 4),
            "median": round(float(np.median(means)), 4), "p95": round(float(np.quantile(means, 0.95)), 4),
            "p": round((1 + beaten) / (draws + 1), 4), "draws": draws}
