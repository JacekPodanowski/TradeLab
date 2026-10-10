"""Meta-labelling: a second, shallow model that learns which of a strategy's own trades to skip (T-79, I-019).

The strategy says when and which way; this model only says "take it" or "skip it" (López de Prado 2018, ch. 3.6).
A skipped trade saves its whole round trip, so a model that finds the losing trades adds their R back. It is
tested as a research job (`job: metalabel`, research/jobs.py) before anything trades it:

    features   per trade, from what was known when it opened (bars closed by then, trades exited by then):
               side, hour and weekday of the entry, volatility (ATR 14 / ATR 100), where the last close stands in
               the last 20 and 100 bars' range, the trend (close - SMA 50 in ATRs), the last bar's body (in ATRs),
               and the mean R of the track's last 5 trades already closed; every location feature is turned to the
               trade's side (1 = the best place for a long, the worst for a short is 0)
    model      bagged regression trees on R, depth 2, a leaf at least 5% of the training trades (30 at least),
               30 trees, a fixed seed: shallow on purpose; nothing is tuned, so nothing is fitted to the answer
    decision   skip a trade when the model expects it to lose (predicted mean R < 0)
    folds      the trades are cut into 6 groups of equal time (evolver/cpcv.py); every group is judged by a model
               trained on the other groups' trades, purged (a training trade whose span touches the group goes) and
               embargoed (5 days after it): every trade judged once, out of sample -> the kept and skipped trades
    paths      the same on every 2 of the 6 groups (CPCV: 15 splits, 5 paths, each covering the whole window once):
               the share of paths on which the kept trades' total R beats all the trades' (the filter adds R)

The job's verdict (research/jobs.py): the skipped trades must lose beyond the noise (the gate decide.verdict_avoid:
100 trades and a 90% interval wholly below 0), so removing them earns. A model trained on fewer than 100 trades
judges nothing (its group's trades are all kept). Pure functions over plain lists and numpy arrays; the features
are computed in the worker that ran the backtest (backtest.run.backtest(features=True) -> trade_features()).
"""
from __future__ import annotations

import math
from bisect import bisect_right
from datetime import datetime, timedelta, timezone
from itertools import combinations
from math import comb

import numpy as np

from ..evolver.cpcv import _group_of, groups, purged

UTC = timezone.utc
FEATURES = ["side", "hour", "weekday", "vol", "range20", "range100", "trend", "body", "recent"]
WARM_BARS = 300                        # bars loaded before the period: ATR 100, SMA 50 and the 100-bar range
MIN_TRAIN = 100                        # a model needs this many training trades, else its group keeps every trade
N_GROUPS, K_TEST, EMBARGO_DAYS = 6, 2, 5
DEPTH, TREES, LEAF_SHARE, LEAF_MIN, SEED = 2, 30, 0.05, 30, 7


# ---------------- features ----------------
def _rows(bars) -> np.ndarray:
    """Bars as an (n, 6) array [open time (unix s), open, high, low, close, volume]."""
    if isinstance(bars, np.ndarray):
        return bars.reshape(-1, 6) if bars.size else np.zeros((0, 6))
    return np.array([[b.time.timestamp(), b.open, b.high, b.low, b.close, b.volume] for b in bars or []],
                    dtype=float).reshape(-1, 6)


def _rolling_mean(x: np.ndarray, n: int) -> np.ndarray:
    """The mean of x[i-n+1 .. i] at every i (NaN before n values)."""
    out = np.full(len(x), np.nan)
    if len(x) >= n:
        c = np.cumsum(np.insert(x, 0, 0.0))
        out[n - 1:] = (c[n:] - c[:-n]) / n
    return out


def _rolling(x: np.ndarray, n: int, fn) -> np.ndarray:
    out = np.full(len(x), np.nan)
    if len(x) >= n:
        w = np.lib.stride_tricks.sliding_window_view(x, n)
        out[n - 1:] = fn(w, axis=1)
    return out


def features(bars, tf_minutes: int, trades: list) -> list[list[float] | None]:
    """One feature vector (FEATURES) per trade row [open ISO, exit ISO, side, r, ...] of one track, from the
    track's bars (rows or Bars, oldest first, the warm-up included); None where the history is too short. Only bars
    closed when the trade opened count (a bar's open time + its length <= the entry), so a stop entry filled
    inside a bar never sees that bar."""
    a = _rows(bars)
    if not len(a):
        return [None] * len(trades)
    t, o, h, lo, c = a[:, 0], a[:, 1], a[:, 2], a[:, 3], a[:, 4]
    prev = np.insert(c[:-1], 0, c[0])
    tr = np.maximum(h - lo, np.maximum(np.abs(h - prev), np.abs(lo - prev)))
    atr14, atr100 = _rolling_mean(tr, 14), _rolling_mean(tr, 100)
    sma50 = _rolling_mean(c, 50)
    hi20, lo20 = _rolling(h, 20, np.max), _rolling(lo, 20, np.min)
    hi100, lo100 = _rolling(h, 100, np.max), _rolling(lo, 100, np.min)
    closes = t + tf_minutes * 60
    done = sorted((datetime.fromisoformat(str(x[1])).timestamp(), float(x[3])) for x in trades)   # (exit, R)
    exits = [x for x, _ in done]
    out = []
    for row in trades:
        ot = datetime.fromisoformat(str(row[0])).timestamp()
        s = -1.0 if str(row[2]).lower() in ("short", "-1", "-1.0", "sell") else 1.0
        i = int(np.searchsorted(closes, ot, "right")) - 1        # the last bar closed by the entry
        past = [r for _, r in done[max(0, bisect_right(exits, ot) - 5):bisect_right(exits, ot)]]
        if i < 0 or not np.isfinite(atr100[i]) or not np.isfinite(sma50[i]) or atr14[i] <= 0 or atr100[i] <= 0:
            out.append(None)
            continue

        def pos(top, bot):
            p = 0.5 if top <= bot else (c[i] - bot) / (top - bot)
            return float(p if s > 0 else 1.0 - p)
        when = datetime.fromtimestamp(ot, UTC)
        out.append([s, when.hour + when.minute / 60, float(when.weekday()), float(atr14[i] / atr100[i]),
                    pos(hi20[i], lo20[i]), pos(hi100[i], lo100[i]), float(s * (c[i] - sma50[i]) / atr14[i]),
                    float(s * (c[i] - o[i]) / atr14[i]), float(np.mean(past)) if past else 0.0])
    return out


def trade_features(cache, symbol: str, tf: str, start: datetime, end: datetime, trades: list) -> list:
    """features() for a backtest's trade log, the track's bars read from the bar cache month by month as the
    backtest reads them (WARM_BARS before `start` too, so the first trade has its history)."""
    from ..backtest.run import _load, ensure
    from ..broker.base import TF_MINUTES
    from ..market.feed import span
    from .backfill import months
    if not trades:
        return []
    w0 = start - span(tf, WARM_BARS)
    ensure(cache, symbol, tf, w0, start, warmup=True)
    parts = [_rows(_load(cache, symbol, tf, a, b, until=end)) for a, b in [(w0, start), *months(start, end)]]
    rows = np.concatenate(parts) if parts else np.zeros((0, 6))
    rows = rows[np.unique(rows[:, 0], return_index=True)[1]] if len(rows) else rows    # in time order, once each
    return features(rows, TF_MINUTES[tf], trades)


# ---------------- the model ----------------
def _tree(X: np.ndarray, y: np.ndarray, depth: int, leaf: int):
    """A regression tree on y: ("leaf", mean) or ("split", feature, threshold, left, right); each split the one
    that cuts the squared error most, both sides at least `leaf` values."""
    n = len(y)
    if depth == 0 or n < 2 * leaf:
        return ("leaf", float(y.mean()))
    best = None
    total, sq = y.sum(), n * y.var()
    for f in range(X.shape[1]):
        order = np.argsort(X[:, f], kind="stable")
        xs, ys = X[order, f], y[order]
        cs, cq = np.cumsum(ys), np.cumsum(ys * ys)
        k = np.arange(leaf, n - leaf + 1)                       # left = the first k values
        k = k[xs[k - 1] < xs[np.minimum(k, n - 1)]]              # cut only between different values
        if not len(k):
            continue
        ls, lq = cs[k - 1], cq[k - 1]
        rs, rq = total - ls, cq[-1] - lq
        sse = (lq - ls * ls / k) + (rq - rs * rs / (n - k))
        j = int(np.argmin(sse))
        if sse[j] < sq - 1e-12 and (best is None or sse[j] < best[0]):
            best = (sse[j], f, float((xs[k[j] - 1] + xs[k[j]]) / 2))
    if best is None:
        return ("leaf", float(y.mean()))
    _, f, thr = best
    m = X[:, f] <= thr
    return ("split", f, thr, _tree(X[m], y[m], depth - 1, leaf), _tree(X[~m], y[~m], depth - 1, leaf))


def _predict_tree(node, X: np.ndarray) -> np.ndarray:
    if node[0] == "leaf":
        return np.full(len(X), node[1])
    _, f, thr, left, right = node
    m = X[:, f] <= thr
    out = np.empty(len(X))
    out[m] = _predict_tree(left, X[m])
    out[~m] = _predict_tree(right, X[~m])
    return out


class Model:
    """Bagged shallow regression trees on R (the module docstring); predict() = the expected R of a trade."""

    def __init__(self, trees: list):
        self.trees = trees

    @classmethod
    def fit(cls, X, y, seed: int = SEED) -> "Model":
        X, y = np.asarray(X, dtype=float), np.asarray(y, dtype=float)
        leaf = max(LEAF_MIN, int(LEAF_SHARE * len(y)))
        rng = np.random.default_rng(seed)
        trees = []
        for _ in range(TREES):
            b = rng.integers(0, len(y), len(y))
            trees.append(_tree(X[b], y[b], DEPTH, leaf))
        return cls(trees)

    def predict(self, X) -> np.ndarray:
        X = np.asarray(X, dtype=float).reshape(-1, len(FEATURES))
        return np.mean([_predict_tree(t, X) for t in self.trees], axis=0)

    def splits(self) -> dict[str, int]:
        """How often each feature is a split in the trees (what the model reads), most first."""
        n: dict[str, int] = {}

        def walk(node):
            if node[0] == "split":
                n[FEATURES[node[1]]] = n.get(FEATURES[node[1]], 0) + 1
                walk(node[3])
                walk(node[4])
        for t in self.trees:
            walk(t)
        return dict(sorted(n.items(), key=lambda kv: -kv[1]))


# ---------------- the out-of-sample test ----------------
def _judge(X, y, spans, gs, test: set[int], emb, idx: list[int]) -> np.ndarray | None:
    """Keep (True) or skip each trade of `idx` by a model trained on the purged rest; None when it has too few."""
    train = purged(spans, gs, test, emb)
    if len(train) < MIN_TRAIN or not idx:
        return None
    m = Model.fit(X[train], y[train])
    return m.predict(X[idx]) >= 0.0


def evaluate(trades: list[dict], start: str, end: str, n_groups: int = N_GROUPS, k_test: int = K_TEST,
             embargo_days: float = EMBARGO_DAYS) -> dict:
    """The meta-label filter judged out of sample on `trades` ([{open, exit, r, x}], x = features()):
    {n, kept: [trades], skipped: [trades], unjudged, paths, beat, share, mean_d, splits}. `kept` and `skipped`
    come from the purged folds (every trade judged once), `share` from the CPCV paths (the module docstring):
    the share of paths on which the kept trades' total R is above all the trades'; `mean_d` the mean over the
    paths of (kept total - all total), the R the filter adds a path. `splits` = what a model on every trade reads
    (a description, never a decision)."""
    ts = sorted((t for t in trades if t.get("x") is not None), key=lambda t: t["open"])
    out = {"n": len(ts), "kept": [], "skipped": [], "unjudged": 0, "paths": 0, "beat": 0, "share": None,
           "mean_d": None, "splits": {}, "no_features": len(trades) - len(ts)}
    if not ts:
        return out
    gs = groups(start, end, n_groups)
    emb = timedelta(days=embargo_days)
    X = np.array([t["x"] for t in ts], dtype=float)
    y = np.array([float(t["r"]) for t in ts])
    spans = [(_dt(t["open"]), _dt(t["exit"])) for t in ts]
    group = [_group_of(o, gs) for o, _ in spans]
    members = {g: [i for i, x in enumerate(group) if x == g] for g in range(n_groups)}

    for g in range(n_groups):                                   # every trade judged once
        keep = _judge(X, y, spans, gs, {g}, emb, members[g])
        for j, i in enumerate(members[g]):
            if keep is None:
                out["unjudged"] += 1
            (out["kept"] if keep is None or keep[j] else out["skipped"]).append(ts[i])

    split_res: dict[tuple, dict[int, tuple[float, float]]] = {}
    for test in combinations(range(n_groups), k_test):         # CPCV: (kept total, all total) per test group
        idx = [i for g in test for i in members[g]]
        keep = _judge(X, y, spans, gs, set(test), emb, idx)
        flag = dict(zip(idx, keep if keep is not None else [True] * len(idx)))
        split_res[test] = {g: (float(sum(y[i] for i in members[g] if flag[i])), float(sum(y[i] for i in members[g])))
                           for g in test}
    seen = {g: 0 for g in range(n_groups)}
    paths = [[0.0, 0.0] for _ in range(comb(n_groups - 1, k_test - 1))]
    for test in combinations(range(n_groups), k_test):         # the same order: path j = each group's j-th split
        for g in test:
            kept, every = split_res[test][g]
            paths[seen[g]][0] += kept
            paths[seen[g]][1] += every
            seen[g] += 1
    ds = [k - a for k, a in paths]
    out.update(paths=len(ds), beat=sum(1 for d in ds if d > 1e-9),
               share=sum(1 for d in ds if d > 1e-9) / len(ds), mean_d=sum(ds) / len(ds))
    if len(ts) >= MIN_TRAIN:
        out["splits"] = Model.fit(X, y).splits()
    return out


def _dt(s: str) -> datetime:
    t = datetime.fromisoformat(str(s))
    return t if t.tzinfo else t.replace(tzinfo=UTC)


def mean_ci(rs: list[float], z: float) -> tuple[float | None, float | None]:
    """(mean, half the interval at z) of a list of R (per trade)."""
    n = len(rs)
    if not n:
        return None, None
    m = sum(rs) / n
    if n < 2:
        return m, None
    sd = math.sqrt(sum((r - m) ** 2 for r in rs) / (n - 1))
    return m, z * sd / math.sqrt(n)
