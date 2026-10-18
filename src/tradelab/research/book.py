"""The Book's map (owner-chosen 2026-10-18, IDEAS.md D-01; PLAN.md direction 11 parts 1-2, managed by the Researcher)
→ results/data/daily_r.csv, results/BOOK.md, results/data/book.csv.

The money comes from the book, not from one strategy: thin edges that do not lose together make a far stronger book
than any of them alone (an equal-swing book of k independent members of equal score scores √k times one), and edges
that lose together only double the drawdown. This module is the book's first two parts:

    (1) the daily R streams: every trading version and candidate (research/risk.py `books`: the demo book and each
        other family's candidate), its 10Y backfill as one daily series (candidates.version_period, the swing score's
        days: a blank cell is a day the version had no bars, 0 a day it had bars and no exit) → results/data/daily_r.csv
    (2) the map: who goes together over 10Y and in the bad years (gold's 2020-22 fall, the 2022 bear), as clusters, and
        each cluster's own book (its members at equal swing: each scaled to a daily sd of 1 over its 10Y) with its
        swing score (evolver/score.py), the mean score of its members, their ratio (the gain of holding them together;
        √k when independent), its worst drawdown (in the book's own daily sd) and its longest spell under water (days)

Over 10Y the clusters are the risk book's (weekly R correlated ≥ 0.30 or quarterly ≥ 0.40, average linkage). A bad
window is too short for quarters, so there two members are one bet when their weekly R correlates ≥ 0.30 over at least
MIN_WEEKS_WINDOW common weeks; the pairs that turn into one bet only in a bad window are listed (the risk that 10Y
hides). The scaling is always the full 10Y's (as the risk book's stress windows), so a window shows how the book
really held.

Information only, like the risk book: nothing is chosen, so no trial in the evidence ledger, and no strategy is removed,
paused or sized here (parts 3-4 decide what joins and how much it risks). Read only (data/research/backfill/,
control/portfolio.yaml, results/BACKFILL.md). The periods end where the holdout begins (backfill.py), so it stays sealed.

    streams(root, data) -> (names, roles, series)     the members and their daily R
    daily_csv(series) / read_daily(root)              results/data/daily_r.csv out and back in
    scaled(series) · drawdown(series) · summary(series)
    analyse(names, roles, series) -> dict             the map of every window
    write(root, data, now, force) -> bool             the three files, once a day, when changed
"""
from __future__ import annotations

import csv
import io
from datetime import date, datetime, timezone
from pathlib import Path

from ..evolver.score import EPOCH, combine, score, sd_day, to_date
from . import risk

UTC = timezone.utc
BOOK_V = 1                              # + 1 when the method changes: today's report is redone at once
MIN_WEEKS_WINDOW = 26                   # the common weeks a correlation inside a bad window needs
WINDOWS = {"10Y": None,
           "gold fall 2020-08..2022-09": risk.STRESS["gold fall 2020-08..2022-09"],
           "bear 2022": risk.STRESS["bear 2022"]}
DAILY = Path("results") / "data" / "daily_r.csv"
CSV = Path("results") / "data" / "book.csv"
MD = Path("results") / "BOOK.md"
COLS = ("window", "kind", "name", "members", "value", "r", "dd", "dd_days", "days", "note")


# ---------------- (1) the daily R streams ----------------
def streams(root: Path, data: Path) -> tuple[list[str], dict[str, str], dict[str, dict[int, float]]]:
    """(names, {name: "demo" | "candidate"}, {name: {day: R}}): every version of the wide book with a 10Y series."""
    bks = risk.books(root)
    demo = set(bks["demo"])
    series = risk.load_series(Path(data), bks["wide"])
    names = [n for n in bks["wide"] if series.get(n)]
    return names, {n: "demo" if n in demo else "candidate" for n in names}, series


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


def analyse(names: list[str], roles: dict[str, str], series: dict[str, dict[int, float]]) -> dict:
    """{members: {name: summary + role}, windows: {label: {names, pairs, clusters, books, new_pairs}}}."""
    raw = {n: series[n] for n in names if series.get(n) and scaled(series[n])}
    names = [n for n in names if n in raw]
    sc = {n: scaled(raw[n]) for n in names}
    wk_all = {n: risk.weekly(raw[n]) for n in names}
    out = {"members": {n: {**summary(raw[n]), "role": roles.get(n, "candidate")} for n in names}, "windows": {}}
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
    return out


# ---------------- the report ----------------
def _f(x, nd: int = 2) -> str:
    if x is None:
        return "-"
    return f"{x:+.{nd}f}" if isinstance(x, float) else str(x)


def report(res: dict, now: datetime) -> tuple[str, str]:
    """(BOOK.md, book.csv) from analyse(...)."""
    mem = res["members"]
    k_demo = sum(1 for m in mem.values() if m["role"] == "demo")
    md = [f"# BOOK · {now:%Y-%m-%d %H:%M} UTC · book v{BOOK_V}", "",
          "The book's map (PLAN.md direction 11 parts 1-2; research/book.py; managed by the Researcher): every trading "
          "version and candidate as one daily R stream of its 10Y backfill (results/data/daily_r.csv), who goes together "
          "over 10Y and in the bad years, and each group's own book: its members at equal swing (each scaled to a daily "
          "sd of 1 over its 10Y). **score** = the swing score of that book (evolver/score.py), **mean** = its members' "
          "own mean score, **gain** = score ÷ mean (about √k for k independent members, 1 for one bet), **drawdown** = "
          "the worst fall in the book's own daily sd, **under water** = its longest spell below a high (days), **R** = "
          "the members' R summed. Information only: nothing is chosen or sized here.", ""]
    out = io.StringIO()
    wr = csv.writer(out, lineterminator="\n")
    wr.writerow(COLS)
    md += [f"## The members: {len(mem)} ({k_demo} on the demo, {len(mem) - k_demo} other candidates)", "",
           "| version | role | 10Y R | days | score | drawdown | under water |", "|---|---|---|---|---|---|---|"]
    for n, m in sorted(mem.items(), key=lambda kv: (kv[1]["role"] != "demo", -(kv[1]["score"] or -9e9))):
        md.append(f"| {n} | {m['role']} | {_f(m['r'], 1)} | {m['days']} | {_f(m['score'])} | {_dd(m['dd'])} "
                  f"| {m['dd_days']} |")
        wr.writerow(("10Y", "member", n, m["role"], _r(m["score"]), _r(m["r"]), _r(m["dd"]), m["dd_days"], m["days"], ""))
    md.append("")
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
                wr.writerow((label, "new_pair", a, b, "", "", "", "", "", ""))
            for n, s in w["members"].items():
                wr.writerow((label, "member", n, mem[n]["role"], _r(s["score"]), _r(s["r"]), _r(s["dd"]), s["dd_days"],
                             s["days"], ""))
        for p in w["pairs"]:
            wr.writerow((label, "pair", p["a"], p["b"], _r(p["week"]), "", "", "", p["weeks"],
                         f"quarter {p['quarter']:.3f}" if p["quarter"] is not None else ""))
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


def _dd(x) -> str:
    return "-" if x is None else f"{x:.1f}"


def _r(x, nd: int = 4):
    return "" if x is None else round(x, nd)


def _row(name: str, b: dict, members: str | None = None) -> str:
    return (f"| {name} | {members if members is not None else len(b['members'])} | {_f(b['score'])} | {_f(b['mean'])} "
            f"| {_f(b['gain'])} | {_dd(b['dd'])} | {b['dd_days']} | {_f(b['r'], 1)} |")


def _csv(wr, label: str, kind: str, name: str, b: dict) -> None:
    wr.writerow((label, kind, name, ";".join(b["members"]), _r(b["score"]), _r(b["r"]), _r(b["dd"]), b["dd_days"],
                 b["days"], f"mean {b['mean']:.4f}; gain {b['gain']:.3f}" if b["gain"] is not None else ""))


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
    names, roles, series = streams(root, data)
    daily = daily_csv({n: series[n] for n in names})
    md, data_csv = report(analyse(names, roles, series), now)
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
