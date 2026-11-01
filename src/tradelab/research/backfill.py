"""Backfill: backtest every strategy version on the past 1, 3, 5 and 10 years, one cell at a time.

A cell = strategy version x symbol x timeframe x period (1Y, 3Y, 5Y, 10Y). Its state is one of
empty, running, paused, done, failed, blocked, and for the long periods also held (waiting for the 3Y
result); any cell is held while its symbol's M1 history is still downloading (a cell would fetch the missing years
through the Trader, which the broker rate-limits: formations/widen.py `downloading`). A done cell measured under an older cost model
(`costs_v` below the backtester's COSTS_V) is `stale`: it runs again on fresh dates, its old result file kept
as `<name>.costs_v<N>.json` for comparison; a stale 3Y cell holds its 5Y/10Y cells until it is redone, and
their place in the queue is decided again on the new result (`backfill.rerun_old_costs` in control/bot.yaml).

The periods are steps, not a rolling window (owner, 2026-09-29): 1Y is the goal for every track, then 3Y
for every track; 5Y and 10Y run in the spare time once the 3Y cell is done: first on tracks whose 3Y cell is promising
(the screen) or whose 1Y or 3Y net result is positive (owner, 2026-10-05), the other tracks last, as `spare` tasks that
take a core only when no lane has other work (owner, 2026-10-06: the faster engine affords them). A cell's dates are fixed when it first starts,
and a done cell stays done (unless the cost model changed: stale, above).

Queue order (the research scheduler's backtests lane, research/planners.py):
  0. paused/running cells (resume from their checkpoint)
  1. empty 1Y cells of prioritised versions (a new version, or "Run next")
  2. all other empty and stale 1Y cells, then 3. 3Y, then 4. 5Y and 5. 10Y of promising tracks
  6. failed cells, retried once (after that they wait for you)
  then the same order again for the 5Y/10Y cells of the other tracks (spare: only when the whole Lab has nothing else to do)
In the Lab every cell is one task on the research scheduler's cores (docs/CORES.md): `begin`, then the whole cell
through backtest.run.backtest in a worker, then `record`; a stopped cell (research asleep) keeps its place and
resumes from that month (`reset`, research/planners.py).
A shell's batch (`run_batch`) does the same side by side; `run_cell` (month by month, checkpointed) remains for the
holdout and the tests.

Every period ends where the HOLDOUT begins: the last 6 full months are never backfilled, ranked or read
(docs/EVOLUTION.md, I-002). They are the sealed envelope: `open_holdout()` (`tradelab research holdout`)
runs a version's HO cells only for its final check, keeps the result in data/ (never in results/) and
records every opening, because a second look is no longer out of sample.

`run_cell` checkpoints after each month of data, so a pause never loses more than a month.
The backtest engine is README Phase 3 and not built yet: until it exists, a cell still downloads and
caches its bars, then waits as `blocked`. Nothing is faked.
"""
from __future__ import annotations

import json
import logging
import math
import os
import threading
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Callable, Protocol

import yaml

from ..codeversion import code_commit
from ..evolver.score import bar_days, cell_series, combine, stats as score_stats
from ..sync.client import TraderError, TraderUnreachable

log = logging.getLogger("tradelab.backfill")
UTC = timezone.utc
PERIODS = ("1Y", "3Y", "5Y", "10Y")
HOLDOUT = "HO"
HOLDOUT_MONTHS = 6                # the last full months no backfill, ranking or evolver sees
MONTHS = {"1Y": 12, "3Y": 36, "5Y": 60, "10Y": 120, HOLDOUT: HOLDOUT_MONTHS}
GATE = "3Y"                       # 5Y and 10Y run first where this period's result is promising, the rest last
LONG = ("5Y", "10Y")
PROMISING_MIN_R = 0.0             # the 3Y cell's net result must be above this ...
PROMISING_MIN_TRADES = 30         # ... on at least this many trades (a gate for more testing, not a verdict)
NO_ENGINE = "bars cached; waiting for the backtest engine (README Phase 3)"
MIN_TRADES = 100                  # below this nothing is concluded (docs/EVOLUTION.md)
PROOF = "10Y"                     # a version trades live only once this period is done and proven (owner, 2026-10-05)


DEFAULTS = {"workers": 1, "rerun_old_costs": True, "evolver_waits": True}
NO_SOURCE_ERRORS = ("LookupError", "TraderUnreachable", "TraderError", "NoBarSource")   # a batch cell's bar problems


class NoBarSource(RuntimeError):
    pass


_SETTINGS: dict = {}


def settings(root: Path) -> dict:
    """control/bot.yaml `backfill:` (workers, rerun_old_costs, evolver_waits) over the defaults; read again only
    when the file changed (the queue asks for every cell)."""
    p = Path(root) / "control" / "bot.yaml"
    try:
        stamp = p.stat().st_mtime_ns
    except OSError:
        return dict(DEFAULTS)
    hit = _SETTINGS.get(str(p))
    if hit and hit[0] == stamp:
        return hit[1]
    try:
        bot = yaml.safe_load(p.read_text(encoding="utf-8")) or {}
    except (OSError, yaml.YAMLError):
        bot = {}
    out = {**DEFAULTS, **(bot.get("backfill") or {})}
    _SETTINGS[str(p)] = (stamp, out)
    return out




@dataclass(frozen=True)
class Cell:
    family: str
    version: int
    symbol: str
    tf: str
    period: str
    path: str                     # strategy file, relative to the repo

    @property
    def row(self) -> str:
        return f"{self.family}@v{self.version}"

    @property
    def key(self) -> str:
        return f"{self.row}|{self.symbol}|{self.tf}|{self.period}"


class Engine(Protocol):
    """The backtester's interface (I-001, tools audit A-01/A-02/A-03/A-16).

    - `start` gets the bars BEFORE the period for every timeframe the track reads (`warmup`, {tf: [Bar]}),
      so indicators are warm on the first bar of the period;
    - `run_month` gets one month of every timeframe the track reads plus "M1" ({tf: [Bar]}): context
      timeframes (H1, D1 ...) for the strategy, M1 to settle a stop and a target touched inside one bar;
    - it fills a signal at the NEXT bar's open plus the cost model (bid bars: a long pays the ask, a short's
      stop and target trigger on the ask) and measures R from that fill, never from the signal bar's close;
    - `finish` returns {"r", "trades", "pf", "max_dd_r", "sd_r"} (sd_r = the SD of R per trade), so the
      grid can show an interval next to every result.
    A done cell's summary also carries the swing score of its own daily R (`score`, `sd_day`, `score_days`:
    evolver/score.py, T-119), from its trade log and the days with bars (`days`, kept in the result file only).
    The state must be JSON (it is checkpointed after every month)."""
    def start(self, strategy_path: Path, symbol: str, tf: str, start: datetime, end: datetime,
              warmup: dict[str, list]) -> dict: ...
    def run_month(self, state: dict, bars: dict[str, list]) -> dict: ...
    def finish(self, state: dict) -> dict: ...


def load_engine() -> Engine | None:
    try:
        from ..backtest.engine import BackfillEngine        # type: ignore[import-not-found]
    except ImportError:
        return None
    return BackfillEngine()


# ---------------- periods ----------------
def month_start(t: datetime) -> datetime:
    return t.astimezone(UTC).replace(day=1, hour=0, minute=0, second=0, microsecond=0)


def add_months(t: datetime, n: int) -> datetime:
    y, m = divmod(t.month - 1 + n, 12)
    return t.replace(year=t.year + y, month=m + 1)


def holdout_start(now: datetime) -> datetime:
    return add_months(month_start(now), -HOLDOUT_MONTHS)


def period_range(period: str, now: datetime) -> tuple[datetime, datetime]:
    """12, 36, 60 or 120 full months ending where the holdout begins; HO = the holdout itself (the last 6
    full months before the current month)."""
    if period == HOLDOUT:
        return holdout_start(now), month_start(now)
    end = holdout_start(now)
    return add_months(end, -MONTHS[period]), end


def months(start: datetime, end: datetime) -> list[tuple[datetime, datetime]]:
    out, t = [], start
    while t < end:
        n = min(add_months(t, 1), end)
        out.append((t, n))
        t = n
    return out


WARMUP_FACTOR = 10               # EMA/Wilder-type values settle after ~10 x their length (A-05: 1-3% apart before)
MIN_WARMUP_BARS = 50


def warmup_plan(doc: dict, symbol: str, tf: str) -> dict[str, int]:
    """{timeframe: bars needed before the period} for every timeframe the track reads, from its indicators'
    longest look-back x WARMUP_FACTOR and `requirements.history_bars`. Reads the file only (no python: block runs).
    Another symbol's bars have their data key ("XAGUSD:H1", strategy/series.py data_key): `load_plan` reads them."""
    from ..strategy.expr import symbol_refs
    from ..strategy.indicators import WARMUP_BARS, WARMUP_KEYS
    from ..strategy.series import data_key
    from ..strategy.spec import resolve, track_doc
    d = track_doc(doc, symbol, tf)
    params = d.get("params") or {}
    need = {tf: MIN_WARMUP_BARS}
    for spec in (d.get("indicators") or {}).values():
        if not isinstance(spec, dict):
            continue
        tfs = spec.get("tfs") or ([spec["tf"]] if spec.get("tf") else [tf])
        longest = 0
        for k in WARMUP_KEYS:
            try:
                longest = max(longest, int(float(resolve(spec.get(k, 0), params) or 0)))
            except (TypeError, ValueError):
                pass
        bars = WARMUP_FACTOR * longest
        if spec.get("fn") in WARMUP_BARS:                        # levels, structure: their exact need
            try:
                args = {k: resolve(v, params) for k, v in spec.items() if k not in ("fn", "tf", "tfs")}
                bars = max(bars, WARMUP_BARS[spec["fn"]](args))
            except (TypeError, ValueError):
                pass
        sym = spec.get("symbol") if spec.get("symbol") != symbol else None
        for x in tfs:
            k = data_key(sym, str(x))
            need[k] = max(need.get(k, MIN_WARMUP_BARS), bars)
    for sym in sorted(symbol_refs(d) - {symbol}):                  # close@XAGUSD: the track's timeframe
        k = data_key(sym, tf)
        need[k] = max(need.get(k, MIN_WARMUP_BARS), need[tf])
    for x, n in ((d.get("requirements") or {}).get("history_bars") or {}).items():
        need[str(x)] = max(need.get(str(x), 0), int(n))
    return need


def load_plan(cache, symbol: str, keys, start: datetime, end: datetime, until: datetime | None = None) -> dict:
    """{key: rows} for every key of a warm-up plan or a month (the track's timeframes and other symbols' "XAGUSD:H1"):
    each symbol's bars read once for all its timeframes (BarCache.load_rows_multi), else as Bars (`cache.load`)."""
    from ..strategy.series import data_key, split_key
    by: dict[str | None, list[str]] = {}
    for k in keys:
        sym, x = split_key(k)
        by.setdefault(sym, []).append(x)
    out = {}
    multi = getattr(cache, "load_rows_multi", None)
    for sym, tfs in by.items():
        name = sym or symbol
        got = multi(name, tfs, start, end, until=until) if multi else \
            {x: cache.load(name, x, start, end, until=until) for x in tfs}
        out.update({data_key(sym, x): v for x, v in got.items()})
    return out


def other_keys(plan) -> list[str]:
    """The plan's keys of other symbols' bars ("XAGUSD:H1"), none for most strategies."""
    from ..strategy.series import split_key
    return sorted(k for k in plan if split_key(k)[0])


def ensure_others(cache, plan, a: datetime, b: datetime) -> None:
    """Fill the cache's gaps in [a, b) for the other symbols a plan reads. A gap there is never an error: those
    values are unknown where that symbol has no bars (strategy/engine.py), as before its history begins."""
    from ..strategy.series import split_key
    for sym in sorted({split_key(k)[0] for k in other_keys(plan)}):
        try:
            cache.ensure(sym, "M1", a, b)
        except (TraderUnreachable, TraderError, LookupError) as err:
            if isinstance(err, TraderError) and err.status not in (502, 503, 504):
                raise


def warmup_days(plan: dict[str, int]) -> int:
    """Calendar days that hold the plan's bars, with weekends and a margin (5 trading days a week)."""
    from ..broker.base import TF_MINUTES
    from ..strategy.series import split_key
    return max(math.ceil(n * TF_MINUTES[split_key(x)[1]] / 1440 * 7 / 5) + 3 for x, n in plan.items())


def pooled(cells: list[dict]) -> tuple[int, float, float] | None:
    """(trades, mean R per trade, SD) over several cells' {"r", "trades", "sd_r"}; None without sd_r."""
    parts = [(int(s["trades"]), float(s["r"]) / int(s["trades"]), float(s["sd_r"]))
             for s in cells if s.get("trades") and s.get("sd_r") is not None]
    n = sum(k for k, _, _ in parts)
    if n < 2 or len(parts) != len([s for s in cells if s.get("trades")]):
        return None
    mean = sum(k * m for k, m, _ in parts) / n
    ss = sum((k - 1) * sd * sd + k * (m - mean) ** 2 for k, m, sd in parts)
    return n, mean, math.sqrt(ss / (n - 1))


def unique_summaries(cells: dict[str, dict], logs: dict[str, list]) -> dict[str, dict]:
    """The same trade on two timeframes of one symbol (a fixed-time rule on M1 and M5, RULES_LOG 6) counts once.
    `cells` = {key: summary} of the done cells of one version, period and symbol, `logs` = {key: [(open, side, r)]};
    the cells go in key order and a trade seen in an earlier one is taken out of the later one's summary:
    {key: {trades, r, sd_r}} for the cells that lost trades (the others are left out)."""
    seen: set = set()
    out: dict[str, dict] = {}
    for key in sorted(cells):
        s, log = cells[key], logs.get(key)
        if not log or len(log) != int(s.get("trades") or 0) or s.get("sd_r") is None:
            continue                                    # no trade log to compare: counted as it is
        dup = [t for t in log if (t[0], t[1]) in seen]
        seen.update((t[0], t[1]) for t in log)
        if not dup:
            continue
        n, r = int(s["trades"]), float(s["r"])
        ss = (n - 1) * float(s["sd_r"]) ** 2 + r * r / n                # sum of R squared
        n2, r2 = n - len(dup), r - sum(t[2] for t in dup)
        ss2 = ss - sum(t[2] ** 2 for t in dup)
        sd2 = math.sqrt(max(ss2 - r2 * r2 / n2, 0.0) / (n2 - 1)) if n2 > 1 else None
        out[key] = {**s, "trades": n2, "r": r2, "sd_r": sd2}
    return out


def data_warning(m1_bars: dict[str, int], thin: float = 0.5) -> str | None:
    """Months with no M1 bars or under `thin` x the median month: history shorter than the period, or holes.
    A '5Y' result on two years of bars must not read as five years (tools audit A-14)."""
    if not m1_bars:
        return None
    full = sorted(n for n in m1_bars.values() if n)
    if not full:
        return "no M1 bars at all in the period"
    median = full[len(full) // 2]
    empty = [m for m, n in sorted(m1_bars.items()) if not n]
    low = [m for m, n in sorted(m1_bars.items()) if 0 < n < thin * median]
    parts = []
    if empty:
        parts.append(f"{len(empty)} of {len(m1_bars)} months without bars ({empty[0]}" + (f" .. {empty[-1]})" if len(empty) > 1 else ")"))
    if low:
        parts.append(f"{len(low)} thin months ({', '.join(low[:4])}{' ...' if len(low) > 4 else ''})")
    return "; ".join(parts) or None


# ---------------- the grid ----------------
def discover(root: Path) -> list[Cell]:
    """Every cell of the grid, for the active symbols only (control/symbols.yaml)."""
    from ..symbols import active_symbols, is_active
    active = active_symbols(root)
    cells = []
    for p in sorted((root / "strategies").glob("*/v*.tsf.yaml")):
        if p.parent.name.startswith("_"):
            continue
        try:
            doc = yaml.safe_load(p.read_text(encoding="utf-8")) or {}
            meta, market = doc["meta"], doc["market"]
            tfs = market.get("timeframes") or [market["timeframe"]]
        except (KeyError, TypeError, yaml.YAMLError):
            log.warning("backfill: skipping unreadable strategy %s", p)
            continue
        for sym in market.get("symbols", []):
            if not is_active(sym, active):
                continue
            for tf in tfs:
                for period in PERIODS:
                    cells.append(Cell(meta["id"], int(meta["version"]), sym, tf, period, p.relative_to(root).as_posix()))
    return cells


class Backfill:
    def __init__(self, root: Path, data: Path, cache_factory: Callable[[], object] | None, engine: Engine | None = None,
                 results_dir: Path | None = None):
        self.root, self.data = Path(root), Path(data)
        self.cache_factory = cache_factory
        self.engine = engine
        self.dir = self.data / "research" / "backfill"
        self.results_dir = results_dir if results_dir is not None else self.root / "results"
        self.lock = threading.Lock()
        self.batch_cache = None                         # run_batch's bar cache in one process (tests); None = the Lab's
        self.state = self._load()
        self.code = code_commit(self.root)              # a cell that failed twice gets one more try on new code
        self._dl: tuple[float, frozenset] = (-1e18, frozenset())
        self._scores: dict[tuple[str, str], tuple[tuple, float | None]] = {}   # BACKFILL.md's version scores
        self._uniq: dict[tuple, tuple[tuple, dict]] = {}   # (row, period, symbol) -> (file stamps, unique_summaries)
        for e in self.state["cells"].values():          # a batch cut off (a restart, new code): queued again
            if e.pop("batch", None) and e.get("state") == "running":
                e.update(state="empty", period_start=None, period_end=None, checkpoint=0, engine_state=None)

    def may_retry(self, e: dict) -> bool:
        """A failed cell runs again: twice, then once more each time the code changes (a fix may have landed)."""
        return e.get("attempts", 0) < 2 or (e.get("code") or "") != self.code

    # ---------------- state ----------------
    def _load(self) -> dict:
        try:
            return json.loads((self.dir / "state.json").read_text(encoding="utf-8"))
        except (OSError, ValueError):
            return {"cells": {}, "priority": [], "known": []}

    def save(self) -> None:
        with self.lock:
            self.dir.mkdir(parents=True, exist_ok=True)
            tmp = self.dir / "state.tmp"
            tmp.write_text(json.dumps(self.state, default=str), encoding="utf-8")
            os.replace(tmp, self.dir / "state.json")

    def entry(self, cell: Cell) -> dict:
        return self.state["cells"].setdefault(cell.key, {})

    def old_costs(self, e: dict) -> bool:
        """A done cell measured under an older cost model than the engine's (and the rerun is switched on). A
        result without `costs_v` is from cost model 1."""
        now_v = getattr(self.engine, "costs_v", None)
        return (now_v is not None and e.get("state") == "done" and settings(self.root)["rerun_old_costs"]
                and int((e.get("summary") or {}).get("costs_v") or 1) < int(now_v))

    def status(self, cell: Cell, now: datetime) -> str:
        e = self.state["cells"].get(cell.key) or {}
        s = e.get("state", "empty")
        if s == "blocked" and self.engine is not None and e.get("reason") == NO_ENGINE:
            s = "empty"
        if cell.period != HOLDOUT and self.old_costs(e):
            s = "stale"
        if s in ("empty", "stale", "failed") and cell.period in LONG and self.gate(cell) == "held":
            return "held"
        if s in ("empty", "stale", "failed") and cell.symbol in self.downloading():
            return "held"
        return s

    def downloading(self) -> frozenset:
        """The active symbols whose M1 history is still downloading (formations/widen.py), looked up every 5 minutes:
        their cells wait, so a new symbol's backfill starts on its full history, never through the Trader."""
        import time
        t, syms = self._dl
        if time.monotonic() - t > 300:
            from ..formations.widen import downloading
            from ..symbols import active_symbols
            try:                                        # no symbol policy (a test repo): nothing is downloading
                syms = frozenset(downloading(self.root, self.data)) if active_symbols(self.root) else frozenset()
            except OSError:
                syms = frozenset()
            self._dl = (time.monotonic(), syms)
        return syms

    def gate(self, cell: Cell) -> str:
        """A 5Y/10Y cell may run once its track's 3Y cell is done under the current cost model ("held" before):
        "empty" when the 3Y result is promising or the 1Y or 3Y net result is positive (owner, 2026-10-05: a positive
        period is never left untested on the long ones), else "spare": last in the queue, only in the Lab's free time
        (owner, 2026-10-06)."""
        g = self.state["cells"].get(f"{cell.row}|{cell.symbol}|{cell.tf}|{GATE}") or {}
        if g.get("state") != "done" or self.old_costs(g):
            return "held"
        summ = g.get("summary") or {}
        n = int(summ.get("trades") or 0)
        if summ.get("sd_r") is None or not n:          # a cell from before the engine reported its SD: the old rule
            ok = summ.get("r", 0.0) > PROMISING_MIN_R and n >= PROMISING_MIN_TRADES
        else:                                          # the gate screen.backfill (control/evidence.yaml)
            from ..evidence import Sample, gate
            ok = bool(gate("screen.backfill", self.root).test(Sample.summary(n, summ["r"] / n, summ["sd_r"]),
                                                               record=False))
        if not ok:
            ok = any(r > 0 for r in self._net_r(cell, ("1Y", GATE)))
        return "empty" if ok else "spare"

    def spare(self, cell: Cell) -> bool:
        """A 5Y/10Y cell of a track that isn't promising: it runs only when nothing else waits (Task.spare)."""
        return cell.period in LONG and self.gate(cell) == "spare"

    def _net_r(self, cell: Cell, periods: tuple) -> list[float]:
        """Net R of this track's done cells (current cost model) in these periods."""
        out = []
        for per in periods:
            e = self.state["cells"].get(f"{cell.row}|{cell.symbol}|{cell.tf}|{per}") or {}
            if e.get("state") == "done" and not self.old_costs(e) and (e.get("summary") or {}).get("trades"):
                out.append(float(e["summary"].get("r") or 0.0))
        return out

    def note_new_versions(self, cells: list[Cell]) -> None:
        """A new version jumps the queue (every waiting cell of it first), except a free agent's imported draft
        (`lineage.origin: harvester`, T-64): it waits behind the Inventor's and the Executor's work."""
        rows = list(dict.fromkeys(c.row for c in cells))
        paths = {c.row: c.path for c in cells}
        known = self.state.get("known") or []
        if known:
            for r in rows:
                if r not in known and r not in self.state["priority"] and not self._harvested(paths[r]):
                    self.state["priority"].append(r)
        self.state["known"] = rows

    def _harvested(self, path: str) -> bool:
        try:
            doc = yaml.safe_load((self.root / path).read_text(encoding="utf-8")) or {}
        except (OSError, yaml.YAMLError):
            return False
        lin = ((doc.get("meta") or {}).get("lineage") or {}) if isinstance(doc, dict) else {}
        return isinstance(lin, dict) and lin.get("origin") == "harvester"

    def prioritize(self, row: str) -> None:
        pr = [r for r in self.state["priority"] if r != row]
        self.state["priority"] = [row] + pr
        self.save()

    def queue(self, now: datetime, cells: list[Cell] | None = None) -> list[Cell]:
        cells = cells if cells is not None else discover(self.root)
        pr = self.state.get("priority") or []
        keyed = []
        for i, c in enumerate(cells):
            s = self.status(c, now)
            p = PERIODS.index(c.period)
            e = self.state["cells"].get(c.key) or {}
            if s in ("paused", "running"):
                k = (0, 0)
            elif s in ("empty", "stale"):              # a priority row ("Run next", a new version): every waiting
                k = (1, pr.index(c.row) * len(PERIODS) + p) if c.row in pr else (2 + p, 0)   # cell, shortest first
            elif s == "failed" and self.may_retry(e):
                k = (6, 0)
            else:
                continue
            spare = self.spare(c) and c.row not in pr                # "Run next" means now, not in free time
            keyed.append(((spare, *k), i, c))             # spare cells after all the others, in the same order
        return [c for _, _, c in sorted(keyed, key=lambda x: (x[0], x[1]))]

    # ---------------- running one cell ----------------
    def run_cell(self, cell: Cell, stop: threading.Event, progress: Callable[[float], None] | None = None,
                 now: datetime | None = None) -> str:
        now = now or datetime.now(UTC)
        e = self.entry(cell)
        if cell.period != HOLDOUT and self.old_costs(e):
            self._retire(cell, e)
        if (cell.period != HOLDOUT and e.get("period_end") and e.get("state") != "done"
                and datetime.fromisoformat(e["period_end"]) > holdout_start(now)):   # dated before the holdout rule
            e.update(period_start=None, period_end=None, m1_bars={}, days=[], data_warning=None)
        if e.get("period_start") and e.get("period_end"):             # fixed when the cell first started
            start, end = datetime.fromisoformat(e["period_start"]), datetime.fromisoformat(e["period_end"])
        else:
            start, end = period_range(cell.period, now)
            e.update(checkpoint=0, engine_state=None, days=[])
        e.update(state="running", period_start=start.isoformat(), period_end=end.isoformat(),
                 started_at=e.get("started_at") or now.isoformat(timespec="seconds"), error=None)
        self.save()
        chunks = months(start, end)
        try:
            cache = self.cache_factory() if self.cache_factory else None
            if cache is None:
                raise NoBarSource("no bar source: the Lab gets its bars through the Trader (TRADER_URL, TRADER_TOKEN)")
            engine_state = e.get("engine_state")
            plan = warmup_plan(yaml.safe_load((self.root / cell.path).read_text(encoding="utf-8")), cell.symbol, cell.tf)
            tfs = sorted(set(plan) | {"M1"})
            if self.engine is not None and engine_state is None:
                # NOTE Part 2 (backtester): no engine state = the engine ran no month yet (a cell that only cached
                # its bars while `blocked` has its checkpoint at the end): start from the first month
                e["checkpoint"] = 0
                w0 = start - timedelta(days=warmup_days(plan))
                self._ensure(cache, cell, w0, start, e, warmup=True)
                others = other_keys(plan)
                ensure_others(cache, plan, w0, start)
                warm = {x: cache.load(cell.symbol, x, w0, start, until=end)[-n:] for x, n in plan.items() if x not in others}
                warm.update({x: v[-plan[x]:] for x, v in load_plan(cache, cell.symbol, others, w0, start, until=end).items()})
                e["warmup"] = {x: len(v) for x, v in warm.items()}
                engine_state = self.engine.start(self.root / cell.path, cell.symbol, cell.tf, start, end, warm)
            for i in range(e.get("checkpoint", 0), len(chunks)):
                if stop.is_set():
                    e.update(state="paused", engine_state=engine_state)
                    self.save()
                    return "paused"
                m0, m1 = chunks[i]
                self._ensure(cache, cell, m0, min(m1 + timedelta(days=1), end), e)   # a D1 bar opening on the last evening
                got_m1 = cache.load(cell.symbol, "M1", m0, m1)
                e.setdefault("m1_bars", {})[f"{m0:%Y-%m}"] = len(got_m1)
                e["days"] = sorted(set(e.get("days") or []) | bar_days(got_m1))      # the swing score's days (T-119)
                if self.engine is not None:
                    others = other_keys(plan)
                    ensure_others(cache, plan, m0, min(m1 + timedelta(days=1), end))
                    month = {x: cache.load(cell.symbol, x, m0, m1, until=end) for x in tfs if x not in others}
                    month.update(load_plan(cache, cell.symbol, others, m0, m1, until=end))
                    engine_state = self.engine.run_month(engine_state, month)
                e.update(checkpoint=i + 1, engine_state=engine_state)
                self.save()
                if progress:
                    progress((i + 1) / len(chunks))
            e["data_warning"] = data_warning(e.get("m1_bars") or {})
            if self.engine is None:
                e.update(state="blocked", reason=NO_ENGINE, finished_at=datetime.now(UTC).isoformat(timespec="seconds"))
                self.save()
                return "blocked"
            self._finish(cell, e, start, end, {**self.engine.finish(engine_state), "days": e.pop("days", [])})
            return "done"
        except NoBarSource as err:
            e.update(state="empty", reason=str(err))
            self.save()
            return "no-source"
        except (TraderUnreachable, TraderError) as err:            # the Trader is away: not the cell's fault
            if isinstance(err, TraderError) and err.status not in (502, 503, 504):
                e.update(state="failed", error=f"Trader refused: {err}"[:300], attempts=e.get("attempts", 0) + 1, code=self.code)
                self.save()
                return "failed"
            e.update(state="paused", reason=f"bar source unavailable: {err}"[:300])
            self.save()
            return "waiting"
        except Exception as err:                                     # one bad cell must not stop the queue
            log.exception("backfill %s failed", cell.key)
            e.update(state="failed", error=f"{type(err).__name__}: {err}"[:300], attempts=e.get("attempts", 0) + 1, code=self.code)
            self.save()
            return "failed"

    @staticmethod
    def _ensure(cache, cell: Cell, a: datetime, b: datetime, e: dict, warmup: bool = False) -> None:
        """Fill the cache's gaps in [a, b) from the bar source; when the source is away (the Trader offline, the
        broker disconnected or rate limiting: 502-504), go on with the cached bars instead of waiting (owner,
        2026-10-06: backfill periods end before the 6-month holdout, so their history is cached long ago; a gap
        is a warm-up reaching before the broker's history, which no source fills). Only a month of the period
        with no cached bars at all still waits. A month short of bars is flagged by `data_warning` as before."""
        try:
            cache.ensure(cell.symbol, cell.tf, a, b)
        except (TraderUnreachable, TraderError) as err:
            if isinstance(err, TraderError) and err.status not in (502, 503, 504):
                raise
            if not warmup and not cache.load(cell.symbol, "M1", a, b):
                raise
            e["cache_only"] = f"the bar source was away ({str(err)[:80]}): ran on the cached bars"

    def _path(self, cell: Cell) -> Path:
        return self.dir / cell.family / f"v{cell.version}" / f"{cell.symbol}_{cell.tf}_{cell.period}.json"

    def _finish(self, cell: Cell, e: dict, start: datetime, end: datetime, summary: dict, save: bool = True) -> None:
        summary = {**summary, **score_stats(cell_series({"start": start.isoformat(), "end": end.isoformat(), **summary}))}
        out = self._path(cell)
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(json.dumps({"cell": cell.key, "start": start.isoformat(), "end": end.isoformat(),
                                   "data_warning": e.get("data_warning"), **summary},
                                  indent=1), encoding="utf-8")
        # NOTE Part 2 (backtester): the per-trade lists stay in the result file, not in state.json (rewritten every month)
        e.update(state="done", summary={k: v for k, v in summary.items() if not isinstance(v, list)},
                 engine_state=None, checkpoint=0, reason=None, error=None,
                 finished_at=datetime.now(UTC).isoformat(timespec="seconds"))
        if save:
            self.save()

    def _retire(self, cell: Cell, e: dict) -> None:
        """A stale cell runs again: its old result file is kept as <name>.costs_v<N>.json, and the cell starts
        over on fresh dates (the period ends where the holdout begins today)."""
        old_v = int((e.get("summary") or {}).get("costs_v") or 1)
        src = self._path(cell)
        if src.exists():
            os.replace(src, src.with_name(f"{src.stem}.costs_v{old_v}.json"))
        summ = e.get("summary") or {}
        e["previous"] = {"costs_v": old_v, "r": summ.get("r"), "trades": summ.get("trades"), "sd_r": summ.get("sd_r"),
                         "start": e.get("period_start"), "end": e.get("period_end"), "finished_at": e.get("finished_at")}
        e.update(state="empty", period_start=None, period_end=None, checkpoint=0, engine_state=None, m1_bars={},
                 data_warning=None, summary=None, attempts=0)

    def fresh(self, cell: Cell, now: datetime) -> bool:
        """A cell that starts from nothing (empty or stale, no checkpoint): it can run in a batch."""
        e = self.state["cells"].get(cell.key) or {}
        return (cell.period != HOLDOUT and self.status(cell, now) in ("empty", "stale")
                and not e.get("checkpoint") and not e.get("engine_state") and not e.get("no_batch"))

    def begin(self, cell: Cell, now: datetime | None = None, save: bool = True) -> tuple[datetime, datetime]:
        """A cell starts as one task (the research scheduler's, or a CLI batch's): marked running (`batch`, so a
        restart queues it again), its dates fixed. Returns (start, end). A cell that started under the old monthly
        checkpoints runs again whole: its dates are kept when they end before the holdout."""
        now = now or datetime.now(UTC)
        e = self.entry(cell)
        if self.old_costs(e):
            self._retire(cell, e)
        if (e.get("period_start") and e.get("period_end") and e.get("state") != "done"
                and datetime.fromisoformat(e["period_end"]) <= holdout_start(now)):
            start, end = datetime.fromisoformat(e["period_start"]), datetime.fromisoformat(e["period_end"])
        else:
            start, end = period_range(cell.period, now)
        e.update(state="running", period_start=start.isoformat(), period_end=end.isoformat(), checkpoint=0,
                 engine_state=None, started_at=now.isoformat(timespec="seconds"), error=None, batch=True)
        if save:
            self.save()
        return start, end

    def record(self, cell: Cell, start: datetime, end: datetime, got: tuple, alone_next: bool = False,
               save: bool = True) -> str:
        """A cell's task ended: `got` = (kind, result, seconds) from evolver/pool._one. Returns done | failed |
        waiting (its bars aren't cached and the source is away: not the cell's fault, it goes back to the queue)."""
        e = self.entry(cell)
        e.pop("batch", None)
        kind, res, _secs = got
        if kind == "ok":
            res = dict(res)
            e["m1_bars"] = res.pop("m1_bars", {})
            e["data_warning"] = res.pop("data_warning", None)
            for k in ("start", "end"):
                res.pop(k, None)
            self._finish(cell, e, start, end, res, save=save)
            return "done"
        if str(res).startswith(NO_SOURCE_ERRORS):              # bars missing or the Trader away
            e.update(state="empty", period_start=None, period_end=None, reason=str(res)[:300])
            if alone_next:
                e["no_batch"] = True                           # the CLI: next time alone, with run_cell's handling
            out = "waiting"
        else:
            log.warning("backfill %s failed: %s", cell.key, res)
            e.update(state="failed", error=str(res)[:300], attempts=e.get("attempts", 0) + 1, code=self.code)
            out = "failed"
        if save:
            self.save()
        return out

    def reset(self, cell: Cell, keep_dates: bool = False) -> None:
        """A cell's task was stopped: `paused` with its dates when its place was saved (research/planners.py keeps
        the engine state; the cell resumes first, from that month), else back to the queue from the start (a
        worker that died)."""
        e = self.entry(cell)
        e.pop("batch", None)
        if keep_dates:
            e.update(state="paused", checkpoint=0, engine_state=None)
        else:
            e.update(state="empty", period_start=None, period_end=None, checkpoint=0, engine_state=None)
        self.save()

    def run_batch(self, cells: list[Cell], workers: int, now: datetime | None = None) -> dict[str, str]:
        """Run fresh cells side by side in one shell command (evolver/pool.py, the real `backtest.run.backtest` in
        each process): the same numbers as `run_cell`, without its monthly checkpoints. Returns {cell key: done |
        failed | waiting}."""
        from ..evolver import pool
        now = now or datetime.now(UTC)
        jobs, todo = [], []
        for c in cells:
            start, end = self.begin(c, now, save=False)
            jobs.append((str(self.root / c.path), c.symbol, c.tf, start.isoformat(), end.isoformat()))
            todo.append((c, start, end))
        self.save()
        try:
            got = pool.run(jobs, workers, cache=self.batch_cache, root=self.root, data=self.data)
        except Exception as err:                              # a process died (out of memory?): one by one from now on
            log.warning("backfill batch of %d failed (%s): its cells run alone next", len(todo), err)
            for c, _, _ in todo:
                e = self.entry(c)
                e.pop("batch", None)
                e.update(state="empty", period_start=None, period_end=None, no_batch=True,
                         reason=f"batch failed: {type(err).__name__}"[:300])
            self.save()
            return {c.key: "waiting" for c, *_ in todo}
        out = {c.key: self.record(c, start, end, g, alone_next=True, save=False) for (c, start, end), g in zip(todo, got)}
        self.save()
        return out

    def rerun_left(self, now: datetime | None = None, periods: tuple = ("1Y", GATE)) -> int:
        """1Y/3Y cells still measured under an older cost model (the evolver waits for them: `evolver_waits`)."""
        now = now or datetime.now(UTC)
        left = 0
        for c in discover(self.root):
            if c.period not in periods:
                continue
            e = self.state["cells"].get(c.key) or {}
            s = self.status(c, now)
            redoing = e.get("previous") and s != "done" and not (s == "failed" and not self.may_retry(e))
            left += bool(self.old_costs(e) or redoing)
        return left

    # ---------------- the holdout (the sealed envelope) ----------------
    def holdout_cells(self, row: str) -> list[Cell]:
        """One HO cell per track (symbol x timeframe) of the version `row` (family@vN)."""
        seen, out = set(), []
        for c in discover(self.root):
            if c.row == row and (c.symbol, c.tf) not in seen:
                seen.add((c.symbol, c.tf))
                out.append(Cell(c.family, c.version, c.symbol, c.tf, HOLDOUT, c.path))
        return out

    def open_holdout(self, row: str, stop: threading.Event | None = None, now: datetime | None = None) -> dict:
        """The final check of a version: run its HO cells and return their results. Every opening is recorded
        (state["holdout"][row]["opened"]); the results stay in data/ and never reach results/ or BACKFILL.md."""
        now = now or datetime.now(UTC)
        cells = self.holdout_cells(row)
        if not cells:
            raise ValueError(f"no strategy version {row!r} with active symbols")
        rec = self.state.setdefault("holdout", {}).setdefault(row, {"opened": []})
        earlier = list(rec["opened"])
        rec["opened"].append(now.isoformat(timespec="seconds"))
        self.save()
        stop = stop or threading.Event()
        out = {}
        for c in cells:
            state = self.run_cell(c, stop, now=now)
            e = self.state["cells"].get(c.key) or {}
            out[c.key] = {"state": state, "start": e.get("period_start"), "end": e.get("period_end"),
                          "summary": e.get("summary"), "data_warning": e.get("data_warning")}
        return {"row": row, "opened_before": earlier, "cells": out}

    def _unique(self, cs: list[tuple[Cell, dict]]) -> dict[str, dict]:
        """`unique_summaries` for the done cells of one version and period, read from the result files; each symbol's
        group is worked out again only when one of its files changed."""
        by_sym: dict[str, list[tuple[Cell, dict]]] = {}
        for c, summ in cs:
            by_sym.setdefault(c.symbol, []).append((c, summ))
        out: dict[str, dict] = {}
        for sym, grp in by_sym.items():
            if len(grp) < 2:
                continue                                 # one timeframe: nothing to repeat
            k = (grp[0][0].row, grp[0][0].period, sym)
            try:
                stamp = tuple(self._path(c).stat().st_mtime_ns for c, _ in grp)
            except OSError:
                continue
            hit = self._uniq.get(k)
            if not hit or hit[0] != stamp:
                logs = {}
                for c, _ in grp:
                    try:
                        d = json.loads(self._path(c).read_text(encoding="utf-8"))
                    except (OSError, ValueError):
                        continue
                    f = d.get("trade_fields") or ["open", "exit", "side", "r"]
                    if all(x in f for x in ("open", "side", "r")):
                        io, isd, ir = f.index("open"), f.index("side"), f.index("r")
                        logs[c.key] = [(t[io], t[isd], float(t[ir])) for t in d.get("trade_log") or []]
                hit = self._uniq[k] = (stamp, unique_summaries({c.key: summ for c, summ in grp}, logs))
            out.update(hit[1])
        return out

    # ---------------- views ----------------
    def grid(self, now: datetime | None = None) -> dict:
        now = now or datetime.now(UTC)
        cells = discover(self.root)
        rows: dict[str, dict] = {}
        totals: dict[str, int] = {}
        for c in cells:
            s = self.status(c, now)
            totals[s] = totals.get(s, 0) + 1
            r = rows.setdefault(c.row, {"row": c.row, "family": c.family, "version": c.version,
                                        "periods": {p: {"cells": 0, "states": {}, "r": 0.0, "trades": 0, "warnings": [],
                                                        "summaries": []} for p in PERIODS}})
            p = r["periods"][c.period]
            p["cells"] += 1
            p["states"][s] = p["states"].get(s, 0) + 1
            e = self.state["cells"].get(c.key) or {}
            if e.get("data_warning"):
                p["warnings"].append((c.key, e["data_warning"]))
            summ = (e.get("summary") or {}) if s == "done" else {}     # an old cost model's numbers never mix in
            if summ:
                p["summaries"].append((c, summ))
        for r in rows.values():
            for p in r["periods"].values():
                uniq = self._unique(p["summaries"])               # the same trade on two timeframes counts once
                p["summaries"] = [uniq.get(c.key, summ) for c, summ in p["summaries"]]
                p["r"] = sum(x.get("r", 0.0) for x in p["summaries"])
                p["trades"] = sum(x.get("trades", 0) for x in p["summaries"])
                st = p["states"]
                p["state"] = next((x for x in ("running", "paused", "failed", "stale", "empty", "blocked", "held")
                                   if st.get(x)), "done")
                p["done"] = st.get("done", 0)
                pool = pooled(p.pop("summaries"))
                from ..analyzer.stats import Z   # here, not at the top: the Trader imports warmup_plan, and
                #                                  the analyzer package needs sqlalchemy, which its image hasn't got
                p["mean_r"], p["ci_r"] = (pool[1], Z * pool[2] / math.sqrt(pool[0])) if pool else (None, None)
        q = self.queue(now, cells)
        return {"periods": list(PERIODS), "rows": list(rows.values()), "totals": totals, "cells": len(cells),
                "engine": self.engine is not None,
                "next": [c.key for c in q[:5]],
                # the panel's "next" chip: a priority row only while it still has cells waiting
                "priority": [r for r in self.state.get("priority", []) if r in {c.row for c in q}]}

    def cost_change(self, now: datetime | None = None) -> dict:
        """The old cost model's results next to the current ones (T-41, T-43): per version and period, the pooled
        R and trades of the cells measured under an older cost model (`previous` of a rerun cell, or the summary
        of an old-cost cell not run again) and of the same cells done again now; and the 5Y/10Y tracks the new
        3Y result gated differently. Empty when no cell was measured under an older cost model."""
        now = now or datetime.now(UTC)
        rows: dict[str, dict] = {}
        tracks: dict[str, dict] = {}
        for c in discover(self.root):
            e = self.state["cells"].get(c.key) or {}
            summ = e.get("summary") or {}
            old = e.get("previous") or (summ if self.old_costs(e) else None)
            st = self.status(c, now)
            if old and old.get("trades") is not None:
                p = rows.setdefault(c.row, {}).setdefault(c.period, {"cells": 0, "redone": 0, "old_r": 0.0, "old_n": 0,
                                                                     "new_r": 0.0, "new_n": 0, "costs_v": set()})
                p["cells"] += 1
                p["old_r"] += float(old.get("r") or 0)
                p["old_n"] += int(old.get("trades") or 0)
                p["costs_v"].add(int(old.get("costs_v") or 1))
                if st == "done":
                    p["redone"] += 1
                    p["new_r"] += float(summ.get("r") or 0)
                    p["new_n"] += int(summ.get("trades") or 0)
            if c.period in LONG:
                g = self.state["cells"].get(f"{c.row}|{c.symbol}|{c.tf}|{GATE}") or {}
                if not g.get("previous"):
                    continue                              # the track had no old-cost 3Y result: nothing re-gated
                t = tracks.setdefault(f"{c.row}|{c.symbol}|{c.tf}", {"old_ran": False, "now_ran": False,
                                                                     "gate": self.gate(c), "g_old": g["previous"],
                                                                     "g_new": g.get("summary") if g.get("state") == "done" else None})
                t["old_ran"] |= bool(old)
                t["now_ran"] |= st == "done"
        regated = {"spare": [], "promising": [], "held": []}
        for k, t in sorted(tracks.items()):
            if t["gate"] == "held":
                regated["held"].append((k, t))
            elif t["old_ran"] and t["gate"] == "spare":
                regated["spare"].append((k, t))
            elif not t["old_ran"] and t["gate"] == "empty":
                regated["promising"].append((k, t))
        return {"rows": rows, "regated": regated} if rows else {}

    def _cost_csv(self, ch: dict) -> None:
        """results/data/costs_change.csv: the same before / after numbers per version and period, for the Executor
        and a cloud session (T-75); removed once no cell is left from an older cost model."""
        import csv
        path = self.results_dir / "data" / "costs_change.csv"
        if not ch:
            path.unlink(missing_ok=True)
            return
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("w", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            w.writerow(["strategy", "period", "old_costs_v", "old_trades", "old_mean_r", "new_costs_v", "new_trades",
                        "new_mean_r", "redone", "cells"])
            cur = getattr(self.engine, "costs_v", "")
            for row, per in sorted(ch["rows"].items()):
                for p in PERIODS:
                    x = per.get(p)
                    if x:
                        w.writerow([row, p, ",".join(str(v) for v in sorted(x["costs_v"])), x["old_n"],
                                    round(x["old_r"] / x["old_n"], 4) if x["old_n"] else "", cur, x["new_n"],
                                    round(x["new_r"] / x["new_n"], 4) if x["new_n"] else "", x["redone"], x["cells"]])

    def _cost_lines(self, now: datetime | None) -> list[str]:
        ch = self.cost_change(now)
        self._cost_csv(ch)
        if not ch:
            return []
        cur = getattr(self.engine, "costs_v", "?")

        def mean(r, n):
            return f"{r / n:+.3f}R/tr n={n}" if n else "n=0"

        out = ["", f"## Costs: the old cost model next to v{cur}",
               f"Per period: the cells measured under an older cost model (`costs_v` in brackets): their pooled mean R per "
               f"trade and trades then, and the same cells under costs v{cur} (`k/m` = redone of them; 5Y/10Y cells the "
               "new 3Y result finds not promising run again last, in the Lab's free time).", "",
               "| strategy | " + " | ".join(PERIODS) + " |", "|---|" + "---|" * len(PERIODS)]
        for row, per in sorted(ch["rows"].items()):
            cols = []
            for p in PERIODS:
                x = per.get(p)
                if not x:
                    cols.append("")
                    continue
                vs = ",".join(f"v{v}" for v in sorted(x["costs_v"]))
                cols.append(f"{vs} {mean(x['old_r'], x['old_n'])} → {mean(x['new_r'], x['new_n'])} "
                            f"{x['redone']}/{x['cells']}")
            out.append(f"| {row} | " + " | ".join(cols) + " |")

        def track(k, t):
            g_new = t["g_new"] or {}
            return (f"- {k}: 3Y {mean(float(t['g_old'].get('r') or 0), int(t['g_old'].get('trades') or 0))} → "
                    f"{mean(float(g_new.get('r') or 0), int(g_new.get('trades') or 0)) if g_new else 'not redone'}")
        rg = ch["regated"]
        out += ["", f"5Y/10Y re-gated on the new 3Y result: {len(rg['spare'])} newly last in the queue (they ran under "
                f"the old costs), {len(rg['promising'])} newly promising (they never ran), {len(rg['held'])} still held"]
        for name, title in (("spare", "Newly last in the queue"), ("promising", "Newly promising")):
            if rg[name]:
                out += [f"{title}:", *(track(k, t) for k, t in rg[name])]
        return out

    def version_scores(self, now: datetime | None = None) -> dict[tuple[str, str], float | None]:
        """{(row, period): the version's swing score} over all its tracks' daily R summed day by day (evolver/score.py,
        T-120: the rule the climb and the switch judge by), for each period whose cells are all done; None when a cell
        has no trade log. Read from the result files, each period worked out again only when one of its files changed."""
        now = now or datetime.now(UTC)
        groups: dict[tuple[str, str], list[Path] | None] = {}
        for c in discover(self.root):
            k = (c.row, c.period)
            if self.status(c, now) != "done":
                groups[k] = None
            elif k not in groups or groups[k] is not None:
                groups.setdefault(k, []).append(self._path(c))
        out = {}
        for k, paths in groups.items():
            if not paths:
                continue
            try:
                stamp = tuple(p.stat().st_mtime_ns for p in paths)
            except OSError:
                continue
            hit = self._scores.get(k)
            if not hit or hit[0] != stamp:
                series = []
                for p in paths:
                    try:
                        series.append(cell_series(json.loads(p.read_text(encoding="utf-8"))))
                    except (OSError, ValueError):
                        series.append(None)
                sc = None if any(s is None for s in series) else score_stats(combine(series)).get("score")
                hit = self._scores[k] = (stamp, sc)
            out[k] = hit[1]
        return out

    def write_summary(self, now: datetime | None = None) -> Path:
        """results/BACKFILL.md: one line per strategy version, compact for the BRIEF and the AI."""
        g = self.grid(now)
        t = g["totals"]
        scores = self.version_scores(now)
        lines = [f"# BACKFILL  {(now or datetime.now(UTC)):%Y-%m-%d %H:%M} UTC",
                 f"cells {g['cells']}: " + ", ".join(f"{k} {v}" for k, v in sorted(t.items())),
                 "engine: " + ("ready" if g["engine"] else "not built yet (README Phase 3) - bars are cached meanwhile"),
                 f"read: `n<{MIN_TRADES}` = too few trades to conclude anything; (mean R/trade ±90% interval): an edge "
                 "shows only when the interval stays above 0; ! = data warning (below); "
                 "5Y/10Y run first where 3Y is promising or 1Y or 3Y is positive, the other tracks last in the Lab's free "
                 "time (held = waiting for 3Y, or for its symbol's history to finish downloading); "
                 f"stale = done under an older cost model, running again under costs v{getattr(self.engine, 'costs_v', '?')}; "
                 "score = the version's swing score, its total R ÷ (sd of its daily R × √days) over all its tracks: the "
                 "climb and the switch compare versions by it (CLAUDE.md task F, docs/EVOLUTION.md §4.2)",
                 "", "| strategy | " + " | ".join(PERIODS) + " |", "|---|" + "---|" * len(PERIODS)]
        warnings = []
        for r in g["rows"]:
            cols = []
            for p in PERIODS:
                x = r["periods"][p]
                if x["done"] and x["done"] == x["cells"]:
                    ci = f" ({x['mean_r']:+.2f}R/tr ±{x['ci_r']:.2f})" if x["mean_r"] is not None else ""
                    sc = scores.get((r["row"], p))
                    cols.append(f"{x['r']:+.1f}R {x['trades']}tr{ci}" + ("" if sc is None else f" score {sc:+.2f}")
                                + (f" n<{MIN_TRADES}" if x["trades"] < MIN_TRADES else ""))
                else:
                    cols.append(f"{x['done']}/{x['cells']} {x['state']}")
                if x["warnings"]:
                    cols[-1] += " !"
                    warnings += [f"- {k}: {w}" for k, w in x["warnings"]]
            lines.append(f"| {r['row']} | " + " | ".join(cols) + " |")
        lines += self._cost_lines(now)
        if warnings:
            lines += ["", "Data warnings (months without bars or thin ones):", *warnings]
        path = self.results_dir / "BACKFILL.md"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("\n".join(lines) + "\n", encoding="utf-8")
        return path


# ---------------- live proof ----------------
def is_proven(period: dict | None) -> bool:
    """A grid period (Backfill.grid) proves a version: every cell done under the current costs, at least
    MIN_TRADES trades, and the pooled 90% interval of R per trade wholly above 0."""
    p = period or {}
    return (p.get("state") == "done" and (p.get("trades") or 0) >= MIN_TRADES and p.get("mean_r") is not None
            and p["mean_r"] - (p.get("ci_r") or 0.0) > 0)


def proven_versions(root: Path, data: Path) -> set[str]:
    """{"family@vN"} whose full PROOF backtest proves them: the only versions the Lab sends to the Trader (with
    their family enabled in control/portfolio.yaml). Everything else runs only in backtests."""
    grid = Backfill(root, data, None, load_engine()).grid()
    return {r["row"] for r in grid["rows"] if is_proven(r["periods"].get(PROOF))}
