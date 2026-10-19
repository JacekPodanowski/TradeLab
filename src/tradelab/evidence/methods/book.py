"""The Book's marginal test (PLAN.md direction 11 part 3; research/book.py): is a strategy worth its place in the
book? The book with it against the book without it, both at equal swing (each member scaled to a daily sd of 1 over
its 10Y, the book's members summed, then the two books scaled to the same daily sd: evolver/score.paired), day by day.

ctx: `book` = the members' daily R series without the subject ([{day: R}, ...]), `candidate` = the subject's daily
R series, `n` = its trades (the floor; unknown when left out). A demo member is tested the same way, against the
book of the other members (leave one out).
"""
from __future__ import annotations

from ..gates import Step
from . import method


def _unit(series: dict) -> dict | None:
    from ...evolver.score import sd_day
    sd = sd_day(series)
    return {d: r / sd for d, r in series.items()} if sd else None


@method("book_marginal")
def book_marginal(s, p, ctx) -> Step:
    """The book's swing score with the subject higher at equal swing: the paired daily gain at least `z` standard
    errors (mean above 0), on at least `n` trades of the subject. Numbers: the book's score without and with it,
    the gain (mean, se, z) and the share of years the book with it did at least as well."""
    from ...evolver.score import combine, paired, score
    cand = _unit(ctx.get("candidate") or {})
    base = [u for x in (ctx.get("book") or []) if (u := _unit(x))]
    if cand is None:
        return Step(False, "the subject has no swing")
    if not base:
        return Step(False, "no book to join")
    without = combine(base)
    with_it = combine(base + [cand])
    pr = paired(without, with_it)
    num = {"score_without": score(without), "score_with": score(with_it), "z": pr and pr["z"],
           "gain": pr and pr["mean"], "se": pr and pr["se"], "year_share": pr and pr["year_share"]}
    bad = []
    need, n = int(p.get("n", 100)), ctx.get("n")
    if n is not None and n < need:
        bad.append(f"{n} trades < {need}")
    if pr is None:
        bad.append("no swing to compare")
    elif not pr["z"] >= float(p["z"]) or pr["mean"] <= 0:
        bad.append(f"gain {pr['z']:+.2f} se < {float(p['z']):g}")
    sw, sn = num["score_without"], num["score_with"]
    said = (f"book {sw:+.2f}→{sn:+.2f}" if sw is not None and sn is not None else "book ?") + \
        (f", gain {pr['z']:+.2f} se, {pr['year_share']:.0%} of years" if pr else "")
    return Step(not bad, "; ".join(bad) + f" ({said})" if bad else said, num)
