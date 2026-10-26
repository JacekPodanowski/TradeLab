"""A weekly check of the Lab's M1 bars for bad bars (tools audit A-13) → results/DATA.md.

Report only: nothing is changed or dropped. A bad tick can make a fake signal or a fake stop-out in every backtest
that reads it, so the Executor reads the suspects and decides (a month can be fetched again). Per symbol and month:
- **broken** bars: high below low, open or close outside [low, high], a price ≤ 0;
- **spikes**: a bar whose range is over SPIKE_X times the month's median M1 range; a *wick* spike (body under a
  fifth of the range) is the typical bad tick, a big body is usually real news;
- **jumps**: two consecutive minutes whose open and previous close differ by over JUMP_X median ranges.
Beside the checks, each Friday's last M1 close in New York time (tools audit A-07): `flatten.before_weekend` without
`flatten.at` closes on the last bar that closes by the symbol's cutoff (symbols.weekend_cutoff: 16:45 New York, or 15
minutes before the measured close listed in symbols.WEEK_CLOSE_NY), so on a symbol whose week ends earlier (the
European indices at ~16:00) and isn't listed a track whose last Friday bar closes too early never fires and holds
over the weekend. The report shows, per symbol over its last FRIDAYS Fridays, its cutoff, how often each timeframe
misses it, and the WEEK_CLOSE_NY line that would fix a symbol held over the weekend.
Months are re-checked only when their file changed (data/research/datacheck.json), so a weekly pass after the
first one reads only the new month.
"""
from __future__ import annotations

import csv
import gzip
import json
import os
import statistics
from datetime import datetime, timedelta, timezone
from pathlib import Path

UTC = timezone.utc
EVERY_DAYS = 7
SPIKE_X = 40.0
JUMP_X = 40.0
EXAMPLES = 5
FRIDAYS = 52                                  # the weekend cutoff is read over the last year's Fridays (hours change)
WEEKEND_TFS = (("M1", 1), ("M5", 5), ("M15", 15), ("M30", 30), ("H1", 60))   # H4 is UTC-aligned: not judged here


def state_path(data: Path) -> Path:
    return Path(data) / "research" / "datacheck.json"


def _load(data: Path) -> dict:
    try:
        return json.loads(state_path(data).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {"last_run": None, "months": {}}


def _save(data: Path, st: dict) -> None:
    p = state_path(data)
    p.parent.mkdir(parents=True, exist_ok=True)
    tmp = p.with_suffix(".tmp")
    tmp.write_text(json.dumps(st, indent=1), encoding="utf-8")
    os.replace(tmp, p)


def due(data: Path, now: datetime | None = None) -> bool:
    last = _load(data).get("last_run")
    now = now or datetime.now(UTC)
    return not last or datetime.fromisoformat(last) <= now - timedelta(days=EVERY_DAYS)


def ready(data: Path, now: datetime | None = None) -> bool:
    """Due, and there is an M1 cache to check (no cache: nothing to do, the rotation moves on)."""
    from .topup import bars_dir
    if not due(data, now):
        return False
    bars = bars_dir(data)
    return bars is not None and any(bars.glob("*/M1/*.csv.gz"))


def _iso(t: int) -> str:
    return datetime.fromtimestamp(t, UTC).strftime("%Y-%m-%d %H:%M")


def check_month(rows: list[tuple]) -> dict:
    """rows = [(time, open, high, low, close), ...] in time order → counts and a few examples."""
    out = {"bars": len(rows), "broken": 0, "spikes": 0, "wick_spikes": 0, "jumps": 0, "examples": []}
    ranges = [h - lo for _, _, h, lo, _ in rows if h > lo]
    med = statistics.median(ranges) if ranges else 0.0
    prev = None
    for t, o, h, lo, c in rows:
        why = None
        if h < lo or not (lo <= o <= h) or not (lo <= c <= h) or min(o, h, lo, c) <= 0:
            out["broken"] += 1
            why = f"broken o {o:g} h {h:g} l {lo:g} c {c:g}"
        elif med > 0 and h - lo > SPIKE_X * med:
            out["spikes"] += 1
            wick = abs(c - o) < 0.2 * (h - lo)
            out["wick_spikes"] += wick
            why = f"{'wick ' if wick else ''}spike: range {h - lo:g} = {(h - lo) / med:.0f}x the month's median"
        if prev is not None and t - prev[0] == 60 and med > 0 and abs(o - prev[4]) > JUMP_X * med:
            out["jumps"] += 1
            why = why or f"jump: open {o:g} vs previous close {prev[4]:g} ({abs(o - prev[4]) / med:.0f}x)"
        if why and len(out["examples"]) < EXAMPLES:
            out["examples"].append(f"{_iso(t)} {why}")
        prev = (t, o, h, lo, c)
    out["median_range"] = med
    out["fridays"] = fridays(rows)
    return out


def fridays(rows: list[tuple]) -> dict[str, int]:
    """Each Friday (New York date) → the minute of day its last M1 bar closes, New York time (1440 = midnight)."""
    from zoneinfo import ZoneInfo
    ny, out = ZoneInfo("America/New_York"), {}
    for t, *_ in rows:
        d = datetime.fromtimestamp(t, UTC).astimezone(ny)       # the bar's open, so a bar closing at 00:00 stays Friday's
        if d.weekday() == 4:
            out[d.strftime("%Y-%m-%d")] = d.hour * 60 + d.minute + 1
    return out


def weekend_misses(closes: list[int], cutoff: int) -> dict[str, float]:
    """Per timeframe, the share of these Fridays on which no bar fires the weekend cutoff: the bar holding the last
    minute closes at the next multiple of the timeframe, and fires only when that close + the timeframe > cutoff."""
    out = {}
    for tf, m in WEEKEND_TFS:
        miss = sum(1 for c in closes if -(-c // m) * m + m <= cutoff)
        out[tf] = miss / len(closes) if closes else 0.0
    return out


def _read(p: Path) -> list[tuple]:
    with gzip.open(p, "rt", newline="") as f:
        rows = [r for r in csv.reader(f) if r and r[0] != "time"]
    return sorted((int(r[0]), float(r[1]), float(r[2]), float(r[3]), float(r[4])) for r in rows)


def run(data: Path, bars: Path, now: datetime | None = None, stop=None) -> dict:
    """Check every month file under bars/<SYMBOL>/M1/ that changed since the last pass; returns the state."""
    now = now or datetime.now(UTC)
    st = _load(data)
    months = st.setdefault("months", {})
    from . import progress
    files = sorted(Path(bars).glob("*/M1/*.csv.gz"))
    for i, p in enumerate(files):
        if stop is not None and stop.is_set():
            break
        try:
            progress.part(i, len(files))          # a scheduler worker's 10% steps; stopped: the months so far are kept
        except progress.Cancelled:
            _save(data, st)
            raise
        key = f"{p.parent.parent.name}/{p.name[:7]}"
        stamp = p.stat().st_mtime_ns
        old = months.get(key) or {}
        if old.get("stamp") == stamp and ("fridays" in old or old.get("error")):
            continue
        try:
            res = check_month(_read(p))
        except (OSError, ValueError, EOFError) as e:
            res = {"bars": 0, "broken": 0, "spikes": 0, "wick_spikes": 0, "jumps": 0, "examples": [], "fridays": {},
                   "error": f"{type(e).__name__}: {e}"[:200]}
        months[key] = {**res, "stamp": stamp}
    else:
        st["last_run"] = now.isoformat(timespec="seconds")
    _save(data, st)
    return st


def report(st: dict, now: datetime | None = None) -> str:
    now = now or datetime.now(UTC)
    by_sym: dict[str, dict] = {}
    for key, m in sorted((st.get("months") or {}).items()):
        sym, month = key.split("/")
        s = by_sym.setdefault(sym, {"months": 0, "bars": 0, "broken": 0, "spikes": 0, "wick_spikes": 0, "jumps": 0,
                                    "errors": 0, "worst": []})
        s["months"] += 1
        for k in ("bars", "broken", "spikes", "wick_spikes", "jumps"):
            s[k] += int(m.get(k) or 0)
        s["errors"] += bool(m.get("error"))
        bad = int(m.get("broken") or 0) + int(m.get("wick_spikes") or 0) + int(m.get("jumps") or 0)
        if bad or m.get("error"):
            s["worst"].append((bad, month, m))
    lines = [f"# DATA · {now:%Y-%m-%d}", "",
             "The research worker's weekly check of the M1 bars (tools audit A-13; src/tradelab/research/datacheck.py). "
             f"Report only, nothing is changed. Spike = range over {SPIKE_X:g}x the month's median M1 range (wick = "
             f"body under a fifth of it: the typical bad tick); jump = consecutive minutes over {JUMP_X:g}x apart.",
             f"Last full pass: {st.get('last_run') or 'not finished yet'}.", "",
             "| symbol | months | bars | broken | spikes | of them wick | jumps | unreadable |",
             "|---|---|---|---|---|---|---|---|"]
    for sym, s in by_sym.items():
        lines.append(f"| {sym} | {s['months']} | {s['bars']:,} | {s['broken']} | {s['spikes']} | {s['wick_spikes']} | "
                     f"{s['jumps']} | {s['errors']} |")
    worst = [(b, sym, mo, m) for sym, s in by_sym.items() for b, mo, m in s["worst"]]
    if worst:
        lines += ["", "## Suspect months (broken bars, wick spikes or jumps; first examples)", ""]
        for b, sym, mo, m in sorted(worst, key=lambda x: -x[0])[:20]:
            lines.append(f"- {sym} {mo}: {b} suspect" + (f", unreadable ({m['error']})" if m.get("error") else "")
                         + "".join(f"\n  - {x}" for x in m.get("examples") or []))
    else:
        lines += ["", "No suspect month."]
    return "\n".join(lines + weekend(st)) + "\n"


def _hm(m: int) -> str:
    return f"{m // 60:02d}:{m % 60:02d}"


def weekend(st: dict) -> list[str]:
    """DATA.md's weekend section: each symbol's Friday close and the timeframes its weekend cutoff misses."""
    from ..symbols import WEEK_CLOSE_NY, WEEKEND_MARGIN, WEEKEND_NY, weekend_cutoff
    by_sym: dict[str, dict[str, int]] = {}
    for key, m in (st.get("months") or {}).items():
        days = by_sym.setdefault(key.split("/")[0], {})
        for d, c in (m.get("fridays") or {}).items():       # a Friday evening in New York can open the next UTC month
            days[d] = max(days.get(d, 0), int(c))
    if not any(by_sym.values()):
        return []
    tfs = [tf for tf, _ in WEEKEND_TFS]
    lines = ["", "## The Friday close and the weekend flatten (tools audit A-07)", "",
             f"`flatten.before_weekend` without `flatten.at` closes on the last bar that closes by the symbol's cutoff: "
             f"{_hm(WEEKEND_NY)} New York, or 15 minutes before its measured close in `WEEK_CLOSE_NY` "
             f"(src/tradelab/symbols.py). Each symbol's last M1 close on its last {FRIDAYS} Fridays (New York time; a "
             "holiday's early close counts) and the share of them on which a track of that timeframe never fires and "
             "holds over the weekend.",
             "", "| symbol | Fridays | close: median | earliest | latest | cutoff | "
             + " | ".join(f"misses {tf}" for tf in tfs) + " |",
             "|---|---|---|---|---|---|" + "---|" * len(tfs)]
    late, add = [], []
    for sym, days in sorted(by_sym.items()):
        closes = [days[d] for d in sorted(days)[-FRIDAYS:]]
        if not closes:
            continue
        median, cut = int(statistics.median(closes)), weekend_cutoff(sym)
        miss = weekend_misses(closes, cut)
        lines.append(f"| {sym} | {len(closes)} | {_hm(median)} | {_hm(min(closes))} | {_hm(max(closes))} | {_hm(cut)} | "
                     + " | ".join(f"{miss[tf]:.0%}" for tf in tfs) + " |")
        bad = [tf for tf in tfs if miss[tf] >= 0.5]
        if bad:
            late.append(f"{sym} ({', '.join(bad)})")
            if sym not in WEEK_CLOSE_NY and median - WEEKEND_MARGIN < WEEKEND_NY:
                add.append(f'"{sym}": {median // 60} * 60' + (f" + {median % 60}" if median % 60 else "")
                           + f",   # {_hm(median)} New York: median of {len(closes)} Fridays, results/DATA.md")
    lines += ["", ("**Held over the weekend on most Fridays:** " + "; ".join(late) + ". A strategy there needs "
                   "`flatten.at` before the close, or the symbol's measured close in `WEEK_CLOSE_NY` (A-07, T-200).")
              if late else "Every timeframe fires the cutoff on most Fridays."]
    if add:
        lines += ["", "The lines for `WEEK_CLOSE_NY` in src/tradelab/symbols.py (then a backfill of every family using "
                      "`before_weekend` on them):", "", "```python", *add, "```"]
    return lines


def step(root: Path, data: Path, stop=None, now: datetime | None = None) -> str | None:
    """The research worker's weekly turn: check, then write results/DATA.md. None when not due."""
    from .topup import bars_dir
    now = now or datetime.now(UTC)
    if not due(data, now):
        return None
    bars = bars_dir(data)
    if bars is None or not bars.is_dir():
        return None
    st = run(data, bars, now, stop)
    out = Path(root) / "results" / "DATA.md"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(report(st, now), encoding="utf-8", newline="\n")
    n = sum(int(m.get("broken") or 0) + int(m.get("wick_spikes") or 0) + int(m.get("jumps") or 0)
            for m in st["months"].values())
    return f"data check: {len(st['months'])} months, {n} suspect bars → results/DATA.md"
