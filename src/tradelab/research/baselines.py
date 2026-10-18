"""The long-term baselines (PLAN.md direction 9 part 1, owner 2026-10-12) → results/BASELINES.md, results/data/baselines.csv.

The yardstick for every long-only candidate: what simply holding a symbol, or a plain long-only trend rule on it, made
over 3Y / 5Y / 10Y after costs and swaps. A drift strategy (the gold breakouts, GER40 long) is judged against these on
one scale: the swing score (evolver/score.py, I-024: total ÷ (sd of the daily result × √days)) and the worst drawdown
measured in days of swing (drawdown ÷ the daily sd), both unit-free, so a symbol's points and a strategy's R compare.

    hold     buy at the period's first D1 open, sell at its last D1 close
    sma200   long while the last D1 close is above the 200-day average of D1 closes, else flat
    mom12    long while the last D1 close is above the close 252 D1 bars before it (12-month momentum), else flat
    mom12v   long while that 12-month rise is more than half the year's own volatility (the sd of the last 63 daily
             close changes × √252): the strength law (K-trends-011) at the slow end, a strong year held, else flat

One unit held, not compounded (a point is a point in 2016 and 2026); the trend rules decide on a D1 close and fill at
the next D1 open, so they never see a price before they trade on it. Costs (config/costs.yaml, execution/costs.py)
on every entry and exit: the spread and half the commission in, half the commission out, a market fill's slippage
both ways; the good-hours spread (a slow trade picks its hour). Swaps (backtest/extra.py) on every rollover held, the
triple one three times: a swap the broker would pay us counts 0, as in every backtest. Every D1 bar of the period is
a day of the daily series, the flat ones included; a day is marked to market (open to next open).

The periods are the backfill's (research/backfill.py `period_range`): they end where the 6-month holdout begins, and
no bar past that end is read. A symbol whose history starts after a period's start (or, for a trend rule, too late
for its 252 bars of warm-up) has no figure for it. Bars come from the Lab's M1 cache only: nothing is downloaded.
A baseline is a yardstick, not a candidate: nothing is chosen from this table, so it adds no trial to the evidence
ledger; a rule taken from it to trade becomes a strategy file, backfilled and counted like any.

    ready(data, now) · step(root, data, now)   the knowledge lane's weekly turn (and when the periods move)
    measure(rows, rule, start, symbol, ...)    one rule on D1 rows → its figures (pure)
    run(root, data, now) -> [row, ...]         every active symbol × rule × period
"""
from __future__ import annotations

import csv
import json
import math
import os
from datetime import datetime, timedelta, timezone
from pathlib import Path

import numpy as np

UTC = timezone.utc
EVERY_DAYS = 7
PERIODS = ("3Y", "5Y", "10Y")
RULES = {"hold": "buy and hold", "sma200": "long above the 200-day average", "mom12": "long while up over 12 months",
         "mom12v": "long while up over 12 months by more than half its yearly volatility"}
SMA_N, MOM_N = 200, 252
VOL_N, VOL_K = 63, 0.5                 # mom12v: the daily changes its volatility is read from, the share of it needed
WARMUP = MOM_N + 1                     # D1 bars a trend rule needs before the period starts
LOAD_BACK = timedelta(days=420)        # calendar days loaded before a period for that warm-up (crypto: 7 bars a week)
SLACK = timedelta(days=7)
YEAR_S = 365 * 86400              # history starting this soon after a period's start still covers it
CHUNK = timedelta(days=366)            # the M1 read a load at a time
CSV = Path("results") / "data" / "baselines.csv"
MD = Path("results") / "BASELINES.md"
COLS = ("symbol", "rule", "period", "start", "end", "days", "entries", "exposure", "total_pct", "a_year_pct",
        "swaps_pct", "costs_pct", "score", "dd_pct", "dd_sd", "worst_12m_end", "worst_12m_pct", "note")


# ---------------- one rule on one symbol's D1 bars (pure) ----------------
def positions(close: np.ndarray, rule: str, i0: int) -> np.ndarray | None:
    """pos[j] for bars i0..n-1: 1 = long during bar j (decided on closes up to bar j-1), 0 = flat. None when a
    trend rule has too few bars before i0."""
    n = len(close)
    if rule == "hold":
        return np.ones(n - i0)
    if i0 < WARMUP:
        return None
    prev = close[i0 - 1:n - 1]                                    # the last close known when bar j opens
    if rule == "sma200":
        c = np.concatenate([[0.0], np.cumsum(close)])
        j = np.arange(i0, n)
        avg = (c[j] - c[j - SMA_N]) / SMA_N                       # closes j-200 .. j-1
        return (prev > avg).astype(np.float64)
    if rule == "mom12":
        return (prev > close[i0 - 1 - MOM_N:n - 1 - MOM_N]).astype(np.float64)
    if rule == "mom12v":
        d = np.diff(close)                                        # d[k] = close[k+1] - close[k]
        vol = np.array([d[j - 1 - VOL_N:j - 1].std() for j in range(i0, n)]) * math.sqrt(252)   # changes up to j-1
        return (prev - close[i0 - 1 - MOM_N:n - 1 - MOM_N] > VOL_K * vol).astype(np.float64)
    raise ValueError(f"unknown baseline rule {rule!r}")


def day_label(t: float) -> int:
    """A D1 bar's day: the one it mostly covers (an FX bar opens 17:00 New York the evening before)."""
    from ..evolver.score import day_of
    return day_of(int(t) + 43200)


def rollovers(t: np.ndarray, day, triple: str) -> np.ndarray:
    """The rollovers charged between each D1 open and the next (backtest/extra.py `nights`): len(t) - 1 values."""
    from ..backtest.extra import nights
    return np.array([nights(a, b, day, triple) for a, b in zip(t[:-1].tolist(), t[1:].tolist())], dtype=np.float64)


def measure(rows: np.ndarray, rule: str, start: datetime, costs=None, extra=None, day=None,
            rolls: np.ndarray | None = None) -> dict | None:
    """One rule over the D1 rows [time, open, high, low, close, volume] from `start` to the last row (the rows before
    `start` are its warm-up). `costs`: execution.costs.Costs (None = none); `extra`: backtest.extra.Extra (swaps);
    `day`: the symbol's trading day (symbols.trading_day); `rolls`: `rollovers` of these rows, when already counted.
    None without bars or a needed warm-up."""
    from ..evolver.score import score
    rows = np.asarray(rows, dtype=np.float64)
    if len(rows) < 2:
        return None
    t, o, c = rows[:, 0], rows[:, 1], rows[:, 4]
    i0 = int(np.searchsorted(t, start.timestamp(), "left"))
    n = len(rows)
    if n - i0 < 2:
        return None
    pos = positions(c, rule, i0)
    if pos is None:
        return None
    nxt = np.append(o[i0 + 1:], c[-1])                            # held from this open to the next (the last: its close)
    move = pos * (nxt - o[i0:])
    held_prev = np.append(0.0, pos[:-1])
    held_next = np.append(pos[1:], 0.0)
    ins, outs = (pos > held_prev), (pos > held_next)
    cin = cout = 0.0
    if costs is not None:
        slip = costs.market_slip * costs.slippage
        cin, cout = costs.spread + costs.commission / 2 + slip, costs.commission / 2 + slip
    cost = ins * cin + outs * cout
    swap = np.zeros(n - i0)
    if extra is not None and extra.swap_long and day is not None:
        k = rolls[i0:n - 1] if rolls is not None else rollovers(t[i0:], day, extra.triple)
        swap[:-1] = pos[:-1] * k * extra.swap_long                # the last bar sells at its close, before the rollover
    pnl = move - cost + np.minimum(swap, 0.0)                     # a swap paid to us counts 0 (config/costs.yaml)
    days: dict[int, float] = {}
    for tt, x in zip(t[i0:].tolist(), pnl.tolist()):
        d = day_label(tt)
        days[d] = days.get(d, 0.0) + x
    base = o[i0]
    eq = np.cumsum(pnl)
    dd = float(np.min(eq - np.maximum.accumulate(np.maximum(eq, 0.0))))     # from the peak, the start counting as 0
    sd = float(np.std(pnl, ddof=1)) if len(pnl) > 1 else 0.0
    years = max((t[-1] - t[i0]) / (365.25 * 86400), 1 / 365.25)
    w_end, w_pnl = worst_12m(t[i0:], eq)
    sc = score(days)
    pct = lambda x: round(100.0 * float(x) / float(base), 2)       # noqa: E731
    return {"days": len(days), "entries": int(ins.sum()), "exposure": round(float(pos.mean()), 3),
            "total_pct": pct(pnl.sum()), "a_year_pct": round(100.0 * float(pnl.sum()) / float(base) / float(years), 2),
            "swaps_pct": pct(np.minimum(swap, 0.0).sum()), "costs_pct": pct(-cost.sum()),
            "score": None if sc is None else round(sc, 3), "dd_pct": pct(dd),
            "dd_sd": round(dd / sd, 1) if sd > 0 else None,
            "worst_12m_end": None if w_end is None else f"{datetime.fromtimestamp(w_end + 43200, UTC):%Y-%m-%d}",
            "worst_12m_pct": None if w_end is None else pct(w_pnl)}


def worst_12m(t: np.ndarray, eq: np.ndarray) -> tuple[float | None, float]:
    """The worst result over any 365 days (the time of the window's last bar, its result); (None, 0) under a year."""
    if len(t) < 2 or t[-1] - t[0] < YEAR_S:
        return None, 0.0
    j = np.flatnonzero(t - t[0] >= YEAR_S)
    i = np.searchsorted(t, t[j] - YEAR_S, "right")             # the window holds the bars after t[j] - 365 days
    before = np.where(i > 0, eq[np.maximum(i - 1, 0)], 0.0)
    w = eq[j] - before
    k = int(np.argmin(w))
    return float(t[j[k]]), float(w[k])


# ---------------- the Lab's bars (read only) ----------------
class _ReadOnly:
    """A bar source that never fetches: the baselines read only what the Lab's cache already holds."""

    def __init__(self, name: str):
        self.name = name

    def fetch(self, symbol, tf, start, end):
        return []


def d1_rows(cache, symbol: str, start: datetime, end: datetime, chunk: timedelta = CHUNK) -> np.ndarray:
    """D1 rows opening in [start, end) over every fetched M1 range (a gap in the history splits the load), never
    reading a minute at or past `end`. Read a year at a time (ten years of M1 at once is ~200 MB): each chunk starts
    just after the last bar the one before returned, so the bar across a boundary is read whole by the next."""
    parts, last = [], -math.inf
    for s, e in cache.coverage(symbol):
        a, b = max(start.timestamp(), s, last + 1), min(end.timestamp(), e)
        while a < b:
            z = min(b, a + chunk.total_seconds())
            r = cache.load_rows(symbol, "D1", datetime.fromtimestamp(a, UTC), datetime.fromtimestamp(z, UTC),
                                until=datetime.fromtimestamp(z, UTC))
            if len(r):
                parts.append(r)
                last = float(r[-1, 0])
            a = z if z >= b or not len(r) else last + 1        # the bar still open at z: whole in the next chunk
    if not parts:
        return np.empty((0, 6))
    rows = np.concatenate(parts)
    _, keep = np.unique(rows[:, 0], return_index=True)
    return rows[np.sort(keep)]


def run(root: Path, data: Path, now: datetime | None = None, cache=None) -> list[dict]:
    """Every active symbol (control/symbols.yaml; else every symbol in the cache) × rule × period."""
    from ..backtest.extra import extra_for
    from ..execution.costs import NoCosts, costs_for
    from ..market.bar_cache import BarCache
    from ..symbols import active_symbols, trading_day
    from . import progress
    from .backfill import holdout_start, period_range
    from .topup import bars_dir
    now = now or datetime.now(UTC)
    if cache is None:
        bars = bars_dir(data)
        if bars is None or not bars.is_dir():
            return []
        cache = BarCache(bars.parent, _ReadOnly(bars.name))
    have = sorted(p.parent.name for p in cache.root.glob(f"{cache.source.name}/*/M1"))
    act = active_symbols(root)
    symbols = [s for s in have if act is None or s in act]
    sealed = holdout_start(now)
    ranges = {p: period_range(p, now) for p in PERIODS}
    first = min(a for a, _ in ranges.values()) - LOAD_BACK
    out = []
    for i, sym in enumerate(symbols):
        progress.part(i, len(symbols), outer=True)
        try:
            costs = costs_for(sym, root)
        except NoCosts:
            out += [_row(sym, r, p, ranges[p], None, "no costs in config/costs.yaml") for p in PERIODS for r in RULES]
            continue
        extra, day = extra_for(sym, root), trading_day(sym, root)
        rows = d1_rows(cache, sym, first, sealed)
        rolls = rollovers(rows[:, 0], day, extra.triple) if len(rows) and extra.swap_long else None
        since = datetime.fromtimestamp(rows[0, 0], UTC) if len(rows) else None
        for p in PERIODS:
            a, b = ranges[p]
            part = rows[rows[:, 0] < b.timestamp()] if len(rows) else rows
            for r in RULES:
                if since is None or since > a + SLACK:
                    got, note = None, f"history from {since:%Y-%m-%d}" if since else "no bars"
                else:
                    got = measure(part, r, a, costs, extra, day, rolls)
                    note = "" if got else "too little warm-up"
                out.append(_row(sym, r, p, (a, b), got, note))
    progress.part(len(symbols), len(symbols), outer=True)
    return out


def _row(sym: str, rule: str, period: str, rng, got: dict | None, note: str) -> dict:
    a, b = rng
    return {"symbol": sym, "rule": rule, "period": period, "start": f"{a:%Y-%m-%d}", "end": f"{b:%Y-%m-%d}",
            **(got or {}), "note": note}


# ---------------- the report ----------------
def _cell(r: dict | None) -> str:
    if not r or r.get("total_pct") in (None, ""):
        return "–"
    sc = "–" if r.get("score") in (None, "") else f"{float(r['score']):.2f}"
    dd = "–" if r.get("dd_sd") in (None, "") else f"{float(r['dd_sd']):.0f}"
    return f"{float(r['total_pct']):+.0f}% · {sc} · {dd}"


def report(rows: list[dict], now: datetime) -> str:
    by = {(r["symbol"], r["rule"], r["period"]): r for r in rows}
    syms = sorted({r["symbol"] for r in rows})
    lines = [f"# Long-term baselines ({now:%Y-%m-%d %H:%M} UTC)", "",
             "What holding a symbol, or a plain long-only trend rule on it, made after costs and swaps: the yardstick "
             "for every long-only candidate (PLAN.md direction 9; src/tradelab/research/baselines.py). One unit held, "
             "not compounded; D1 bars; the periods end where the 6-month holdout begins.", "",
             "Each cell: **total % of the starting price · swing score · worst drawdown in days of swing** "
             "(drawdown ÷ the daily sd). The swing score is the one strategies get (total ÷ (daily sd × √days)): "
             "compare it, not the %. Rules: " + "; ".join(f"`{k}` {v}" for k, v in RULES.items()) + ".", ""]
    for p in reversed(PERIODS):
        span = next((f"{r['start']} to {r['end']}" for r in rows if r["period"] == p), "")
        lines += [f"## {p} ({span})", "", "| symbol | " + " | ".join(RULES) + " | swaps (hold) | worst 12 months (hold) |",
                  "|---|" + "---|" * (len(RULES) + 2)]
        for s in syms:
            h = by.get((s, "hold", p)) or {}
            note = h.get("note") or ""
            sw = f"{float(h['swaps_pct']):+.0f}%" if h.get("swaps_pct") not in (None, "") else (note or "–")
            wy = (f"{float(h['worst_12m_pct']):+.0f}% to {h['worst_12m_end']}"
                  if h.get("worst_12m_end") not in (None, "") else "–")
            lines.append(f"| {s} | " + " | ".join(_cell(by.get((s, r, p))) for r in RULES) + f" | {sw} | {wy} |")
        lines.append("")
    lines += ["Numbers: results/data/baselines.csv (also entries, exposure, costs, % a year, drawdown in %)."]
    return "\n".join(lines) + "\n"


def write(root: Path, rows: list[dict], now: datetime) -> None:
    root = Path(root)
    (root / CSV).parent.mkdir(parents=True, exist_ok=True)
    with (root / CSV).open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=COLS, extrasaction="ignore", lineterminator="\n")
        w.writeheader()
        for r in rows:
            w.writerow({k: ("" if r.get(k) is None else r.get(k)) for k in COLS})
    (root / MD).write_text(report(rows, now), encoding="utf-8", newline="\n")


# ---------------- the knowledge lane's turn ----------------
def state_path(data: Path) -> Path:
    return Path(data) / "research" / "baselines.json"


def _load(data: Path) -> dict:
    try:
        return json.loads(state_path(data).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}


def due(data: Path, now: datetime | None = None) -> bool:
    """Never run, a week since, the periods moved (a new month moved the holdout's start), or a rule was added."""
    from .backfill import holdout_start
    now = now or datetime.now(UTC)
    st = _load(data)
    last = st.get("last_run")
    return (not last or datetime.fromisoformat(last) <= now - timedelta(days=EVERY_DAYS)
            or st.get("end") != holdout_start(now).date().isoformat() or st.get("rules", list(RULES)[:3]) != list(RULES))


def ready(data: Path, now: datetime | None = None) -> bool:
    """Due, and there is an M1 cache to read."""
    from .topup import bars_dir
    if not due(data, now):
        return False
    bars = bars_dir(data)
    return bars is not None and any(bars.glob("*/M1/*.csv.gz"))


def step(root: Path, data: Path, now: datetime | None = None) -> str | None:
    """Measure and write results/BASELINES.md and results/data/baselines.csv. None when not due."""
    from .backfill import holdout_start
    now = now or datetime.now(UTC)
    if not due(data, now):
        return None
    rows = run(root, data, now)
    if not rows:
        return None
    write(root, rows, now)
    p = state_path(data)
    p.parent.mkdir(parents=True, exist_ok=True)
    tmp = p.with_suffix(".tmp")
    tmp.write_text(json.dumps({"last_run": now.isoformat(timespec="seconds"),
                               "end": holdout_start(now).date().isoformat(), "rules": list(RULES)}),
                   encoding="utf-8")
    os.replace(tmp, p)
    n = sum(1 for r in rows if r.get("total_pct") is not None)
    return f"baselines: {n} of {len(rows)} figures → results/BASELINES.md"
