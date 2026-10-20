"""The risk book (owner, 2026-10-15: "a risk engine for such things: how to minimise the risk, and is it worth it")
→ results/RISK.md, results/data/risk.csv.

The gold longs lost together in 2020-22 (job gold-bear-2020-22): strategies that look like separate edges can be one
bet. This module measures that on the strategies' own results and replays four ways of sizing them:

    equal_r       every strategy risks the same R (the Trader today, sizing off)
    equal_swing   each scaled to the same weekly swing (research/sizing.py, I-024)
    cluster       equal swing, then each cluster of strategies that lose together shares ONE strategy's swing
    erc           equal risk contribution over the weekly covariance (risk parity)
    hrp           hierarchical risk parity (Lopez de Prado 2016) over the weekly correlation, then each cluster that
                  loses together capped at one strategy's swing (PLAN.md direction 11 part 4: the Book's allocation)

The data: each version's daily R over its 10Y backfill cells (candidates.version_period, evolver/score.py), summed
into weeks (days are mostly zero for slow strategies; weeks are the unit of the book). Two strategies are one bet when
their weekly R correlates at RHO_WEEK or more, or their quarterly R (13-week sums: the slow drift that weekly noise
hides, the gold-long case) at RHO_QUARTER or more, each over enough common weeks; groups merge by average linkage
(their mean relation over all cross pairs at the line or above), so one chance pair does not chain a dozen together.

Is it worth it? Never judged on the data the weights came from: the weights, the correlations and the clusters are
fitted on the first half of the weeks and the schemes are scored on the second half (walk-forward), every scheme
scaled to the same weekly swing of the whole book, so the comparison is at equal risk: the Sharpe (mean / sd x
sqrt 52), the worst drawdown and the worst 52 weeks, in units of the book's weekly swing. The stress windows (gold's
2020-22 fall, the 2022 bear, the Covid crash) are read with the full-sample weights. A scheme counts as better than equal R
when it is at least as good on all three (Sharpe, worst drawdown, worst 52 weeks), or when it cuts the worst drawdown
by VERDICT_DD (10%) or more without losing more than VERDICT_SHARPE (5%) of the Sharpe; of those, the highest Sharpe.

Information, never a cull (owner, 2026-10-15): a strategy is never removed, archived, paused or switched off because
of its risk here; the report is for knowing the risk and limiting it by size only.

Two books: `demo` (the trading version of each enabled family) and `wide` (the demo plus each other family's pinned
or newest candidate, research/candidates.py). Read only (data/research/backfill/, control/portfolio.yaml,
results/BACKFILL.md); nothing is chosen, so no trial in the evidence ledger. Its demo verdict switches the demo's sizing
(research/sizing.py `mode: auto`; owner, 2026-10-15: the demo is the agents' to manage): `cluster` → equal swing with
the cluster factors, `equal_swing` → equal swing, none → off.

    weekly(series) -> {week: R}                 a daily series summed by week (week = (day + 3) // 7, Monday first)
    clusters(names, wk) -> [[name, ...], ...]   who loses together
    weights(scheme, names, wk, groups)          one scheme's weight per strategy (book swing 1 on `wk`)
    hrp(cov) -> [w, ...]                        hierarchical risk parity on a covariance matrix (along its tree)
    analyse(names, series) -> dict              the whole study of one book
    write(root, data, now) -> bool              results/RISK.md and results/data/risk.csv when changed
    factors(root) -> {family: factor}           the cluster factors from results/data/risk.csv (demo book)
    scheme_weights(root, scheme) -> {name: w}   one scheme's full-sample weights of the demo book (risk.csv)
"""
from __future__ import annotations

import csv
import io
import math
from datetime import date, datetime, timezone
from pathlib import Path

UTC = timezone.utc
PERIOD = "10Y"
RHO_WEEK, RHO_QUARTER = 0.30, 0.40      # one bet: weekly or quarterly R this correlated
MIN_WEEKS, MIN_QUARTERS = 104, 12       # the common history a correlation needs
QUARTER = 13                            # weeks in a quarter
SCHEMES = ("equal_r", "equal_swing", "cluster", "erc", "hrp")
APPLIED = ("cluster", "equal_swing", "hrp")  # what control/sizing.yaml can apply (erc is shown, for comparison)
VERDICT_DD, VERDICT_SHARPE = 0.10, 0.05
STRESS = {"gold fall 2020-08..2022-09": (date(2020, 8, 7), date(2022, 9, 30)),
          "bear 2022": (date(2022, 1, 3), date(2022, 12, 30)),
          "covid crash 2020-02..04": (date(2020, 2, 19), date(2020, 4, 30))}
RISK_V = 3                              # + 1 when the method changes: today's report is redone at once
CSV = Path("results") / "data" / "risk.csv"
MD = Path("results") / "RISK.md"
COLS = ("book", "kind", "a", "b", "value", "note")
EPOCH = date(1970, 1, 1)


# ---------------- the data ----------------
def weekly(series: dict[int, float]) -> dict[int, float]:
    """A daily R series ({day: R}, days since 1970-01-01, a Thursday) summed by Monday-first week."""
    out: dict[int, float] = {}
    for d, r in series.items():
        w = (d + 3) // 7
        out[w] = out.get(w, 0.0) + r
    return out


def _span(wk: dict[int, float]) -> tuple[int, int] | None:
    return (min(wk), max(wk)) if wk else None


def _aligned(a: dict[int, float], b: dict[int, float], lo: int | None = None, hi: int | None = None) -> tuple[list, list]:
    """The two series on the weeks both were alive (each one's own first..last week), zeros filled."""
    sa, sb = _span(a), _span(b)
    if not sa or not sb:
        return [], []
    x0, x1 = max(sa[0], sb[0], lo if lo is not None else -10**9), min(sa[1], sb[1], hi if hi is not None else 10**9)
    ws = range(x0, x1 + 1)
    return [a.get(w, 0.0) for w in ws], [b.get(w, 0.0) for w in ws]


def _corr(x: list[float], y: list[float]) -> float | None:
    n = len(x)
    if n < 3:
        return None
    mx, my = sum(x) / n, sum(y) / n
    sxy = sum((a - mx) * (b - my) for a, b in zip(x, y))
    sxx, syy = sum((a - mx) ** 2 for a in x), sum((b - my) ** 2 for b in y)
    return sxy / math.sqrt(sxx * syy) if sxx > 0 and syy > 0 else None


def _quarters(x: list[float]) -> list[float]:
    return [sum(x[i:i + QUARTER]) for i in range(0, len(x) - QUARTER + 1, QUARTER)]


def pair(a: dict[int, float], b: dict[int, float], lo: int | None = None, hi: int | None = None) -> dict:
    """{weeks, week, quarter}: the weekly and quarterly correlation of two strategies over their common weeks."""
    x, y = _aligned(a, b, lo, hi)
    qx, qy = _quarters(x), _quarters(y)
    return {"weeks": len(x),
            "week": _corr(x, y) if len(x) >= MIN_WEEKS else None,
            "quarter": _corr(qx, qy) if len(qx) >= MIN_QUARTERS else None}


def related(p: dict) -> float:
    """How much two strategies are one bet: the larger of weekly / RHO_WEEK and quarterly / RHO_QUARTER (1 = the line)."""
    return max((p["week"] or 0.0) / RHO_WEEK, (p["quarter"] or 0.0) / RHO_QUARTER, 0.0)


def clusters(names: list[str], wk: dict[str, dict[int, float]], lo: int | None = None,
             hi: int | None = None) -> list[list[str]]:
    """The groups that lose together, by average linkage: two groups merge while the mean `related` over all their
    cross pairs is 1 or more (a single chance link no longer chains unrelated strategies); singletons too."""
    rel = {}
    for i, a in enumerate(names):
        for b in names[i + 1:]:
            rel[a, b] = rel[b, a] = related(pair(wk[a], wk[b], lo, hi))
    return link(names, rel)


def link(names: list[str], rel: dict[tuple[str, str], float]) -> list[list[str]]:
    """Average linkage on any relation (1 = the line; both orders of each pair in `rel`): research/book.py too."""
    groups = [[n] for n in names]
    while len(groups) > 1:
        best, bi, bj = 0.0, -1, -1
        for i in range(len(groups)):
            for j in range(i + 1, len(groups)):
                m = sum(rel[a, b] for a in groups[i] for b in groups[j]) / (len(groups[i]) * len(groups[j]))
                if m > best:
                    best, bi, bj = m, i, j
        if best < 1.0:
            break
        groups[bi] += groups.pop(bj)
    return sorted((sorted(g) for g in groups), key=lambda g: (-len(g), g))


# ---------------- the sizing schemes ----------------
def _matrix(names: list[str], wk: dict[str, dict[int, float]], lo: int, hi: int) -> list[list[float]]:
    """Weeks lo..hi x strategies; a strategy outside its own life is 0 (it did not trade)."""
    return [[wk[n].get(w, 0.0) for n in names] for w in range(lo, hi + 1)]


def _sd(xs: list[float]) -> float:
    n = len(xs)
    if n < 2:
        return 0.0
    m = sum(xs) / n
    return math.sqrt(sum((x - m) ** 2 for x in xs) / (n - 1))


def _cov(rows: list[list[float]]) -> list[list[float]]:
    n, k = len(rows), len(rows[0]) if rows else 0
    mean = [sum(r[j] for r in rows) / n for j in range(k)]
    return [[sum((r[i] - mean[i]) * (r[j] - mean[j]) for r in rows) / max(n - 1, 1) for j in range(k)] for i in range(k)]


def _book(rows: list[list[float]], w: list[float]) -> list[float]:
    return [sum(a * b for a, b in zip(r, w)) for r in rows]


def _live_sd(names, wk, lo, hi) -> list[float]:
    """Each strategy's weekly sd over the part of lo..hi it was alive."""
    out = []
    for n in names:
        s = _span(wk[n])
        a, b = (max(lo, s[0]), min(hi, s[1])) if s else (1, 0)
        out.append(_sd([wk[n].get(w, 0.0) for w in range(a, b + 1)]) if b > a else 0.0)
    return out


def _erc(cov: list[list[float]], iters: int = 500) -> list[float]:
    """Equal risk contribution: w_i x (cov w)_i the same for every i (a fixed-point iteration)."""
    k = len(cov)
    w = [1.0 / math.sqrt(cov[i][i]) if cov[i][i] > 0 else 0.0 for i in range(k)]
    for _ in range(iters):
        cw = [sum(cov[i][j] * w[j] for j in range(k)) for i in range(k)]
        rc = [w[i] * cw[i] for i in range(k)]
        live = [r for r in rc if r > 0]
        if not live:
            break
        t = sum(live) / len(live)
        w = [w[i] * math.sqrt(t / rc[i]) if rc[i] > 0 else w[i] for i in range(k)]
    return w


def _tree(dist: list[list[float]]):
    """The single-linkage tree on `dist`: a leaf is an index, a branch a (left, right) pair; None when empty."""
    nodes = [(i, [i]) for i in range(len(dist))]
    while len(nodes) > 1:
        best, bi, bj = math.inf, -1, -1
        for i in range(len(nodes)):
            for j in range(i + 1, len(nodes)):
                d = min(dist[a][b] for a in nodes[i][1] for b in nodes[j][1])
                if d < best:
                    best, bi, bj = d, i, j
        right = nodes.pop(bj)
        nodes[bi] = ((nodes[bi][0], right[0]), nodes[bi][1] + right[1])
    return nodes[0][0] if nodes else None


def _leaves(t) -> list[int]:
    return [t] if isinstance(t, int) else _leaves(t[0]) + _leaves(t[1])


def _ivp_var(cov: list[list[float]], ii: list[int]) -> float:
    """The variance of a group held at inverse-variance weights."""
    w = [1.0 / cov[i][i] for i in ii]
    s = sum(w)
    w = [x / s for x in w]
    return sum(w[a] * cov[i][j] * w[b] for a, i in enumerate(ii) for b, j in enumerate(ii))


def hrp(cov: list[list[float]]) -> list[float]:
    """Hierarchical risk parity (Lopez de Prado 2016): the single-linkage tree on the correlation distance
    sqrt((1 - rho) / 2), then from the top each branch's weight is split between its two sub-branches inversely to
    their variance at inverse-variance weights. The split follows the tree's own branches, not the halves of its leaf
    order (the textbook halving can cut a pair that is one bet in two). A strategy with no variance gets 0; the
    weights sum to 1."""
    k = len(cov)
    live = [i for i in range(k) if cov[i][i] > 0]
    w = [0.0] * k
    if not live:
        return w
    sd = {i: math.sqrt(cov[i][i]) for i in live}
    dist = [[math.sqrt(max(0.0, 0.5 * (1 - min(1.0, cov[i][j] / (sd[i] * sd[j]))))) for j in live] for i in live]
    stack = [(_tree(dist), 1.0)]
    while stack:
        t, share = stack.pop()
        if isinstance(t, int):
            w[live[t]] = share
            continue
        vl, vr = (_ivp_var(cov, [live[i] for i in _leaves(x)]) for x in t)
        a = 1 - vl / (vl + vr) if vl + vr > 0 else 0.5
        stack += [(t[0], share * a), (t[1], share * (1 - a))]
    return w


def _cap_groups(w: list[float], names: list[str], rows: list[list[float]], sds: list[float],
                groups: list[list[str]]) -> list[float]:
    """Each group that loses together swings at most like one strategy: like the median member's own swing
    (w x its sd); a group above it is scaled down, never up (a cluster capped like one strategy)."""
    own = sorted(x * s for x, s in zip(w, sds) if x > 0 and s > 0)
    if not own:
        return w
    cap = own[len(own) // 2] if len(own) % 2 else (own[len(own) // 2 - 1] + own[len(own) // 2]) / 2
    idx = {n: i for i, n in enumerate(names)}
    w = list(w)
    for g in groups:
        if len(g) < 2:
            continue
        ii = [idx[n] for n in g]
        one = _sd(_book([[r[i] for i in ii] for r in rows], [w[i] for i in ii]))
        if one > cap:
            for i in ii:
                w[i] *= cap / one
    return w


def weights(scheme: str, names: list[str], wk: dict[str, dict[int, float]], groups: list[list[str]],
            lo: int, hi: int) -> list[float]:
    """One scheme's weight per strategy, fitted on weeks lo..hi, scaled so the book's weekly sd there is 1."""
    rows = _matrix(names, wk, lo, hi)
    sds = _live_sd(names, wk, lo, hi)
    if scheme == "equal_r":
        w = [1.0] * len(names)
    elif scheme == "erc":
        w = _erc(_cov(rows))
    elif scheme == "hrp":
        w = _cap_groups(hrp(_cov(rows)), names, rows, sds, groups)
    else:
        w = [1.0 / s if s > 0 else 0.0 for s in sds]
        if scheme == "cluster":
            idx = {n: i for i, n in enumerate(names)}
            for g in groups:
                if len(g) < 2:
                    continue
                ii = [idx[n] for n in g]
                sub = _book([[r[i] for i in ii] for r in rows], [w[i] for i in ii])
                one = _sd(sub)                                # the group's swing as it is
                if one > 0:
                    for i in ii:
                        w[i] /= one                           # → the swing of one strategy (1 at equal swing)
        elif scheme != "equal_swing":
            raise ValueError(f"unknown scheme {scheme}")
    s = _sd(_book(rows, w))
    return [x / s for x in w] if s > 0 else w


def metrics(book: list[float]) -> dict:
    """In units of the book's weekly swing: total, Sharpe (x sqrt 52), worst drawdown, worst 52 weeks."""
    if len(book) < 2:
        return {"weeks": len(book), "total": None, "sharpe": None, "max_dd": None, "worst_year": None}
    sd = _sd(book)
    eq, peak, dd = 0.0, 0.0, 0.0
    for x in book:
        eq += x
        peak = max(peak, eq)
        dd = max(dd, peak - eq)
    yr = [sum(book[i:i + 52]) for i in range(0, max(len(book) - 51, 1))]
    return {"weeks": len(book), "total": round(sum(book), 2),
            "sharpe": round(sum(book) / len(book) / sd * math.sqrt(52), 3) if sd > 0 else None,
            "max_dd": round(dd, 2), "worst_year": round(min(yr), 2)}


def _week_of(d: date) -> int:
    return ((d - EPOCH).days + 3) // 7


def analyse(names: list[str], series: dict[str, dict[int, float]]) -> dict:
    """The study of one book: pairs, clusters (first half and full), each scheme fitted on the first half and scored
    on the second, the stress windows (full-sample weights) and the cluster factors."""
    wk = {n: weekly(series[n]) for n in names if series.get(n)}
    names = [n for n in names if wk.get(n)]
    if len(names) < 2:
        return {"names": names, "pairs": [], "clusters": [[n] for n in names], "oos": {}, "stress": {}, "factors": {},
                "weights": {}}
    lo = min(_span(wk[n])[0] for n in names)
    hi = max(_span(wk[n])[1] for n in names)
    mid = (lo + hi) // 2
    pairs = []
    for i, a in enumerate(names):
        for b in names[i + 1:]:
            p = pair(wk[a], wk[b])
            pairs.append({"a": a, "b": b, **p})
    full = clusters(names, wk)
    first = clusters(names, wk, lo, mid)
    oos = {}
    for sc in SCHEMES:
        w = weights(sc, names, wk, first, lo, mid)
        rows = _matrix(names, wk, mid + 1, hi)
        bk = _book(rows, w)
        s = _sd(bk)
        oos[sc] = metrics([x / s for x in bk] if s > 0 else bk)       # the same swing, so results compare
    stress = {}
    wfull = {sc: weights(sc, names, wk, full, lo, hi) for sc in SCHEMES}
    for label, (a, b) in STRESS.items():
        wa, wb = max(_week_of(a), lo), min(_week_of(b), hi)
        if wb <= wa:
            continue
        rows = _matrix(names, wk, wa, wb)
        stress[label] = {sc: round(sum(_book(rows, wfull[sc])), 2) for sc in SCHEMES}
    eqs, cl = wfull["equal_swing"], wfull["cluster"]
    factors = {n: round(c / e, 3) for n, e, c in zip(names, eqs, cl) if e > 0}
    return {"names": names, "pairs": pairs, "clusters": full, "first_clusters": first, "oos": oos, "stress": stress,
            "factors": factors, "split": (lo, mid, hi),
            "weights": {sc: {n: round(x, 4) for n, x in zip(names, wfull[sc])} for sc in SCHEMES}}


def verdict(oos: dict) -> tuple[str | None, str]:
    """The best scheme the Trader can apply against equal_r on the second half: (scheme or None, why)."""
    base = oos.get("equal_r") or {}
    if not base.get("max_dd") or base.get("sharpe") is None:
        return None, "not enough history to judge"
    best, why = None, "no scheme the Trader can apply beats equal R at the same swing on the second half"
    for sc in APPLIED:
        m = oos.get(sc) or {}
        if m.get("max_dd") is None or m.get("sharpe") is None:
            continue
        dd_cut = 1 - m["max_dd"] / base["max_dd"]
        sh_loss = (base["sharpe"] - m["sharpe"]) / abs(base["sharpe"]) if base["sharpe"] else 0.0
        all_better = (m["sharpe"] >= base["sharpe"] and m["max_dd"] <= base["max_dd"]
                      and (m.get("worst_year") or 0) >= (base.get("worst_year") or 0))
        if (all_better or (dd_cut >= VERDICT_DD and sh_loss <= VERDICT_SHARPE)) and \
                (best is None or m["sharpe"] > oos[best]["sharpe"]):
            best = sc
            why = (f"{sc}: Sharpe {m['sharpe']:+.2f} vs {base['sharpe']:+.2f}, worst drawdown {m['max_dd']:.2f} vs "
                   f"{base['max_dd']:.2f}, worst 52 weeks {_f(m.get('worst_year'))} vs {_f(base.get('worst_year'))} "
                   f"(equal R), at the same swing, on the half its weights never saw")
    return best, why


# ---------------- the books and the report ----------------
def books(root: Path) -> dict[str, list[str]]:
    """{"demo": the enabled families' trading versions, "wide": the demo plus each other family's candidate}."""
    from .candidates import _regime_versions, candidates
    from .compare import versions
    v = versions(root)
    demo = sorted(n for n, on in v.items() if on)
    fams = {n.split("@")[0] for n in demo}
    extra = sorted(n for n in _regime_versions(root, candidates(root)) if n.split("@")[0] not in fams)
    return {"demo": demo, "wide": demo + extra}


def load_series(data: Path, names: list[str]) -> dict[str, dict[int, float]]:
    from .candidates import version_period
    out = {}
    for n in names:
        fam, ver = n.split("@v")
        vp = version_period(data, fam, int(ver), PERIOD)
        if vp and vp.get("series"):
            out[n] = vp["series"]
    return out


def _f(x) -> str:
    return "-" if x is None else (f"{x:+.2f}" if isinstance(x, float) else str(x))


def report(res: dict[str, dict], now: datetime) -> tuple[str, str]:
    """(RISK.md, risk.csv) from {book: analyse(...)}."""
    md = [f"# RISK · {now:%Y-%m-%d %H:%M} UTC · risk v{RISK_V}", "",
          "Which strategies are one bet, and does sizing them as one cut the risk? research/risk.py (owner, "
          "2026-10-15). Weekly R of each version's 10Y backfill; the sizing schemes are fitted on the first half of "
          "the weeks and scored on the second, all at the same weekly swing of the whole book (units: the book's "
          "weekly sd). No strategy is removed for its risk (owner, 2026-10-15); the demo book's verdict sets the demo's "
          "sizing by itself (control/sizing.yaml `mode: auto`): equal swing, with the cluster factors when `cluster` wins, "
          "with hierarchical risk parity when `hrp` wins (each cluster capped at one strategy's swing), or off.", ""]
    out = io.StringIO()
    wr = csv.writer(out, lineterminator="\n")
    wr.writerow(COLS)
    for bk, r in res.items():
        md += [f"## The {bk} book: {len(r['names'])} strategies", ""]
        if len(r["names"]) < 2:
            md += ["Fewer than two strategies with a 10Y series: nothing to compare.", ""]
            continue
        best, why = verdict(r["oos"])
        md += [f"**Verdict:** {why}.", ""]
        wr.writerow((bk, "verdict", best or "", "", "", why))
        md += ["**Who loses together** (weekly corr ≥ %.2f or quarterly ≥ %.2f):" % (RHO_WEEK, RHO_QUARTER), ""]
        for g in r["clusters"]:
            if len(g) > 1:
                md.append(f"- one bet: {', '.join(g)}")
                wr.writerow((bk, "cluster", ";".join(g), "", len(g), ""))
        if all(len(g) == 1 for g in r["clusters"]):
            md.append("- none: every strategy is its own bet")
        md += ["", "| scheme | Sharpe | total | worst drawdown | worst 52 weeks | weeks |", "|---|---|---|---|---|---|"]
        for sc, m in r["oos"].items():
            md.append(f"| {sc} | {_f(m['sharpe'])} | {_f(m['total'])} | {_f(m['max_dd'])} | {_f(m['worst_year'])} "
                      f"| {m['weeks']} |")
            for k in ("sharpe", "total", "max_dd", "worst_year"):
                wr.writerow((bk, "oos", sc, k, m[k], ""))
        if r["stress"]:
            md += ["", "**Stress windows** (book R in weekly-swing units, full-sample weights):", "",
                   "| window | " + " | ".join(SCHEMES) + " |", "|---|" + "---|" * len(SCHEMES)]
            for label, v in r["stress"].items():
                md.append(f"| {label} | " + " | ".join(_f(v[s]) for s in SCHEMES) + " |")
                for s in SCHEMES:
                    wr.writerow((bk, "stress", label, s, v[s], ""))
        top = sorted((p for p in r["pairs"] if p["week"] is not None or p["quarter"] is not None),
                     key=lambda p: -max(p["week"] or -1, p["quarter"] or -1))[:12]
        if top:
            md += ["", "**The most related pairs:**", "", "| a | b | weekly corr | quarterly corr | weeks |",
                   "|---|---|---|---|---|"]
            for p in top:
                md.append(f"| {p['a']} | {p['b']} | {_f(p['week'])} | {_f(p['quarter'])} | {p['weeks']} |")
        for p in r["pairs"]:
            wr.writerow((bk, "pair", p["a"], p["b"], p["week"] if p["week"] is not None else "",
                         f"quarter {p['quarter']:.3f}" if p["quarter"] is not None else ""))
        if any(abs(f - 1) > 1e-3 for f in r["factors"].values()):
            md += ["", "**Cluster factors** (× the equal-swing weight, applied when `cluster` is the demo verdict): "
                   + ", ".join(f"{n} {f:.2f}" for n, f in sorted(r["factors"].items()) if abs(f - 1) > 1e-3), ""]
        for n, f in sorted(r["factors"].items()):
            wr.writerow((bk, "factor", n, "", f, ""))
        ws = r.get("weights") or {}
        if bk == "demo" and ws:
            shown = [sc for sc in APPLIED if ws.get(sc)]
            md += ["", "**The weights** (full sample, weekly swing, each scheme scaled to a mean of 1; control/sizing.yaml "
                   "takes the hrp column when hrp wins, before its monthly step and limits, and sets equal swing and cluster "
                   "from each family's 10Y sd_day):", "", "| strategy | " + " | ".join(shown) + " |",
                   "|---|" + "---|" * len(shown)]
            mean = {sc: sum(ws[sc].values()) / len(ws[sc]) for sc in shown}
            for n in r["names"]:
                md.append(f"| {n} | " + " | ".join(f"{ws[sc][n] / mean[sc]:.2f}" if mean[sc] > 0 else "-"
                                                   for sc in shown) + " |")
        for sc, wn in ws.items():
            for n, x in sorted(wn.items()):
                wr.writerow((bk, "weight", n, sc, x, ""))
        md.append("")
    return "\n".join(md).rstrip() + "\n", out.getvalue()


def write(root: Path, data: Path, now: datetime | None = None, force: bool = False) -> bool:
    """results/RISK.md and results/data/risk.csv, once a day (unless `force`) and only when the numbers changed."""
    root, now = Path(root), now or datetime.now(UTC)
    try:
        head = (root / MD).read_text(encoding="utf-8").split("\n", 1)[0]
        if not force and head.startswith(f"# RISK · {now:%Y-%m-%d}") and head.endswith(f"risk v{RISK_V}"):
            return False
    except OSError:
        pass
    bks = books(root)
    series = load_series(Path(data), sorted({n for ns in bks.values() for n in ns}))
    res = {b: analyse(ns, series) for b, ns in bks.items()}
    md, data_csv = report(res, now)
    pm, pc = root / MD, root / CSV
    try:
        if pc.read_text(encoding="utf-8") == data_csv:
            return False
    except OSError:
        pass
    pc.parent.mkdir(parents=True, exist_ok=True)
    pc.write_text(data_csv, encoding="utf-8", newline="\n")
    pm.write_text(md, encoding="utf-8", newline="\n")
    return True


def demo_verdict(root: Path) -> str | None:
    """The demo book's verdict from results/data/risk.csv: a scheme, "" (none beats equal R), None (no report yet)."""
    try:
        with (Path(root) / CSV).open(encoding="utf-8", newline="") as f:
            for r in csv.DictReader(f):
                if r.get("book") == "demo" and r.get("kind") == "verdict":
                    return r.get("a") or ""
    except OSError:
        return None
    return None


def factors(root: Path) -> dict[str, float]:
    """{family: cluster factor} of the demo book from results/data/risk.csv (empty when not written yet)."""
    p = Path(root) / CSV
    out = {}
    try:
        with p.open(encoding="utf-8", newline="") as f:
            for r in csv.DictReader(f):
                if r["book"] == "demo" and r["kind"] == "factor":
                    out[r["a"].split("@")[0]] = float(r["value"])
    except (OSError, KeyError, ValueError):
        return {}
    return out


def scheme_weights(root: Path, scheme: str) -> dict[str, float]:
    """{"family@vN": weight} of one scheme in the demo book, full sample, from results/data/risk.csv (empty when none)."""
    out = {}
    try:
        with (Path(root) / CSV).open(encoding="utf-8", newline="") as f:
            for r in csv.DictReader(f):
                if r["book"] == "demo" and r["kind"] == "weight" and r["b"] == scheme:
                    out[r["a"]] = float(r["value"])
    except (OSError, KeyError, ValueError):
        return {}
    return out
