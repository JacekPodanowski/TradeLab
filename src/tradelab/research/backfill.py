"""Backfill: backtest every strategy version on the past month, year and 5 years, one cell at a time.

A cell = strategy version x symbol x timeframe x period (1M, 1Y, 5Y). Its state is one of
empty, running, paused, done, failed, blocked.

The periods are steps, not a rolling window: 1M first (fast), then 1Y, then 5Y. A cell's dates are fixed
when it first starts, and a done cell stays done: five years of history is enough to judge a strategy.

Queue order (one cell at a time, in the research worker):
  0. paused/running cells (resume from their checkpoint)
  1. empty 1M cells of prioritised versions (a new version, or "Run next")
  2. all other empty 1M cells, then 3. empty 1Y, then 4. empty 5Y
  5. failed cells, retried once (after that they wait for you)

A cell checkpoints after each month of data, so a pause (research OFF) never loses more than a month.
The backtest engine is README Phase 3 and not built yet: until it exists, a cell still downloads and
caches its bars, then waits as `blocked`. Nothing is faked.
"""
from __future__ import annotations

import json
import logging
import os
import threading
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Callable, Protocol

import yaml

from ..sync.client import TraderError, TraderUnreachable

log = logging.getLogger("tradelab.backfill")
UTC = timezone.utc
PERIODS = ("1M", "1Y", "5Y")
NO_ENGINE = "bars cached; waiting for the backtest engine (README Phase 3)"


class NoBarSource(RuntimeError):
    pass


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
    def start(self, strategy_path: Path, symbol: str, tf: str, start: datetime, end: datetime) -> dict: ...
    def run_month(self, state: dict, bars: list) -> dict: ...
    def finish(self, state: dict) -> dict: ...          # {"r": float, "trades": int, "pf": float, "max_dd_r": float}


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


def period_range(period: str, now: datetime) -> tuple[datetime, datetime]:
    """The last full month, 12 months or 60 months, ending at the start of the current month."""
    end = month_start(now)
    return add_months(end, -{"1M": 1, "1Y": 12, "5Y": 60}[period]), end


def months(start: datetime, end: datetime) -> list[tuple[datetime, datetime]]:
    out, t = [], start
    while t < end:
        n = min(add_months(t, 1), end)
        out.append((t, n))
        t = n
    return out


# ---------------- the grid ----------------
def discover(root: Path) -> list[Cell]:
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
        self.state = self._load()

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

    def status(self, cell: Cell, now: datetime) -> str:
        e = self.state["cells"].get(cell.key) or {}
        s = e.get("state", "empty")
        if s == "blocked" and self.engine is not None and e.get("reason") == NO_ENGINE:
            return "empty"
        return s

    def note_new_versions(self, cells: list[Cell]) -> None:
        rows = list(dict.fromkeys(c.row for c in cells))
        known = self.state.get("known") or []
        if known:
            for r in rows:
                if r not in known and r not in self.state["priority"]:
                    self.state["priority"].append(r)
        self.state["known"] = rows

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
            elif s == "empty":
                k = (1, pr.index(c.row)) if p == 0 and c.row in pr else (2 + p, 0)
            elif s == "failed" and e.get("attempts", 0) < 2:
                k = (5, 0)
            else:
                continue
            keyed.append((k, i, c))
        return [c for _, _, c in sorted(keyed, key=lambda x: (x[0], x[1]))]

    # ---------------- running one cell ----------------
    def run_cell(self, cell: Cell, stop: threading.Event, progress: Callable[[float], None] | None = None,
                 now: datetime | None = None) -> str:
        now = now or datetime.now(UTC)
        e = self.entry(cell)
        if e.get("period_start") and e.get("period_end"):             # fixed when the cell first started
            start, end = datetime.fromisoformat(e["period_start"]), datetime.fromisoformat(e["period_end"])
        else:
            start, end = period_range(cell.period, now)
            e.update(checkpoint=0, engine_state=None)
        e.update(state="running", period_start=start.isoformat(), period_end=end.isoformat(),
                 started_at=e.get("started_at") or now.isoformat(timespec="seconds"), error=None)
        self.save()
        chunks = months(start, end)
        try:
            cache = self.cache_factory() if self.cache_factory else None
            if cache is None:
                raise NoBarSource("no bar source: set TRADER_URL (bars through the Trader) or LAB_BARS_SOURCE=broker")
            engine_state = e.get("engine_state")
            if self.engine is not None and engine_state is None:
                engine_state = self.engine.start(self.root / cell.path, cell.symbol, cell.tf, start, end)
            for i in range(e.get("checkpoint", 0), len(chunks)):
                if stop.is_set():
                    e.update(state="paused", engine_state=engine_state)
                    self.save()
                    return "paused"
                m0, m1 = chunks[i]
                cache.ensure(cell.symbol, cell.tf, m0, m1)
                if self.engine is not None:
                    engine_state = self.engine.run_month(engine_state, cache.load(cell.symbol, cell.tf, m0, m1))
                e.update(checkpoint=i + 1, engine_state=engine_state)
                self.save()
                if progress:
                    progress((i + 1) / len(chunks))
            if self.engine is None:
                e.update(state="blocked", reason=NO_ENGINE, finished_at=datetime.now(UTC).isoformat(timespec="seconds"))
                self.save()
                return "blocked"
            summary = self.engine.finish(engine_state)
            out = self.dir / cell.family / f"v{cell.version}" / f"{cell.symbol}_{cell.tf}_{cell.period}.json"
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(json.dumps({"cell": cell.key, "start": start.isoformat(), "end": end.isoformat(), **summary},
                                      indent=1), encoding="utf-8")
            e.update(state="done", summary=summary, engine_state=None, checkpoint=0, reason=None,
                     finished_at=datetime.now(UTC).isoformat(timespec="seconds"))
            self.save()
            return "done"
        except NoBarSource as err:
            e.update(state="empty", reason=str(err))
            self.save()
            return "no-source"
        except (TraderUnreachable, TraderError) as err:            # the Trader is away: not the cell's fault
            if isinstance(err, TraderError) and err.status not in (502, 503, 504):
                e.update(state="failed", error=f"Trader refused: {err}"[:300], attempts=e.get("attempts", 0) + 1)
                self.save()
                return "failed"
            e.update(state="paused", reason=f"bar source unavailable: {err}"[:300])
            self.save()
            return "waiting"
        except Exception as err:                                     # one bad cell must not stop the queue
            log.exception("backfill %s failed", cell.key)
            e.update(state="failed", error=f"{type(err).__name__}: {err}"[:300], attempts=e.get("attempts", 0) + 1)
            self.save()
            return "failed"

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
                                        "periods": {p: {"cells": 0, "states": {}, "r": 0.0, "trades": 0} for p in PERIODS}})
            p = r["periods"][c.period]
            p["cells"] += 1
            p["states"][s] = p["states"].get(s, 0) + 1
            summ = (self.state["cells"].get(c.key) or {}).get("summary") or {}
            p["r"] += summ.get("r", 0.0)
            p["trades"] += summ.get("trades", 0)
        for r in rows.values():
            for p in r["periods"].values():
                st = p["states"]
                p["state"] = next((x for x in ("running", "paused", "failed", "empty", "blocked") if st.get(x)), "done")
                p["done"] = st.get("done", 0)
        q = self.queue(now, cells)
        return {"rows": list(rows.values()), "totals": totals, "cells": len(cells), "engine": self.engine is not None,
                "next": [c.key for c in q[:5]], "priority": self.state.get("priority", [])}

    def write_summary(self, now: datetime | None = None) -> Path:
        """results/BACKFILL.md: one line per strategy version, compact for the BRIEF and the AI."""
        g = self.grid(now)
        t = g["totals"]
        lines = [f"# BACKFILL  {(now or datetime.now(UTC)):%Y-%m-%d %H:%M} UTC",
                 f"cells {g['cells']}: " + ", ".join(f"{k} {v}" for k, v in sorted(t.items())),
                 "engine: " + ("ready" if g["engine"] else "not built yet (README Phase 3) - bars are cached meanwhile"),
                 "", "| strategy | 1M | 1Y | 5Y |", "|---|---|---|---|"]
        for r in g["rows"]:
            cols = []
            for p in PERIODS:
                x = r["periods"][p]
                if x["done"] == x["cells"]:
                    cols.append(f"{x['r']:+.1f}R {x['trades']}tr")
                else:
                    cols.append(f"{x['done']}/{x['cells']} {x['state']}")
            lines.append(f"| {r['row']} | " + " | ".join(cols) + " |")
        path = self.results_dir / "BACKFILL.md"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("\n".join(lines) + "\n", encoding="utf-8")
        return path
