"""The mood's history (K-mass-007, PLAN.md For the Developer, 2026-10-19): is extreme fear a streak or a spike?

From results/data/sentiment.csv (research/sentiment.py, one row a day), an episode of extreme fear starts on the first
close under ENTER (the close before was at or above it); episodes, not days, are the unit (Rules of work 3). For each
one: how many closes follow it still under STAY (until the first close at or above STAY), and how many closes until the
index is back above RECOVER. Two yardsticks, measured the same way:

    random days   every close of the history as a start (the index's ordinary pace), and a bootstrap: draws of as
                  many random starts as there are episodes, the share of draws that stay under STAY at least DAYS
                  closes as often as the episodes did (a one-sided p)
    plain fear    the first close under STAY that is not under ENTER (an ordinary fear episode): does extreme fear
                  last longer than plain fear?

An episode still running at the end of the history is censored: its counts are lower bounds, it counts in the share
only when it already reached DAYS, and the medians say how many are censored. Fewer than MIN_EPISODES episodes conclude
nothing (CLAUDE.md, Never): the report then describes, it does not prove. Information only: no trial in the evidence
ledger (nothing is chosen), read only. The unit is the index's own closes (CNN's: US trading days; crypto: every day).

    read(path, index) -> [(date, value)]
    episodes(values, enter, rearm, below) -> [i]  the first close under `enter` after one at or above `rearm`
    run_under(values, i, level) / time_above(values, i, level) -> (closes, ended)
    stats(values, starts, ...) -> dict          one group's counts
    report(rows, index, ...) -> str             the markdown `tradelab mood` prints
"""
from __future__ import annotations

import csv
import random
from pathlib import Path
from statistics import median

CSV = Path("results") / "data" / "sentiment.csv"
INDEXES = {"fear_greed": "CNN's Fear & Greed", "crypto": "the crypto Fear & Greed"}
ENTER, STAY, RECOVER, DAYS = 25.0, 40.0, 50.0, 5
MIN_EPISODES = 100              # CLAUDE.md, Never: nothing is concluded from fewer
DRAWS, SEED = 2000, 7


def read(path: Path, index: str = "fear_greed") -> list[tuple[str, float]]:
    """The index's closes, oldest first; a blank day is skipped (CNN's weekends, a failed read)."""
    if not path.exists():
        return []
    out = []
    with path.open(encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f):
            v = (r.get(index) or "").strip()
            try:
                out.append((r["date"], float(v)))
            except (KeyError, ValueError):
                continue
    return sorted(out)


def episodes(values: list[float], enter: float, rearm: float, below: float | None = None) -> list[int]:
    """Each first close under `enter` once the index has closed at or above `rearm` since the last one (a bounce over
    `enter` inside the same streak starts no new episode); with `below`, only a close not under `below` starts one
    (plain fear: under STAY, not under ENTER). The history's first closes start none until one is at or above `rearm`."""
    out, armed = [], False
    for i, v in enumerate(values):
        if v >= rearm:
            armed = True
        elif armed and v < enter:
            armed = False
            if below is None or v >= below:
                out.append(i)
    return out


def run_under(values: list[float], i: int, level: float) -> tuple[int, bool]:
    """Closes after i still under `level`, and whether the run ended (a close at or above it came)."""
    n = 0
    for v in values[i + 1:]:
        if v >= level:
            return n, True
        n += 1
    return n, False


def time_above(values: list[float], i: int, level: float) -> tuple[int, bool]:
    """Closes from i to the first one above `level` (0: i itself is), and whether it came."""
    for k, v in enumerate(values[i:]):
        if v > level:
            return k, True
    return len(values) - 1 - i, False


def _share(runs: list[tuple[int, bool]], days: int) -> tuple[int, int]:
    """(hits, counted): a run of at least `days` is a hit; a censored one shorter than that is not counted."""
    hit = sum(1 for n, _ in runs if n >= days)
    return hit, sum(1 for n, ended in runs if ended or n >= days)


def stats(values: list[float], starts: list[int], stay: float = STAY, recover: float = RECOVER,
          days: int = DAYS) -> dict:
    runs = [run_under(values, i, stay) for i in starts]
    backs = [time_above(values, i, recover) for i in starts]
    hit, counted = _share(runs, days)
    return {"n": len(starts), "censored": sum(1 for _, e in runs if not e),
            "median_under": median(n for n, _ in runs) if runs else None,
            "median_above": median(k for k, _ in backs) if backs else None,
            "not_above": sum(1 for _, e in backs if not e),
            "hit": hit, "counted": counted, "share": hit / counted if counted else None}


def bootstrap(values: list[float], k: int, share: float, stay: float = STAY, days: int = DAYS,
              draws: int = DRAWS, seed: int = SEED) -> float | None:
    """One-sided p: the share of draws of k random starts (with replacement) whose share of runs under `stay` of at
    least `days` closes reaches `share`. Starts too near the end to show `days` closes are left out of the pool."""
    pool = [run_under(values, i, stay)[0] >= days for i in range(len(values) - days)]
    if not pool or k < 1:
        return None
    rng = random.Random(seed)
    need = share * k - 1e-9
    hits = sum(1 for _ in range(draws) if sum(rng.choice(pool) for _ in range(k)) >= need)
    return (hits + 1) / (draws + 1)


def _pct(x: float | None) -> str:
    return "–" if x is None else f"{100 * x:.0f}%"


def _p(x: float) -> str:
    return "< 0.001" if x < 0.001 else f"= {x:.3f}"


def _med(x: float | None, censored: int = 0) -> str:
    if x is None:
        return "–"
    s = f"{x:g}"
    return f"{s} (≥, {censored} still running)" if censored else s


def report(rows: list[tuple[str, float]], index: str = "fear_greed", enter: float = ENTER, stay: float = STAY,
           recover: float = RECOVER, days: int = DAYS) -> str:
    name = INDEXES.get(index, index)
    if len(rows) < days + 2:
        return f"# The mood's history: {name}\n\nToo little history ({len(rows)} closes) in {CSV.as_posix()}.\n"
    dates = [d for d, _ in rows]
    values = [v for _, v in rows]
    ext = episodes(values, enter, stay)
    plain = episodes(values, stay, stay, below=enter)
    every = list(range(len(values)))
    e, p, r = stats(values, ext, stay, recover, days), stats(values, plain, stay, recover, days), \
        stats(values, every, stay, recover, days)
    pv = bootstrap(values, e["counted"], e["share"], stay, days) if e["share"] is not None else None
    lines = [f"# The mood's history: {name}", "",
             f"{len(values)} closes, {dates[0]} to {dates[-1]} ({CSV.as_posix()}). An episode starts on the first close "
             f"under {enter:g} after one at or above {stay:g}; then: the closes still under {stay:g}, and the closes until it is back above "
             f"{recover:g}. Counts are in the index's own closes.", "",
             f"| Starts | Episodes | Median closes under {stay:g} | ≥ {days} closes under {stay:g} "
             f"| Median closes to above {recover:g} |",
             "|---|---|---|---|---|"]
    for label, s in ((f"extreme fear (first close under {enter:g})", e),
                     (f"plain fear (first close under {stay:g}, not under {enter:g})", p),
                     ("random days (every close)", r)):
        lines.append(f"| {label} | {s['n']} | {_med(s['median_under'], s['censored'])} | "
                     f"{_pct(s['share'])} ({s['hit']} of {s['counted']}) | {_med(s['median_above'], s['not_above'])} |")
    lines += ["", f"A start under {enter:g} has further to climb than one just under {stay:g}: plain fear is the fairer "
              "yardstick, random days the index's ordinary pace.", ""]
    if pv is not None:
        lines.append(f"**Against random days:** {_pct(e['share'])} of the extreme-fear episodes stayed under {stay:g} "
                     f"for at least {days} closes, {_pct(r['share'])} of random days did; bootstrap p {_p(pv)} "
                     f"({DRAWS} draws of {e['counted']} random starts).")
    if e["n"] < MIN_EPISODES:
        lines.append(f"**Too few episodes to conclude** ({e['n']} of the {MIN_EPISODES} the rules ask): this describes "
                     f"the history, it proves no law (CLAUDE.md, Never).")
    if ext:
        lines += ["", "## The extreme-fear episodes", "",
                  f"| Date | Close | Closes under {stay:g} after | Closes to above {recover:g} |", "|---|---|---|---|"]
        for i in ext:
            n, ended = run_under(values, i, stay)
            k, back = time_above(values, i, recover)
            lines.append(f"| {dates[i]} | {values[i]:g} | {n}{'' if ended else '+ (running)'} | "
                         f"{k}{'' if back else '+ (not yet)'} |")
    return "\n".join(lines) + "\n"
