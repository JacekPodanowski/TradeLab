"""The Book's map (owner-chosen 2026-10-18, IDEAS.md D-01; PLAN.md direction 11 parts 1-3, managed by the Researcher)
→ results/data/daily_r.csv, results/BOOK.md, results/data/book.csv.

The money comes from the book, not from one strategy: thin edges that do not lose together make a far stronger book
than any of them alone (an equal-swing book of k independent members of equal score scores √k times one), and edges
that lose together only double the drawdown. This module is the book's parts 1-3 and 5:

    (1) the daily R streams: every trading version and candidate (research/risk.py `books`: the demo book and each
        other family's candidate), its 10Y backfill as one daily series (candidates.version_period, the swing score's
        days: a blank cell is a day the version had no bars, 0 a day it had bars and no exit) → results/data/daily_r.csv
    (2) the map: who goes together over 10Y and in the bad years (gold's 2020-22 fall, the 2022 bear), as clusters, and
        each cluster's own book (its members at equal swing: each scaled to a daily sd of 1 over its 10Y) with its
        swing score (evolver/score.py), the mean score of its members, their ratio (the gain of holding them together;
        √k when independent), its worst drawdown (in the book's own daily sd) and its longest spell under water (days)
    (3) the marginal test (decide.book_marginal, evidence/methods/book.py): each candidate against the demo book, each
        demo member against the other demo members (leave one out): the book's swing score with and without it at
        equal swing over 10Y, the paired daily gain in standard errors, ranked; the ones that raise the book by the
        gate's z, and which of them survive Benjamini-Hochberg over everything tested together (one-sided p of z)
    (5) the book's exam (10Y), of the demo book and the wide book, each at equal swing and with the risk book's hrp
        weights (full sample, research/risk.py; the weights read only the covariance, never the mean): its placebo
        (each member's daily R given a random sign day by day, EXAM_DRAWS books: is its swing score above the null's
        EXAM_PASS quantile?), its worst drawdown (depth in the book's daily sd, from its high to its recovery in days)
        and its score in the years the trend fell (TREND_FELL, the full 10Y's scaling). So the Researcher can decide
        whether hrp replaces equal swing on the book's own exam, not on one window

Over 10Y the clusters are the risk book's (weekly R correlated ≥ 0.30 or quarterly ≥ 0.40, average linkage). A bad
window is too short for quarters, so there two members are one bet when their weekly R correlates ≥ 0.30 over at least
MIN_WEEKS_WINDOW common weeks; the pairs that turn into one bet only in a bad window are listed (the risk that 10Y
hides). The scaling is always the full 10Y's (as the risk book's stress windows), so a window shows how the book
really held.

Information only, like the risk book: nothing is chosen, so no trial in the evidence ledger, and no strategy is removed,
paused or sized here (the marginal test ranks; the Researcher decides what joins, part 4 how much it risks). The BH
column is the multiple-testing guard of the batch. Read only (data/research/backfill/,
control/portfolio.yaml, results/BACKFILL.md). The periods end where the holdout begins (backfill.py), so it stays sealed.

    streams(root, data) -> (names, roles, series, trades)   the members, their daily R and 10Y trades
    daily_csv(series) / read_daily(root)              results/data/daily_r.csv out and back in
    scaled(series) · drawdown(series) · summary(series)
    marginal(names, roles, series, trades) -> [dict]  the marginal test, ranked by its gain
    placebo(members) · worst_drawdown(series) · exam(names, roles, series, rel) -> [dict]   the book's exam
    analyse(names, roles, series, trades) -> dict     the map of every window and the marginal test
    write(root, data, now, force) -> bool             the three files, once a day, when changed
    card(root) -> dict | None                         the panel's Book card (part 6), read back from book.csv
"""
from __future__ import annotations

import csv
import io
import re
from datetime import date, datetime, timezone
from pathlib import Path
from statistics import NormalDist

from ..evolver.score import EPOCH, combine, score, sd_day, to_date
from . import risk

UTC = timezone.utc
BOOK_V = 3                              # + 1 when the method changes: today's report is redone at once
MIN_WEEKS_WINDOW = 26                   # the common weeks a correlation inside a bad window needs
WINDOWS = {"10Y": None,
           "gold fall 2020-08..2022-09": risk.STRESS["gold fall 2020-08..2022-09"],
           "bear 2022": risk.STRESS["bear 2022"]}
DAILY = Path("results") / "data" / "daily_r.csv"
CSV = Path("results") / "data" / "book.csv"
MD = Path("results") / "BOOK.md"
COLS = ("window", "kind", "name", "members", "value", "r", "dd", "dd_days", "days", "note", "marginal")
GATE = "decide.book_marginal"
EXAM_DRAWS = 1000                       # the placebo's random-sign books
EXAM_SEED = 11                          # fixed: the same numbers give the same report (write() only on a change)
EXAM_PASS = 0.95                        # the share of placebo books the real one must beat
TREND_FELL = (2018, 2020, 2021, 2022)   # the years the trend fell (PLAN.md direction 11 part 5)


# ---------------- (1) the daily R streams ----------------
def streams(root: Path, data: Path) -> tuple[list[str], dict[str, str], dict[str, dict[int, float]], dict[str, int]]:
    """(names, {name: "demo" | "candidate"}, {name: {day: R}}, {name: 10Y trades}): every version of the wide book
    with a 10Y series."""
    from .candidates import version_period
    bks = risk.books(root)
    demo = set(bks["demo"])
    series, trades = {}, {}
    for n in bks["wide"]:
        fam, ver = n.split("@v")
        vp = version_period(Path(data), fam, int(ver), risk.PERIOD)
        if vp and vp.get("series"):
            series[n], trades[n] = vp["series"], int(vp["n"])
    names = [n for n in bks["wide"] if series.get(n)]
    return names, {n: "demo" if n in demo else "candidate" for n in names}, series, trades


def _num(x: float) -> str:
    return "0" if x == 0 else f"{x:.4f}".rstrip("0").rstrip(".")


def daily_csv(series: dict[str, dict[int, float]]) -> str:
    """One row a day (every day any member had bars), one column a version: R summed by exit day, blank = no bars."""
    names = sorted(series)
    days = sorted({d for s in series.values() for d in s})
    out = io.StringIO()
    wr = csv.writer(out, lineterminator="\n")
    wr.writerow(["date", *names])
    for d in days:
        wr.writerow([to_date(d).isoformat(), *(_num(series[n][d]) if d in series[n] else "" for n in names)])
    return out.getvalue()


def read_daily(root: Path) -> dict[str, dict[int, float]]:
    """results/data/daily_r.csv back as {name: {day: R}} (the zero days kept, the blank ones left out)."""
    out: dict[str, dict[int, float]] = {}
    try:
        with (Path(root) / DAILY).open(encoding="utf-8", newline="") as f:
            for row in csv.DictReader(f):
                d = (date.fromisoformat(row.pop("date")) - EPOCH).days
                for n, v in row.items():
                    if v != "":
                        out.setdefault(n, {})[d] = float(v)
    except OSError:
        return {}
    return out


# ---------------- (2) the map ----------------
def scaled(series: dict[int, float]) -> dict[int, float] | None:
    """The series at a daily sd of 1 (equal swing); None without swing."""
    sd = sd_day(series)
    return {d: r / sd for d, r in series.items()} if sd else None


def _cut(series: dict[int, float], lo: int | None, hi: int | None) -> dict[int, float]:
    return {d: r for d, r in series.items() if (lo is None or d >= lo) and (hi is None or d <= hi)}


def drawdown(series: dict[int, float]) -> tuple[float | None, int]:
    """(the worst fall from a high, in the series' own daily sd; the longest spell below a high, in calendar days)."""
    items = sorted(series.items())
    if not items:
        return None, 0
    sd = sd_day(series)
    eq = peak = worst = 0.0
    peak_day, longest = items[0][0], 0                   # the start is the first high (nothing earned yet)
    for d, r in items:
        eq += r
        if eq >= peak:
            peak, peak_day = eq, d
        else:
            worst, longest = max(worst, peak - eq), max(longest, d - peak_day)
    return (worst / sd if sd else None), longest


def summary(series: dict[int, float]) -> dict:
    """{days, r (the sum), score, dd, dd_days} of a daily series."""
    dd, dd_days = drawdown(series)
    return {"days": len(series), "r": sum(series.values()), "score": score(series), "dd": dd, "dd_days": dd_days}


def _book(members: list[str], sc: dict[str, dict[int, float]], raw: dict[str, dict[int, float]]) -> dict:
    """A group's own book: its members at equal swing, with the mean of their own scores and the gain of holding
    them together (the book's score ÷ that mean, only while the mean is above 0); r = the members' raw R summed."""
    s = summary(combine(sc[n] for n in members))
    own = [x for n in members if (x := score(raw[n])) is not None]
    s["mean"] = sum(own) / len(own) if own else None
    s["gain"] = s["score"] / s["mean"] if s["score"] is not None and s["mean"] and s["mean"] > 0 else None
    s["r"] = sum(sum(raw[n].values()) for n in members)
    s["members"] = list(members)
    return s


def _window_pair(a: dict[int, float], b: dict[int, float], lo: int, hi: int) -> float | None:
    x, y = risk._aligned(a, b, lo, hi)
    return risk._corr(x, y) if len(x) >= MIN_WEEKS_WINDOW else None


# ---------------- (3) the marginal test ----------------
def marginal(names: list[str], roles: dict[str, str], series: dict[str, dict[int, float]],
             trades: dict[str, int] | None = None, root: Path | None = None) -> list[dict]:
    """Each member through decide.book_marginal: a candidate against the demo book, a demo member against the other
    demo members. Ranked by the gain's z (best first, untestable last); `fdr` = a discovery by Benjamini-Hochberg at
    the gate's q over every member tested (one-sided p of z), `ok` = the gate passed."""
    from ..evidence import gate
    g = gate(GATE, root)
    trades = trades or {}
    demo = [n for n in names if roles.get(n) == "demo"]
    out = []
    for n in names:
        mates = [m for m in demo if m != n]
        v = g.test(family=n.split("@")[0], subject=f"{n} in the demo book", record=False,
                   book=[series[m] for m in mates], candidate=series[n], n=trades.get(n))
        z = v.num.get("z")
        out.append({"name": n, "role": roles.get(n, "candidate"), "against": len(mates), "ok": v.passed,
                    "why": v.why, "z": z, "p": None if z is None else 1.0 - NormalDist().cdf(z),
                    "trades": trades.get(n), **{k: v.num.get(k) for k in ("score_without", "score_with", "gain", "se",
                                                                         "year_share")}})
    q = float(rule(root)["q"])
    cut = bh_cut([r["p"] for r in out], q)
    for r in out:
        r["fdr"] = r["p"] is not None and r["p"] <= cut and (r["gain"] or 0.0) > 0
    out.sort(key=lambda r: (r["z"] is None, -(r["z"] or 0.0), r["name"]))
    return out


def rule(root: Path | None = None) -> dict:
    """decide.book_marginal's numbers: {z, n, q}."""
    from ..evidence import gate
    g = gate(GATE, root)
    return {k: g.param("book_marginal", k, d) for k, d in (("z", 1.3), ("n", 100), ("q", 0.10))}


def bh_cut(ps: list[float | None], q: float) -> float:
    """Benjamini-Hochberg's largest discovery p-value over every test (untestable ones count as p = 1); -1 = none."""
    from ..evidence.stats import bh_threshold
    return bh_threshold([1.0 if p is None else p for p in ps], q)


def analyse(names: list[str], roles: dict[str, str], series: dict[str, dict[int, float]],
            trades: dict[str, int] | None = None, root: Path | None = None) -> dict:
    """{members: {name: summary + role}, windows: {label: {names, pairs, clusters, books, new_pairs}},
    marginal: marginal(...)}."""
    raw = {n: series[n] for n in names if series.get(n) and scaled(series[n])}
    names = [n for n in names if n in raw]
    sc = {n: scaled(raw[n]) for n in names}
    wk_all = {n: risk.weekly(raw[n]) for n in names}
    out = {"members": {n: {**summary(raw[n]), "role": roles.get(n, "candidate")} for n in names}, "windows": {},
           "marginal": marginal(names, roles, raw, trades, root), "rule": rule(root)}
    rel10: dict[tuple[str, str], float] = {}
    for label, span in WINDOWS.items():
        lo, hi = ((span[0] - EPOCH).days, (span[1] - EPOCH).days) if span else (None, None)
        r_w = {n: _cut(raw[n], lo, hi) for n in names}
        live = [n for n in names if any(r_w[n].values())]
        s_w = {n: _cut(sc[n], lo, hi) for n in live}
        pairs, rel = [], {}
        for i, a in enumerate(live):
            for b in live[i + 1:]:
                if span is None:
                    p = risk.pair(wk_all[a], wk_all[b])
                    rel[a, b] = rel[b, a] = risk.related(p)
                    pairs.append({"a": a, "b": b, "week": p["week"], "quarter": p["quarter"], "weeks": p["weeks"]})
                else:
                    wl, wh = risk._week_of(span[0]), risk._week_of(span[1])
                    c = _window_pair(wk_all[a], wk_all[b], wl, wh)
                    rel[a, b] = rel[b, a] = max((c or 0.0) / risk.RHO_WEEK, 0.0)
                    pairs.append({"a": a, "b": b, "week": c, "quarter": None, "weeks": wh - wl + 1})
        if span is None:
            rel10 = rel
        groups = risk.link(live, rel) if len(live) > 1 else [[n] for n in live]
        books = {}
        for bk, ms in (("demo", [n for n in live if roles.get(n) == "demo"]), ("wide", live)):
            if ms:
                books[bk] = _book(ms, s_w, r_w)
        out["windows"][label] = {
            "names": live, "pairs": pairs, "books": books,
            "clusters": [_book(g, s_w, r_w) for g in groups],
            "members": {n: summary(r_w[n]) for n in live},
            "new_pairs": [] if span is None else sorted(
                ((a, b) for (a, b), v in rel.items() if a < b and v >= 1.0 and rel10.get((a, b), 0.0) < 1.0))}
    live = out["windows"]["10Y"]["names"]
    out["exam"] = exam(live, roles, {n: raw[n] for n in live}, rel10)
    return out


# ---------------- (5) the book's exam ----------------
def placebo(members: list[dict[int, float]], draws: int = EXAM_DRAWS, seed: int = EXAM_SEED) -> dict | None:
    """The book (members summed day by day, as given: scale them first) against `draws` books whose members' daily R
    each get a random sign, day by day and member by member (no edge, the same swing). {score, q95 (the null's
    EXAM_PASS quantile), beat (the share of placebo books below the real score), p ((1 + ties or above) ÷ (draws + 1)),
    draws, ok (beat ≥ EXAM_PASS)}; None without swing."""
    import numpy as np
    days = sorted({d for m in members for d in m})
    if len(days) < 2:
        return None
    x = np.array([[m.get(d, 0.0) for d in days] for m in members], dtype=np.float64)
    real = score(dict(zip(days, x.sum(axis=0).tolist())))
    if real is None:
        return None
    rng = np.random.default_rng(seed)
    null, n = [], len(days)
    chunk = max(1, min(draws, 4_000_000 // max(x.size, 1)))
    left = draws
    while left > 0:
        k = min(chunk, left)
        b = ((rng.integers(0, 2, size=(k, *x.shape), dtype=np.int8) * 2 - 1) * x).sum(axis=1)
        sd = b.std(axis=1, ddof=1)
        null.append(np.where(sd > 0, b.sum(axis=1) / np.where(sd > 0, sd, 1.0) / np.sqrt(n), 0.0))
        left -= k
    z = np.concatenate(null)
    beat = float((z < real).mean())
    return {"score": real, "q95": float(np.quantile(z, EXAM_PASS)), "beat": beat,
            "p": (1 + int((z >= real).sum())) / (draws + 1), "draws": draws, "ok": beat >= EXAM_PASS}


def worst_drawdown(series: dict[int, float]) -> dict | None:
    """The deepest fall from a high: {dd (in the series' daily sd), peak, trough, back (the day it made a new high;
    None = still under water), days (peak → back, or → the last day)}; None with no fall at all."""
    items = sorted(series.items())
    sd = sd_day(series)
    if not items or not sd:
        return None
    eq = peak = 0.0
    peak_day, best, cur = items[0][0], None, None       # cur: the spell under water now
    for d, r in items:
        eq += r
        if eq >= peak:
            if cur is not None:
                cur["back"] = d
                if best is None or cur["fall"] > best["fall"]:
                    best = cur
                cur = None
            peak, peak_day = eq, d
        else:
            if cur is None:
                cur = {"peak": peak_day, "fall": 0.0, "trough": d, "back": None}
            if peak - eq > cur["fall"]:
                cur["fall"], cur["trough"] = peak - eq, d
    if cur is not None and (best is None or cur["fall"] > best["fall"]):
        best = cur
    if best is None:
        return None
    end = best["back"] if best["back"] is not None else items[-1][0]
    return {"dd": best["fall"] / sd, "peak": best["peak"], "trough": best["trough"], "back": best["back"],
            "days": end - best["peak"]}


def _years(series: dict[int, float]) -> dict:
    """The book's score in each year of TREND_FELL and in all of them together ("all")."""
    by = {y: {d: r for d, r in series.items() if to_date(d).year == y} for y in TREND_FELL}
    out = {y: score(s) for y, s in by.items()}
    out["all"] = score({d: r for s in by.values() for d, r in s.items()})
    return out


def exam(names: list[str], roles: dict[str, str], raw: dict[str, dict[int, float]],
         rel: dict[tuple[str, str], float] | None = None) -> list[dict]:
    """The exam of the demo book and the wide book, each at equal swing and with hrp's weights: [{book, scheme,
    members, weights, score, placebo, worst, years}]. `rel` = the 10Y relation of every pair (risk.related), for
    hrp's cluster cap; hrp needs two members."""
    out = []
    wk = {n: risk.weekly(raw[n]) for n in names}
    for bk, ms in (("demo", [n for n in names if roles.get(n) == "demo"]), ("wide", list(names))):
        if not ms:
            continue
        schemes = {"equal_swing": {n: 1.0 / sd_day(raw[n]) for n in ms}}
        if len(ms) > 1:
            lo = min(min(wk[n]) for n in ms)
            hi = max(max(wk[n]) for n in ms)
            groups = risk.link(ms, rel) if rel is not None else risk.clusters(ms, wk)
            schemes["hrp"] = dict(zip(ms, risk.weights("hrp", ms, wk, groups, lo, hi)))
        for sch, w in schemes.items():
            members = [{d: r * w[n] for d, r in raw[n].items()} for n in ms if w[n]]
            book = combine(members)
            out.append({"book": bk, "scheme": sch, "members": ms, "weights": w, "score": score(book),
                        "placebo": placebo(members), "worst": worst_drawdown(book), "under": drawdown(book)[1],
                        "years": _years(book)})
    return out


# ---------------- the report ----------------
def _f(x, nd: int = 2) -> str:
    if x is None:
        return "-"
    return f"{x:+.{nd}f}" if isinstance(x, float) else str(x)


def report(res: dict, now: datetime) -> tuple[str, str]:
    """(BOOK.md, book.csv) from analyse(...)."""
    mem = res["members"]
    mg = {r["name"]: r for r in res.get("marginal") or []}
    k_demo = sum(1 for m in mem.values() if m["role"] == "demo")
    md = [f"# BOOK · {now:%Y-%m-%d %H:%M} UTC · book v{BOOK_V}", "",
          "The book's map (PLAN.md direction 11 parts 1-3 and 5; research/book.py; managed by the Researcher): every trading "
          "version and candidate as one daily R stream of its 10Y backfill (results/data/daily_r.csv), who goes together "
          "over 10Y and in the bad years, and each group's own book: its members at equal swing (each scaled to a daily "
          "sd of 1 over its 10Y). **score** = the swing score of that book (evolver/score.py), **mean** = its members' "
          "own mean score, **gain** = score ÷ mean (about √k for k independent members, 1 for one bet), **drawdown** = "
          "the worst fall in the book's own daily sd, **under water** = its longest spell below a high (days), **R** = "
          "the members' R summed. **marginal** = the marginal test's gain in standard errors (below). Information only: "
          "nothing is chosen or sized here.", ""]
    out = io.StringIO()
    wr = csv.writer(out, lineterminator="\n")
    wr.writerow(COLS)
    md += [f"## The members: {len(mem)} ({k_demo} on the demo, {len(mem) - k_demo} other candidates)", "",
           "| version | role | 10Y R | days | score | drawdown | under water | marginal |",
           "|---|---|---|---|---|---|---|---|"]
    for n, m in sorted(mem.items(), key=lambda kv: (kv[1]["role"] != "demo", -(kv[1]["score"] or -9e9))):
        x = mg.get(n) or {}
        md.append(f"| {n} | {m['role']} | {_f(m['r'], 1)} | {m['days']} | {_f(m['score'])} | {_dd(m['dd'])} "
                  f"| {m['dd_days']} | {_mark(x)} |")
        wr.writerow(("10Y", "member", n, m["role"], _r(m["score"]), _r(m["r"]), _r(m["dd"]), m["dd_days"], m["days"],
                     _mnote(x), _r(x.get("z"))))
    md.append("")
    md += _marginal_md(res.get("marginal") or [], res)
    md += _exam_md(res.get("exam") or [])
    for e in res.get("exam") or []:
        pl, wd, yr = e["placebo"] or {}, e["worst"] or {}, e["years"]
        wr.writerow(("10Y", "exam", f"{e['book']} {e['scheme']}", ";".join(e["members"]), _r(e["score"]), "",
                     _r(wd.get("dd")), wd.get("days", ""), "",
                     "; ".join([f"placebo q95 {pl['q95']:.4f} beat {pl['beat']:.3f} p {pl['p']:.4f} "
                                f"{'pass' if pl['ok'] else 'fail'}" if pl else "placebo -",
                                f"worst {_day(wd.get('peak'))}..{_day(wd.get('back'))}" if wd else "worst -",
                                f"under water {e['under']}"]
                               + [f"{y} {_r(v)}" for y, v in yr.items()]), ""))
    for label, w in res["windows"].items():
        md += [f"## {label}", ""]
        if not w["names"]:
            md += ["No member traded in this window.", ""]
            continue
        md += ["| book | members | score | mean | gain | drawdown | under water | R |", "|---|---|---|---|---|---|---|---|"]
        for bk, b in w["books"].items():
            md.append(_row(f"the {bk} book", b))
            _csv(wr, label, "book", bk, b)
        md += ["", "**Clusters** (" + ("weekly R ≥ %.2f or quarterly ≥ %.2f, average linkage" % (risk.RHO_WEEK, risk.RHO_QUARTER)
                                      if label == "10Y" else
                                      "weekly R in the window ≥ %.2f over ≥ %d weeks, average linkage"
                                      % (risk.RHO_WEEK, MIN_WEEKS_WINDOW)) + "; singletons are their own bet):", "",
               "| cluster | members | score | mean | gain | drawdown | under water | R |", "|---|---|---|---|---|---|---|---|"]
        for i, c in enumerate(w["clusters"], 1):
            name = f"C{i}" if len(c["members"]) > 1 else c["members"][0]
            md.append(_row(name, c, ", ".join(c["members"]) if len(c["members"]) > 1 else "1"))
            _csv(wr, label, "cluster", name, c)
        if label != "10Y":
            md += ["", "**One bet only here** (not over 10Y): " + ("; ".join(f"{a} + {b}" for a, b in w["new_pairs"])
                                                                    or "none") + ".",
                   "", "**Who lost here:** " + (", ".join(f"{n} {_f(s['r'], 1)}" for n, s in sorted(
                       w["members"].items(), key=lambda kv: kv[1]["r"]) if s["r"] < 0) or "nobody") + "."]
            for a, b in w["new_pairs"]:
                wr.writerow((label, "new_pair", a, b, "", "", "", "", "", "", ""))
            for n, s in w["members"].items():
                wr.writerow((label, "member", n, mem[n]["role"], _r(s["score"]), _r(s["r"]), _r(s["dd"]), s["dd_days"],
                             s["days"], "", ""))
        for p in w["pairs"]:
            wr.writerow((label, "pair", p["a"], p["b"], _r(p["week"]), "", "", "", p["weeks"],
                         f"quarter {p['quarter']:.3f}" if p["quarter"] is not None else "", ""))
        if label == "10Y":
            demo = [n for n in w["names"] if mem[n]["role"] == "demo"]
            if len(demo) > 1:
                pw = {(p["a"], p["b"]): p for p in w["pairs"]}
                md += ["", "**The demo's weekly correlation over 10Y** (quarterly in brackets):", "",
                       "| | " + " | ".join(n.split("@")[0] for n in demo) + " |", "|---|" + "---|" * len(demo)]
                for a in demo:
                    cells = []
                    for b in demo:
                        p = pw.get((a, b)) or pw.get((b, a))
                        cells.append("1" if a == b else (f"{_f(p['week'])} ({_f(p['quarter'])})" if p else "-"))
                    md.append(f"| {a} | " + " | ".join(cells) + " |")
        md.append("")
    return "\n".join(md).rstrip() + "\n", out.getvalue()


def _mark(x: dict) -> str:
    """The members table's cell: the gain in se, ✓ when the gate passed, ✓✓ when it also survives BH."""
    if not x or x.get("z") is None:
        return "-"
    return f"{x['z']:+.2f}" + (" ✓✓" if x["ok"] and x["fdr"] else " ✓" if x["ok"] else "")


def _mnote(x: dict) -> str:
    if not x or x.get("z") is None:
        return ""
    return (f"book {_f(x['score_without'])}→{_f(x['score_with'])}; years {x['year_share']:.0%}; "
            f"{'pass' if x['ok'] else 'fail'}; fdr {'yes' if x['fdr'] else 'no'}")


def _marginal_md(rows: list[dict], res: dict) -> list[str]:
    """The marginal test's section of BOOK.md: the verdict lines, then every member ranked by its gain."""
    if not rows:
        return []
    z, n, q = (res.get("rule") or rule()).values()
    demo = (res["windows"].get("10Y") or {}).get("books", {}).get("demo")
    cand = [r for r in rows if r["role"] != "demo"]
    up = [r for r in cand if r["ok"]]
    drag = [r for r in rows if r["role"] == "demo" and r["z"] is not None and r["z"] <= -float(z)]
    md = ["## The marginal test (10Y)", "",
          f"Each candidate against the demo book ({sum(1 for r in rows if r['role'] == 'demo')} members"
          + (f", score {_f(demo['score'])}" if demo else "") + "), each demo member against the other demo members "
          "(leave one out): the book's swing score without → with it, every member at equal swing; **gain** = the "
          "paired daily gain of the book with it at equal swing in standard errors, **years** = the share of years "
          f"it did at least as well. decide.book_marginal: a gain ≥ {float(z):g} se on ≥ {int(n)} trades. **BH** = "
          f"still a discovery by Benjamini-Hochberg at q {float(q):g} over all {len(rows)} tested together. "
          "Information for the Researcher: nothing joins or leaves the demo here.", "",
          f"**Raise the demo book by ≥ {float(z):g} se:** " + (", ".join(
              f"{r['name']} ({r['z']:+.2f}" + (", BH" if r["fdr"] else "") + ")" for r in up) or "none")
          + f" ({len(up)} of {len(cand)} candidates).", ""]
    if drag:
        md += [f"**Demo members the book does better without** (gain ≤ −{float(z):g} se): "
               + ", ".join(f"{r['name']} ({r['z']:+.2f})" for r in drag) + ".", ""]
    md += ["| # | version | role | book without → with | gain (se) | years | gate | BH |",
           "|---|---|---|---|---|---|---|---|"]
    for i, r in enumerate(rows, 1):
        if r["z"] is None:
            md.append(f"| {i} | {r['name']} | {r['role']} | - | - | - | {r['why']} | - |")
            continue
        md.append(f"| {i} | {r['name']} | {r['role']} | {_f(r['score_without'])} → {_f(r['score_with'])} "
                  f"| {r['z']:+.2f} | {r['year_share']:.0%} | {'pass' if r['ok'] else 'fail'} "
                  f"| {'yes' if r['fdr'] else 'no'} |")
    return md + [""]


def _day(d: int | None) -> str:
    return "now" if d is None else to_date(d).isoformat()


def _exam_md(rows: list[dict]) -> list[str]:
    """The exam's section of BOOK.md: three lines a book (placebo, worst drawdown, the years the trend fell), each
    sizing side by side."""
    if not rows:
        return []
    md = ["## The book's exam (10Y)", "",
          f"Each book at equal swing and with the risk book's **hrp** weights (full sample, research/risk.py). "
          f"**Placebo**: every member's daily R given a random sign day by day, {EXAM_DRAWS} books: the real swing "
          f"score must beat {EXAM_PASS:.0%} of them (q{EXAM_PASS * 100:.0f} = the placebo's line). **Worst drawdown**: "
          "the deepest fall in the book's own daily sd, from its high to the day it made a new one (days). **The years "
          "the trend fell** (" + ", ".join(map(str, TREND_FELL)) + "): the book's swing score in each and in all "
          "together. The Researcher decides from it whether hrp replaces equal swing; nothing is sized here.", ""]
    for bk in ("demo", "wide"):
        es = [e for e in rows if e["book"] == bk]
        if not es:
            continue
        pl, dd, yr = [], [], []
        for e in es:
            p, w = e["placebo"], e["worst"]
            pl.append(f"{e['scheme']} {_f(e['score'])} vs q{EXAM_PASS * 100:.0f} {_f(p['q95'])}, beats {p['beat']:.1%},"
                      f" p {p['p']:.3f}, **{'pass' if p['ok'] else 'fail'}**" if p else f"{e['scheme']} -")
            dd.append(f"{e['scheme']} {w['dd']:.1f} sd, {_day(w['peak'])} → {_day(w['back'])}, **{w['days']} days**"
                      f" (longest under water {e['under']})" if w else f"{e['scheme']} none")
            yr.append(f"{e['scheme']} " + ", ".join(f"{y} {_f(e['years'][y])}" for y in TREND_FELL)
                      + f", all **{_f(e['years']['all'])}**")
        md += [f"**The {bk} book** ({len(es[0]['members'])} members):", "",
               "- Placebo: " + "; ".join(pl) + ".",
               "- Worst drawdown: " + "; ".join(dd) + ".",
               "- The years the trend fell: " + "; ".join(yr) + ".", ""]
    return md


def _dd(x) -> str:
    return "-" if x is None else f"{x:.1f}"


def _r(x, nd: int = 4):
    return "" if x is None else round(x, nd)


def _row(name: str, b: dict, members: str | None = None) -> str:
    return (f"| {name} | {members if members is not None else len(b['members'])} | {_f(b['score'])} | {_f(b['mean'])} "
            f"| {_f(b['gain'])} | {_dd(b['dd'])} | {b['dd_days']} | {_f(b['r'], 1)} |")


def _csv(wr, label: str, kind: str, name: str, b: dict) -> None:
    wr.writerow((label, kind, name, ";".join(b["members"]), _r(b["score"]), _r(b["r"]), _r(b["dd"]), b["dd_days"],
                 b["days"], f"mean {b['mean']:.4f}; gain {b['gain']:.3f}" if b["gain"] is not None else "", ""))


def write(root: Path, data: Path, now: datetime | None = None, force: bool = False) -> bool:
    """results/data/daily_r.csv, results/BOOK.md and results/data/book.csv, once a day (unless `force`) and only
    when the numbers changed."""
    root, now = Path(root), now or datetime.now(UTC)
    try:
        head = (root / MD).read_text(encoding="utf-8").split("\n", 1)[0]
        if not force and head.startswith(f"# BOOK · {now:%Y-%m-%d}") and head.endswith(f"book v{BOOK_V}"):
            return False
    except OSError:
        pass
    names, roles, series, trades = streams(root, data)
    daily = daily_csv({n: series[n] for n in names})
    md, data_csv = report(analyse(names, roles, series, trades, root), now)
    try:
        if (root / CSV).read_text(encoding="utf-8") == data_csv and (root / DAILY).read_text(encoding="utf-8") == daily:
            return False
    except OSError:
        pass
    (root / CSV).parent.mkdir(parents=True, exist_ok=True)
    (root / DAILY).write_text(daily, encoding="utf-8", newline="\n")
    (root / CSV).write_text(data_csv, encoding="utf-8", newline="\n")
    (root / MD).write_text(md, encoding="utf-8", newline="\n")
    return True


# ---------------- (6) the panel's card ----------------
_EXAM = re.compile(r"placebo q95 (?P<q95>[-\d.]+) beat (?P<beat>[\d.]+) p (?P<p>[\d.]+) (?P<ok>pass|fail)")
_WORST = re.compile(r"worst (?P<peak>[\d-]+|now)\.\.(?P<back>[\d-]+|now)")
_UNDER = re.compile(r"under water (?P<under>\d+)")
_YEAR = re.compile(r"(?:^|; )(?P<y>\d{4}) (?P<v>[-\d.]+)")
_MEAN = re.compile(r"mean (?P<mean>[-\d.]+); gain (?P<gain>[-\d.]+)")
_ALL = re.compile(r"; all (?P<v>[-\d.]+)")


def _fl(x: str) -> float | None:
    try:
        return float(x) if x not in ("", None) else None
    except ValueError:
        return None


def _int(x: str) -> int | None:
    f = _fl(x)
    return None if f is None else int(f)


def card(root: Path) -> dict | None:
    """The panel's Book card (PLAN.md direction 11 part 6): results/data/book.csv as the Strategies page shows it,
    read back, never recomputed (the same numbers as results/BOOK.md). None while the Lab has written no book.

    {at, v, z, books: [{name, k, score, mean, gain, dd, under}], exam: [{book, scheme, score, q95, beat, p, ok, dd,
    days, peak, back, under, fell, years: [[year, score]]}], members: [{name, role, score, r, z, ok, fdr, bet}], up,
    drag, bets: [[names]]}:
    `bet` = the other members of its 10Y cluster (one bet with it), `up` = the candidates that raise the demo book by
    the gate's z, `drag` = the demo members the book does better without, `bets` = the 10Y clusters holding a demo
    member and something else."""
    p = Path(root) / CSV
    try:
        with p.open(encoding="utf-8", newline="") as f:
            rows = list(csv.DictReader(f))
    except (OSError, csv.Error):
        return None
    if not rows or set(COLS) - set(rows[0]):
        return None
    at, v = None, None
    try:
        head = (Path(root) / MD).read_text(encoding="utf-8").split("\n", 1)[0]
        if m := re.match(r"# BOOK · (.+ UTC) · book v(\d+)", head):
            at, v = m.group(1), int(m.group(2))
    except OSError:
        pass
    z = float(rule(root)["z"])
    ten = [r for r in rows if r["window"] == "10Y"]
    clusters = [r["members"].split(";") for r in ten if r["kind"] == "cluster" and ";" in r["members"]]
    bet_of = {n: [o for o in c if o != n] for c in clusters for n in c}
    members = []
    for r in ten:
        if r["kind"] != "member":
            continue
        note = r["note"]
        members.append({"name": r["name"], "role": r["members"], "score": _fl(r["value"]), "r": _fl(r["r"]),
                        "z": _fl(r["marginal"]), "ok": "; pass;" in note, "fdr": "fdr yes" in note,
                        "bet": bet_of.get(r["name"], [])})
    books = []
    for r in ten:
        if r["kind"] == "book":
            g = _MEAN.search(r["note"])
            books.append({"name": r["name"], "k": len(r["members"].split(";")), "score": _fl(r["value"]),
                          "mean": _fl(g["mean"]) if g else None, "gain": _fl(g["gain"]) if g else None,
                          "dd": _fl(r["dd"]), "under": _int(r["dd_days"])})
    exam = []
    for r in ten:
        if r["kind"] != "exam":
            continue
        book_, _, scheme = r["name"].partition(" ")
        pl, wd, un, al = (_EXAM.search(r["note"]), _WORST.search(r["note"]), _UNDER.search(r["note"]),
                          _ALL.search(r["note"]))
        exam.append({"book": book_, "scheme": scheme, "score": _fl(r["value"]),
                     "q95": _fl(pl["q95"]) if pl else None, "beat": _fl(pl["beat"]) if pl else None,
                     "p": _fl(pl["p"]) if pl else None, "ok": bool(pl) and pl["ok"] == "pass",
                     "dd": _fl(r["dd"]), "days": _int(r["dd_days"]),
                     "peak": wd["peak"] if wd else None, "back": wd["back"] if wd else None,
                     "under": int(un["under"]) if un else None, "fell": _fl(al["v"]) if al else None,
                     "years": [[int(m["y"]), float(m["v"])] for m in _YEAR.finditer(r["note"])]})
    up = [m for m in members if m["role"] != "demo" and m["ok"]]
    drag = [m for m in members if m["role"] == "demo" and m["z"] is not None and m["z"] <= -z]
    demo = {m["name"] for m in members if m["role"] == "demo"}
    return {"at": at, "v": v, "z": z, "books": books, "exam": exam, "members": members, "up": up, "drag": drag,
            "bets": [c for c in clusters if demo & set(c)]}
