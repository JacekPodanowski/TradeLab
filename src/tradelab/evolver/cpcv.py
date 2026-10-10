"""Combinatorial purged cross-validation of the evolver's selection (tools audit A-28, T-59; docs/EVOLUTION.md).

The question: when the evolver picks the best candidate on some history, does that pick beat the parent on
history it didn't see? The walk-forward folds answer it once, on the last 30% of the window; CPCV answers it on
many out-of-sample paths that together cover the whole window (López de Prado 2018, ch. 12; the split and path
construction follow eslazarev/purged-cross-validation, MIT, `_cpcv.py` / `_paths.py`, written our own way):

    groups   the window cut into N contiguous groups of equal time
    splits   every choice of K test groups (C(N, K) splits); the other groups train
    purge    a training trade whose holding span (open -> exit) touches a test group is dropped, and so is one
             that opens within `embargo` after a test group ends (it may lean on what the test group saw)
    select   on each split's training trades, the candidate with the largest mean R minus the parent's mean R
             (none better than the parent: the parent, so that split's test difference is 0)
    test     that pick's trades opened in each test group, against the parent's in the same group
    paths    each group is a test group in C(N-1, K-1) splits; path j takes, for every group, the j-th split
             that tested it: C(N-1, K-1) paths, each covering every group once
    answer   per path the pick's mean R minus the parent's over the whole path; the share of paths above 0

Pure functions over [(open, exit, r)] lists (ISO times), no I/O.
"""
from __future__ import annotations

from datetime import datetime, timedelta
from itertools import combinations
from math import comb

Trade = tuple[str, str, float]                     # (open ISO, exit ISO, R)


def groups(start: str, end: str, n: int) -> list[tuple[datetime, datetime]]:
    a, b = datetime.fromisoformat(start), datetime.fromisoformat(end)
    cuts = [a + (b - a) * i / n for i in range(n)] + [b]
    return list(zip(cuts, cuts[1:]))


def _group_of(t: datetime, gs: list[tuple[datetime, datetime]]) -> int | None:
    for i, (a, b) in enumerate(gs):
        if a <= t < b:
            return i
    return None


def purged(spans: list[tuple[datetime, datetime]], gs, test: set[int], embargo: timedelta) -> list[int]:
    """The indexes of the (open, exit) spans a split may train on: outside every test group, not touching one,
    not opened in the embargo after one (research/metalabel.py trains its model on these)."""
    out = []
    for i, (ot, xt) in enumerate(spans):
        bad = False
        for g in test:
            a, b = gs[g]
            if ot < b and xt >= a:                      # its span touches the test group (purge)
                bad = True
                break
            if b <= ot < b + embargo:                   # opened in the embargo after it
                bad = True
                break
        if not bad and _group_of(ot, gs) is not None:
            out.append(i)
    return out


def _train(trades: list[Trade], gs, test: set[int], embargo: timedelta) -> list[float]:
    """The R of the trades a split may train on (purged())."""
    spans = [(datetime.fromisoformat(o), datetime.fromisoformat(x)) for o, x, _ in trades]
    return [trades[i][2] for i in purged(spans, gs, test, embargo)]


def _mean(xs: list[float]) -> float | None:
    return sum(xs) / len(xs) if xs else None


def cpcv(parent: list[Trade], candidates: dict[str, list[Trade]], start: str, end: str, n_groups: int = 6,
         k_test: int = 2, embargo_days: float = 5) -> dict:
    """{paths, beat, share, mean_d, picks, n_groups, k_test}: the share of the C(N-1, K-1) paths on which the
    split-by-split pick beats the parent (see the module docstring). `share` None when nothing could be measured."""
    gs = groups(start, end, n_groups)
    emb = timedelta(days=embargo_days)
    by_group = lambda trades: {g: [r for o, _, r in trades if _group_of(datetime.fromisoformat(o), gs) == g]  # noqa: E731
                               for g in range(n_groups)}
    par_g = by_group(parent)
    cand_g = {v: by_group(t) for v, t in candidates.items()}
    split_res: dict[tuple, dict[int, tuple[float, int, float, int]]] = {}
    picks: dict[str, int] = {}
    for test in combinations(range(n_groups), k_test):
        ts = set(test)
        p_train = _mean(_train(parent, gs, ts, emb))
        best, best_d = None, 0.0
        for v, trades in candidates.items():
            m = _mean(_train(trades, gs, ts, emb))
            if m is not None and p_train is not None and m - p_train > best_d:
                best, best_d = v, m - p_train
        picks[best or "parent"] = picks.get(best or "parent", 0) + 1
        res = {}
        for g in test:
            pr = par_g[g]
            cr = cand_g[best][g] if best else pr
            res[g] = (sum(cr), len(cr), sum(pr), len(pr))
        split_res[test] = res
    n_paths = comb(n_groups - 1, k_test - 1)
    seen = {g: 0 for g in range(n_groups)}
    paths = [[0.0, 0, 0.0, 0] for _ in range(n_paths)]
    for test in combinations(range(n_groups), k_test):        # the same order as above
        for g in test:
            j = seen[g]
            seen[g] += 1
            cs, cn, ps, pn = split_res[test][g]
            p = paths[j]
            p[0] += cs
            p[1] += cn
            p[2] += ps
            p[3] += pn
    ds = [cs / cn - ps / pn for cs, cn, ps, pn in paths if cn and pn]
    beat = sum(1 for d in ds if d > 0)
    return {"paths": len(ds), "beat": beat, "share": beat / len(ds) if ds else None,
            "mean_d": _mean(ds), "picks": picks, "n_groups": n_groups, "k_test": k_test}
