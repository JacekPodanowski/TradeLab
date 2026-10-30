"""The swing score (T-119; docs/superpowers/specs/2026-10-12-swing-score-design.md §1): profit at equal swing.

    score = total R ÷ (sd of daily R × √days)  =  √days × mean ÷ sd      (the t-statistic of the daily results)

A version is judged with all its tracks together: R summed by the UTC day a trade **exits**, over every day on which
any of its tracks has bars, the zero days included (they are part of the swing). Days, not trades, are the unit
(Rules of work 3). Sized to the same daily swing, a version's money is proportional to its score.

    daily_series(trades, days) -> {day: R}      trades: trade-log rows ([open, exit, side, r, ...]) or (exit, r) pairs
    combine([series, ...]) -> {day: R}          several tracks into one version's series
    cell_series(cell) -> {day: R} | None         a backfill cell's result (its `trade_log` and `days`)
    score(series) · sd_day(series) · stats(series)
    paired(a, b) -> {mean, se, z, days, years: {year: {...}}, year_share}   b's gain over a, both scaled to equal sd
    cost_ok(r_a_trade, cost_r, multiple)         the cost guard: R a trade after costs ≥ multiple × the round trip

A day is an int: days since 1970-01-01 (UTC). A cell measured before `days` were recorded falls back to the weekdays
of its period plus every day a trade exited (`days_from: weekdays`): close for FX and indices, a little high on the
swing of a crypto track. Pure functions: no files, no settings.
"""
from __future__ import annotations

import math
from datetime import date, datetime, timedelta, timezone
from typing import Iterable

UTC = timezone.utc
EPOCH = date(1970, 1, 1)
DAY_S = 86400


def day_of(t) -> int:
    """The UTC day of a time: an ISO string, a datetime, a date or unix seconds."""
    if isinstance(t, (int, float)):
        return int(t // DAY_S)
    if isinstance(t, str):
        t = datetime.fromisoformat(t.replace("Z", "+00:00"))
    if isinstance(t, datetime):
        if t.tzinfo is not None:
            t = t.astimezone(UTC)
        t = t.date()
    return (t - EPOCH).days


def to_date(d: int) -> date:
    return EPOCH + timedelta(days=int(d))


def bar_days(times) -> set[int]:
    """The days of a list of bar open times (unix seconds; an (n, 6) row array's first column, or Bars)."""
    if len(times) == 0:
        return set()
    if hasattr(times[0], "time"):                         # Bars, not rows
        return {day_of(b.time) for b in times}
    import numpy as np
    arr = np.asarray(times, dtype=float)
    arr = arr[:, 0] if arr.ndim == 2 else arr
    return set(np.unique((arr // DAY_S).astype(np.int64)).tolist())


def weekdays(start, end) -> set[int]:
    """Monday to Friday in [start, end): the fallback day set of a cell without recorded `days`."""
    a, b = day_of(start), day_of(end)
    return {d for d in range(a, b) if to_date(d).weekday() < 5}


def daily_series(trades: Iterable, days: Iterable[int]) -> dict[int, float]:
    """R summed by exit day over `days` (zero days included); a trade exiting outside `days` adds its day."""
    out = {int(d): 0.0 for d in days}
    for t in trades:
        ex, r = (t[1], t[3]) if len(t) > 3 else (t[0], t[1])     # a trade-log row (TRADE_FIELDS) or (exit, r)
        d = day_of(ex)
        out[d] = out.get(d, 0.0) + float(r)
    return dict(sorted(out.items()))


def combine(series: Iterable[dict[int, float]]) -> dict[int, float]:
    """Several tracks' series summed day by day over the union of their days."""
    out: dict[int, float] = {}
    for s in series:
        for d, r in s.items():
            out[d] = out.get(d, 0.0) + r
    return dict(sorted(out.items()))


def cell_series(cell: dict) -> dict[int, float] | None:
    """A backfill cell result's daily series; None when it has no trade log (an old summary)."""
    log = cell.get("trade_log")
    if log is None:
        return None
    f = cell.get("trade_fields") or ["open", "exit", "side", "r"]
    ie, ir = f.index("exit"), f.index("r")
    days = cell.get("days")
    if days is None:
        if not (cell.get("start") and cell.get("end")):
            return None
        days = weekdays(cell["start"], cell["end"])
    return daily_series([(t[ie], t[ir]) for t in log], days)


def dedup_cells(cells: list[dict]) -> tuple[list[dict], int]:
    """A version's cells with each trade counted once: tracks of one symbol that fire the same trade (same symbol,
    entry time and side, e.g. a fixed-time rule listed on M1 and M5) are pooled twice otherwise, doubling n and
    narrowing every interval. The first cell keeps the trade; a later cell's copy of it is dropped from its log
    (a cell without a log is left as it is). Returns (cells with `trade_log` filtered and `trades` set, trades dropped)."""
    seen: set[tuple] = set()
    out, dropped = [], 0
    for c in cells:
        log = c.get("trade_log")
        if log is None:
            out.append(c)
            continue
        f = c.get("trade_fields") or ["open", "exit", "side", "r"]
        if "open" not in f or "side" not in f:
            out.append(c)
            continue
        sym = c.get("symbol") or (c["cell"].split("|")[1:2] or [None])[0] if c.get("cell") else c.get("symbol")
        if not sym:                                     # no way to tell the symbol: never merge on a guess
            out.append(c)
            continue
        io, isd = f.index("open"), f.index("side")
        keep = []
        for t in log:
            k = (sym, t[io], t[isd])
            if k in seen:
                continue
            seen.add(k)
            keep.append(t)
        if len(keep) != len(log):
            dropped += len(log) - len(keep)
            c = {**c, "trade_log": keep, "trades": len(keep)}
            c.pop("trades_r", None)
        out.append(c)
    return out, dropped


def _mean_sd(xs: list[float]) -> tuple[float, float] | None:
    n = len(xs)
    if n < 2:
        return None
    m = sum(xs) / n
    return m, math.sqrt(sum((x - m) ** 2 for x in xs) / (n - 1))


def sd_day(series: dict[int, float]) -> float | None:
    ms = _mean_sd(list(series.values()))
    return ms[1] if ms else None


def score(series: dict[int, float]) -> float | None:
    """total ÷ (sd × √days); None under 2 days or with no swing at all."""
    xs = list(series.values())
    ms = _mean_sd(xs)
    if not ms or ms[1] <= 0:
        return None
    return sum(xs) / (ms[1] * math.sqrt(len(xs)))


def stats(series: dict[int, float] | None) -> dict:
    """{score, sd_day, days} rounded for a summary; empty without a series."""
    if not series:
        return {}
    s, sd = score(series), sd_day(series)
    return {"score": None if s is None else round(s, 4), "sd_day": None if sd is None else round(sd, 5),
            "score_days": len(series)}


def _diff(a: dict[int, float], b: dict[int, float], sa: float, sb: float, days: list[int]) -> dict | None:
    d = [b.get(k, 0.0) / sb - a.get(k, 0.0) / sa for k in days]
    ms = _mean_sd(d)
    if not ms:
        return None
    m, sd = ms
    se = sd / math.sqrt(len(d))
    return {"mean": m, "se": se, "z": (m / se) if se > 0 else (0.0 if m == 0 else math.copysign(math.inf, m)),
            "days": len(d)}


def paired(a: dict[int, float], b: dict[int, float]) -> dict | None:
    """b's gain over a, day by day, both scaled to a daily sd of 1 (profit at equal swing), over the union of
    their days (a day only one has counts 0 for the other). {mean, se, z, days, years: {year: {mean, se, z, days}},
    year_share: the share of years with a mean gain ≥ 0}. None when either has no swing."""
    sa, sb = sd_day(a), sd_day(b)
    if not sa or not sb:
        return None
    days = sorted(set(a) | set(b))
    out = _diff(a, b, sa, sb, days)
    if out is None:
        return None
    by_year: dict[int, list[int]] = {}
    for k in days:
        by_year.setdefault(to_date(k).year, []).append(k)
    years = {y: r for y, ks in sorted(by_year.items()) if (r := _diff(a, b, sa, sb, ks)) is not None}
    out["years"] = years
    out["year_share"] = (sum(1 for r in years.values() if r["mean"] >= 0) / len(years)) if years else None
    return out


def cost_ok(r_a_trade: float | None, cost_r: float | None, multiple: float = 1.0) -> bool:
    """The cost guard: R a trade after costs ≥ `multiple` × the round-trip cost a trade in R (the cell's `cost_r`,
    T-22), i.e. the edge before costs at least (1 + multiple) × the costs. Unknown costs pass; unknown R fails."""
    if r_a_trade is None:
        return False
    if cost_r is None:
        return True
    return float(r_a_trade) >= multiple * float(cost_r)
