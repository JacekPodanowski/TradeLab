"""The evolver's machinery (docs/EVOLUTION.md §4): the library and the portfolio, the limits, the units of backtest
work and their results, shared by the climb (climb.py, T-69: evolve a strategy step by step from its best version)
and the holdout exam (evidence/exam.py: `window`, `tracks`).

A search (a chain, in the climb) lives in data/evolver/state.json `search`: its variants (each a list of changes
from its base version), the backtest units of its current stage (`todo`: [variant, symbol, timeframe, period]) and
their results (data/evolver/runs/, by the variant's document, track, dates and cost model, so a restarted search
never runs a backtest twice). The base version's trades come from its backfill cell when that cell's continuous run
splits exactly like a separate run (`segment`). A search with `noise` (a null chain of the climb's noise test, T-82)
runs every backtest on that shuffled price path: its results are keyed by the path too and never come from a cell.
A variant with `features` (the climb's features run, T-144) is the current best recording every invented-filter
feature at each signal (evolver/features.py `with_context`, the backtest's `context=True`): its kept run carries each
trade's values and side (`context`, in the order of `trades`).

Two ways to run it: in the Lab, the research scheduler's evolver lane (research/planners.py) hands each backtest
unit of the current stage to a core as its own task (`units`, then `unit_done` with its result) and takes the
decisions between stages itself (`decide`: the lifecycle, a new chain, the next stage once every unit is in). In a
shell, `step` runs one batch of units (`parallel.workers` side by side, pool.py), then returns.

T-69 (2026-10-09) replaced the old search here (findings against the parent with LORD++, walk-forward folds, CPCV,
the per-symbol specialize step), which kept nothing in its passes (results/EVOLVER.md).
"""
from __future__ import annotations

import json
import logging
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path

import yaml

from ..backtest.engine import COSTS_V
from ..research.backfill import HOLDOUT_MONTHS, PERIODS, add_months, month_start
from ..strategy.spec import SpecError, load, tracks
from ..symbols import active_symbols, is_active
from ..evidence import Ledger, gate
from . import pool
from . import portfolio as pf
from . import variants as V
from ..strategy import params as P
from .store import Store

log = logging.getLogger("tradelab.evolver")
UTC = timezone.utc
KEPT = ("exit", "r", "open", "exit_reason", "mfe_r", "mae_r", "post_r")   # a kept run's trade row (data/evolver/runs/)


def _yaml(p: Path) -> dict:
    try:
        return yaml.safe_load(p.read_text(encoding="utf-8")) or {}
    except (OSError, yaml.YAMLError):
        return {}


def _r(x, d: int = 2) -> str:
    return "-" if x is None else f"{x:+.{d}f}"


def trading_days(a: datetime, b: datetime) -> int:
    """Weekdays after `a` up to and including `b`."""
    n, t = 0, a.date()
    while t < b.date():
        t += timedelta(days=1)
        n += t.weekday() < 5
    return n


class Evolver:
    def __init__(self, root: Path, data: Path, now: datetime | None = None, backtest_fn=None, cache=None):
        self.root, self.data = Path(root), Path(data)
        self.now = (now or datetime.now(UTC)).astimezone(UTC)
        self.store = Store(self.data)
        self.cfg = _yaml(self.root / "control" / "evolution.yaml")
        self.limits = self.cfg.get("limits") or {}
        self.val = self.cfg.get("validation") or {}
        self._backtest = backtest_fn
        self.cache = cache
        self.ledger = Ledger(self.data)
        V.set_tune_defaults(P.load_defaults(self.root))   # TSF 1.2: the default stop and target ranges (T-66)

    def g(self, name: str):
        """A gate of control/evidence.yaml (docs/EVIDENCE.md), recording to this data's ledger."""
        return gate(name, self.root, self.data)

    # ---------------- the library and the portfolio ----------------
    def portfolio(self) -> dict:
        return _yaml(self.root / "control" / "portfolio.yaml").get("families") or {}

    def versions(self, family: str) -> dict[int, Path]:
        out = {}
        for p in (self.root / "strategies" / family).glob("v*.tsf.yaml"):
            try:
                out[int(p.name.split(".")[0][1:])] = p
            except ValueError:
                continue
        return dict(sorted(out.items()))

    @staticmethod
    def active(entry: dict, versions) -> list[int]:
        prune = {str(x) for x in entry.get("prune") or []}
        return [v for v in versions if f"v{v}" not in prune] if entry.get("enabled", True) is not False else []

    @staticmethod
    def champion(entry: dict, active: list[int]) -> int | None:
        """The pinned active version, else `champion:`, else the oldest active one (analyzer.metrics agrees)."""
        if not active:
            return None
        pins = [v for v in active if pf.pinned(entry, v)]
        if pins:
            return pins[0]
        c = str(entry.get("champion") or "")
        return int(c[1:]) if c[1:].isdigit() and int(c[1:]) in active else active[0]

    def window(self) -> dict:
        """The last `validation.history_months` before the holdout (never the 6 sealed months): the holdout exam's
        window (evidence/exam.py)."""
        end = add_months(month_start(self.now), -max(int(self.val.get("holdout_months") or 0), HOLDOUT_MONTHS))
        start = add_months(end, -int(self.val.get("history_months") or 12))
        return {"start": start.isoformat(), "end": end.isoformat()}

    def cell_period(self) -> str | None:
        """The backfill period that covers exactly this window (36 months = 3Y), or None."""
        months = int(self.val.get("history_months") or 12)
        p = f"{months // 12}Y"
        return p if months % 12 == 0 and p in PERIODS else None

    def tracks(self, doc: dict) -> list[list[str]]:
        act = active_symbols(self.root)
        return [[s, tf] for s, tf in tracks(doc) if is_active(s, act)]

    def adjusted_of(self, fam: str) -> dict[str, list[str]]:
        """The adjusted families based on `fam`: {family: its symbols} (the lifecycle's handover)."""
        out = {}
        for d in (self.root / "strategies").iterdir() if (self.root / "strategies").is_dir() else []:
            for p in sorted(d.glob("v*.tsf.yaml"))[:1]:
                sc = (_yaml(p).get("meta") or {}).get("scope") or {}
                if sc.get("type") == "adjusted" and str(sc.get("base") or "").split("@")[0] == fam:
                    out[d.name] = list((sc.get("adjusted_for") or {}).get("symbols") or [])
        return out

    # ---------------- limits ----------------
    def news(self) -> list[dict]:
        return [e for e in self.store.events() if e.get("event") == "NEW"]

    def limit(self, family: str, entry: dict, versions) -> tuple[str, str] | None:
        """(kind, reason) when a family can't get a new variant now: cap = NEEDS_REVIEW, else a wait."""
        cap = int(self.limits.get("max_variants_per_family") or 10)
        used = [v for v in versions if f"v{v}" not in pf.archived(entry)]
        if len(used) >= cap:
            return "cap", f"{len(used)}/{cap} versions: prune before the evolver can add one"
        act = self.active(entry, versions)
        most = int(self.limits.get("max_active_per_family") or 3)
        if len(act) >= most:
            return "wait", f"{len(act)}/{most} versions active"
        mine = [e for e in self.news() if e["family"] == family]
        cool = int(self.limits.get("cooldown_trading_days") or 0)
        if mine and trading_days(datetime.fromisoformat(mine[-1]["at"]), self.now) < cool:
            return "wait", f"cooldown: last new version {mine[-1]['at'][:10]} (< {cool} trading days)"
        today = [e for e in self.news() if e["at"][:10] == f"{self.now:%Y-%m-%d}"]
        per_day = int(self.limits.get("max_new_per_day") or 3)
        if len(today) >= per_day:
            return "wait", f"{len(today)}/{per_day} new versions today"
        return None

    # ---------------- the step ----------------
    def step(self, stop=None) -> str | None:
        if self.cfg.get("enabled") is False or (stop is not None and stop.is_set()):
            return None
        if not self.store.lock():
            return None                                     # another process is stepping (the worker, a manual pass)
        try:
            st = self.store.state()
            from .lifecycle import lifecycle
            msg = lifecycle(self, st)
            if not msg:
                msg = self.start(st) if not st.get("search") else (self.gone(st) or self.advance(st))
            self.store.save(st)
            return msg
        finally:
            self.store.unlock()

    def start(self, st: dict) -> str | None:
        """A new search, or None (climb.py)."""
        return None

    def valid(self, s: dict) -> bool:
        """A search measured under the current rules: never mix cost models (a new one starts it again)."""
        return s.get("costs_v") == COSTS_V

    def gone(self, st: dict) -> str | None:
        """The search's parent file is gone (the Lab archived the family while it climbed): the search, and a noise
        path parked on it, end here, so planning never fails on the missing file (2026-10-13: 16 failed plans an hour)."""
        s = st.get("search") or {}
        if not s.get("path") or (self.root / s["path"]).is_file():
            return None
        parked = st.pop("parked", None)
        if parked:
            for k in set((s.get("results") or {}).values()):
                self.store.drop_run(k)
            st["search"] = s = parked
        return Evolver._done(self, st, s["family"], s["key"], "gone", f"{s['path']} is gone (archived or removed)")

    def _done(self, st: dict, fam: str, key: str, outcome: str, why: str, refuse: bool = False, **kw) -> str:
        s = st.get("search") or {}
        mine = s.get("family") == fam and s.get("key") == key
        dur = round(time.time() - s["t0"], 1) if mine and s.get("t0") else 0.0
        st.setdefault("done", {})[fam] = {"key": key, "at": self.now.isoformat(timespec="seconds"), "outcome": outcome,
                                          "why": why, "search": s.get("id"), "duration_s": dur,
                                          "backtest_s": round(s.get("cpu_s", 0.0), 1), "backtests": s.get("units", 0),
                                          "from_cells": s.get("reused", 0)}
        if refuse:
            self.store.event("REFUSED", fam, self.now, search=s.get("id"), why=why, **kw)
        if mine:
            st["search"] = None
        return f"evolver: {fam} {outcome}: {why}"

    # ---------------- one backtest ----------------
    def parent_doc(self, s: dict) -> dict:
        return load(self.root / s["path"])

    def workers(self) -> int:
        """`parallel.workers` in control/evolution.yaml: backtests side by side in one step (1 = one at a time)."""
        return max(1, int((self.cfg.get("parallel") or {}).get("workers") or 1))

    def run_backtest(self, doc, symbol, tf, start, end, **kw):
        fn, cache = self._runner(1)
        return fn(doc, symbol, tf, start, end, cache=cache, **kw)

    @staticmethod
    def backtest_kw(s: dict) -> dict:
        """The backtest's extra arguments for this search: a null chain's shuffled price path (climb.py, T-82)."""
        return {"noise": s["noise"]} if s.get("noise") else {}

    def unit_kw(self, s: dict, vid: str) -> dict:
        """backtest_kw, plus `context` for a features run (T-144: each trade's feature values)."""
        return {**self.backtest_kw(s), **({"context": True} if s["variants"][vid].get("features") else {})}

    def _runner(self, n_jobs: int):
        """(fn, cache) for pool.run: in a pool the children open their own cache (fn None = the real backtest)."""
        real = self._backtest is None or getattr(self._backtest, "__module__", "") == "tradelab.backtest.run"
        if self.workers() > 1 and n_jobs > 1:
            return (None if real else self._backtest), None
        if self._backtest is None:
            from ..backtest.run import backtest
            self._backtest = backtest
        if self.cache is None and real:
            from ..backtest.run import default_cache
            self.cache = default_cache(self.root, self.data)
        return self._backtest, self.cache

    def period(self, s: dict, period: str) -> tuple[str, str]:
        """(start, end) ISO of one of the search's periods (`s["window"][period]`)."""
        return tuple(s["window"][period])

    def _prepare(self, s: dict, vid: str, sym: str, tf: str, period: str):
        """(doc, start, end, key, the result if already known): from an earlier run, or for the parent from the
        backfill's cell when it splits exactly (`segment`)."""
        a, b = self.period(s, period)
        doc = V.apply(self.parent_doc(s), V.run_changes(s["variants"][vid]["changes"]))   # a drop: kept tracks as before
        if s["variants"][vid].get("features"):                  # the features run: every feature recorded (T-144)
            from .features import with_context
            doc = with_context(doc)
        kw = self.unit_kw(s, vid)
        key = V.fingerprint([doc, sym, tf, a, b, COSTS_V] + ([kw] if kw else []))   # a new cost model never reuses old results
        res = self.store.run(key)
        if res is None and vid == "P" and not kw:
            res = self.from_cell(s, sym, tf, a, b)
            if res is not None:
                self.store.keep_run(key, res)
                s["reused"] = int(s.get("reused") or 0) + 1
        return doc, a, b, key, res

    def _keep(self, key: str, out: dict) -> dict:
        res = {"trades": rows(out), "n": out.get("trades"), "data_warning": out.get("data_warning"),
               "cost_r": out.get("cost_r")}                     # the score rule's cost guard (T-120)
        if out.get("trade_context") is not None:                # a features run (T-144): values and side a trade
            f = out.get("trade_fields") or ["open", "exit", "side", "r"]
            i = f.index("side") if "side" in f else None
            res["context"] = [{**(c or {}), "side": None if i is None else t[i]}
                              for t, c in zip(out.get("trade_log") or [], out["trade_context"])]
        self.store.keep_run(key, res)
        return res

    def unit(self, s: dict, vid: str, sym: str, tf: str, period: str) -> None:
        """One unit, here (the batch in advance() does the same for several at once)."""
        doc, a, b, key, res = self._prepare(s, vid, sym, tf, period)
        if res is None:
            t = time.time()
            out = self.run_backtest(doc, sym, tf, datetime.fromisoformat(a), datetime.fromisoformat(b),
                                    **self.unit_kw(s, vid))
            s["cpu_s"] = s.get("cpu_s", 0.0) + time.time() - t
            self._keep(key, out)
        s["results"][f"{vid}|{sym}|{tf}|{period}"] = key
        s["units"] += 1

    def from_cell(self, s: dict, sym: str, tf: str, a: str, b: str) -> dict | None:
        """The parent's trades over [a, b) from the backfill cell of this window's period, or None."""
        per = self.cell_period()
        if per is None:
            return None
        fam, ver = s["parent"].split("@v")
        try:
            cell = json.loads((self.data / "research" / "backfill" / fam / f"v{ver}" / f"{sym}_{tf}_{per}.json")
                              .read_text(encoding="utf-8"))
        except (OSError, ValueError):
            return None
        return segment(cell, a, b)

    def vtracks(self, s: dict, vid: str) -> list[list[str]]:
        """The tracks a variant trades (a drop removes some of the search's tracks, a widening adds some: never
        one the base's market.avoid names)."""
        ch = s["variants"][vid]["changes"]
        avoid = ()
        if any(c["path"] in V.MARKET and set(c["to"]) > set(c["from"]) for c in ch):
            avoid = (self.parent_doc(s).get("market") or {}).get("avoid") or ()
        return V.tracks_after(s["tracks"], ch, avoid)

    def trades(self, s: dict, vid: str, period: str, tracks=None) -> list[tuple[str, float]]:
        """A variant's trades over a period as (exit, R), sorted; `tracks`: only those of its tracks."""
        out = []
        for sym, tf in self.vtracks(s, vid) if tracks is None else tracks:
            key = s["results"].get(f"{vid}|{sym}|{tf}|{period}")
            res = self.store.run(key) if key else None
            out += [(t[0], float(t[1])) for t in (res or {}).get("trades") or []]
        return sorted(out)

    def rows(self, s: dict, vid: str, period: str) -> list[dict]:
        """A variant's trades over a period as {exit, r, open, exit_reason, mfe_r, mae_r, post_r} (None = unknown),
        a features run's with `side` and `ctx` (the feature values) too."""
        out = []
        for sym, tf in self.vtracks(s, vid):
            key = s["results"].get(f"{vid}|{sym}|{tf}|{period}")
            res = self.store.run(key) if key else None
            got = [dict(zip(KEPT, list(t) + [None] * (len(KEPT) - len(t)))) for t in (res or {}).get("trades") or []]
            ctx = (res or {}).get("context")
            if ctx is not None and len(ctx) == len(got):
                for row, c in zip(got, ctx):
                    row["side"] = c.get("side")
                    row["ctx"] = {k: v for k, v in c.items() if k != "side"}
            out += got
        return sorted(out, key=lambda x: x["exit"])

    # ---------------- the stages ----------------
    def advance(self, st: dict) -> str:
        s = st["search"]
        fam = s["family"]
        if not self.valid(s):                                   # another cost model or older rules: never mix
            st["search"] = None
            return f"evolver: {s['id']} {s['parent']} dropped (measured under older rules or costs); it starts again"
        if s["todo"]:
            return self._batch(st, s)
        return getattr(self, f"_after_{s['stage']}")(st, s)

    def _batch(self, st: dict, s: dict) -> str:
        """The next `workers` units of the stage, side by side (pool.py); results kept in the order of the todo
        list, so a batch gives exactly what the same units give one at a time."""
        batch = [list(x) for x in s["todo"][: self.workers()]]
        prepared, jobs = [], []
        for item in batch:
            vid, sym, tf, period = item
            try:
                doc, a, b, key, res = self._prepare(s, vid, sym, tf, period)
            except SpecError as e:
                prepared.append((item, None, None, ("spec", str(e), 0.0)))
                continue
            if res is None:
                prepared.append((item, key, len(jobs), None))
                kw = self.unit_kw(s, vid)
                jobs.append((doc, sym, tf, a, b) + ((kw,) if kw else ()))
            else:
                prepared.append((item, key, None, ("known", res, 0.0)))
        fn, cache = self._runner(len(jobs))
        outs = pool.run(jobs, self.workers(), fn=fn, cache=cache, root=self.root, data=self.data)
        skipped = []
        for item, key, j, got in prepared:
            vid = item[0]
            if s["variants"][vid].get("invalid"):
                continue                                        # skipped earlier in this batch
            got = got if got is not None else outs[j]
            ended = self.unit_done(st, item, key, got)
            if ended:
                return ended
            if got[0] == "spec":
                skipped.append(f"{vid} ({got[1]})")
        left = len(s["todo"])
        what = f"{len(jobs)} backtest(s)" + (f", {len(batch) - len(jobs) - len(skipped)} known" if len(batch) > len(jobs) else "")
        return (f"evolver: {s['id']} {s['parent']} {s['stage']} {what} ({left} left in stage)"
                + (f"; skipped {', '.join(skipped)}" if skipped else ""))

    # ---------------- the research scheduler's side (research/planners.py) ----------------
    @staticmethod
    def unit_key(s: dict, item: list) -> str:
        return f"{s['id']}|" + "|".join(str(x) for x in item)

    def units(self, st: dict, busy: set[str] | frozenset = frozenset()) -> tuple[list[dict], str | None]:
        """The current stage's units that need a backtest, in todo order (not those in `busy`): [{"item", "key",
        "unit": (doc, symbol, tf, start, end[, backtest kw])}]. A unit whose result is already known (an earlier run, the parent's
        backfill cell) or whose variant doesn't compile is recorded here at once. Returns (units, a message when
        the search ended on one of them)."""
        s = st.get("search")
        if not s or not s.get("todo") or not self.valid(s):
            return [], None                                     # nothing, or a search decide() drops
        ended = self.gone(st)
        if ended:
            return [], ended
        out = []
        for item in [list(x) for x in s["todo"]]:
            if self.unit_key(s, item) in busy or item not in s["todo"]:
                continue
            vid, sym, tf, period = item
            try:
                doc, a, b, key, res = self._prepare(s, vid, sym, tf, period)
            except SpecError as e:
                doc, key, res = None, None, ("spec", str(e), 0.0)
            else:
                res = ("known", res, 0.0) if res is not None else None
            if res is not None:
                ended = self.unit_done(st, item, key, res)
                if ended:
                    return [], ended
                continue
            kw = self.unit_kw(s, vid)
            out.append({"item": item, "key": key, "unit": (doc, sym, tf, a, b) + ((kw,) if kw else ())})
        return out, None

    def unit_done(self, st: dict, item: list, key: str | None, got: tuple) -> str | None:
        """One unit's result, (kind, result, seconds) with kind ok | known | spec | error: kept, the unit off the
        todo list. A parent that doesn't compile or a backtest error ends the search (the message is returned)."""
        s = st.get("search")
        if not s or item not in s["todo"] or s["variants"][item[0]].get("invalid"):
            return None
        fam = s["family"]
        vid, sym, tf, period = item
        kind, res, sec = got
        if kind == "spec":
            if vid == "P":
                return self._done(st, fam, s["key"], "error", f"the parent doesn't run: {res}", refuse=True)
            s["variants"][vid]["invalid"] = res
            s["todo"] = [x for x in s["todo"] if x[0] != vid]
            return None
        if kind == "error":                                     # no bars, a broken cache: try again next window
            log.warning("evolver backtest %s %s@%s %s: %s", vid, sym, tf, period, res)
            return self._done(st, fam, s["key"], "error", str(res)[:200], refuse=True)
        if kind == "ok":
            s["cpu_s"] = s.get("cpu_s", 0.0) + sec
            self._keep(key, res)
        s["results"][f"{vid}|{sym}|{tf}|{period}"] = key
        s["units"] += 1
        s["todo"].remove(item)
        return None

    def decide(self, st: dict) -> str | None:
        """One decision without a backtest, when no unit of the search is waiting or in flight: the daily
        lifecycle, a new search, or the next stage. None when there is nothing to decide."""
        if self.cfg.get("enabled") is False:
            return None
        from .lifecycle import lifecycle
        msg = lifecycle(self, st)
        if msg:
            return msg
        s = st.get("search")
        if not s:
            return self.start(st)
        ended = self.gone(st)
        if ended:
            return ended
        if s.get("todo") and self.valid(s):
            return None
        return self.advance(st)                                 # the next stage, or a search from older rules dropped

    def jobs_tried(self, family: str) -> int:
        try:
            from ..research.jobs import variants_tried
        except ImportError:
            return 0
        return variants_tried(self.data, family)


def rows(out: dict) -> list[list]:
    """A backtest's trades as kept rows (KEPT order); the fields a run made before T-69 lacks are left out."""
    f = out.get("trade_fields") or ["open", "exit", "side", "r"]
    ie, ir = f.index("exit"), f.index("r")
    idx = [ie, ir, f.index("open") if "open" in f else ie] + [f.index(k) for k in KEPT[3:] if k in f]
    return [[row[i] if i < len(row) else None for i in idx] for row in out.get("trade_log") or []]


def segment(cell: dict, a: str, b: str) -> dict | None:
    """The trades a separate backtest over [a, b) would give, taken from a backfill cell's continuous run, or None
    when the split could differ. Measured 2026-10-01 (tests/unit/test_evolver.py): the engine warms up on a fixed
    window of bars, so a run started inside the cell sees the same indicators; what differs is state carried over a
    boundary. So: the cell's cost model, [a, b) inside the cell, no trade open across a (or b, where a separate run
    would close it at the end), and none opened within a day of a: before it (a day's entry count and cooldowns
    carry over), at it (a signal on the bar before a fills at a's open, and a separate run's warm-up never trades)
    or just after it (a pending entry placed before a can fill later)."""
    if cell.get("costs_v", 1) != COSTS_V:
        return None
    f = cell.get("trade_fields") or []
    if not {"open", "exit", "r"} <= set(f) or not cell.get("start") or not cell.get("end"):
        return None
    io, ie = f.index("open"), f.index("exit")
    A, B = datetime.fromisoformat(a), datetime.fromisoformat(b)
    cs, ce = datetime.fromisoformat(cell["start"]), datetime.fromisoformat(cell["end"])
    if not (cs <= A and B <= ce):
        return None
    log_ = cell.get("trade_log") or []
    for t in log_:
        o, x = datetime.fromisoformat(t[io]), datetime.fromisoformat(t[ie])
        if A > cs and (o < A <= x or A - timedelta(days=1) <= o < A + timedelta(days=1)):
            return None
        if B < ce and o < B < x:
            return None
    trades = rows({**cell, "trade_log": [t for t in log_ if A <= datetime.fromisoformat(t[io]) < B]})
    return {"trades": trades, "n": len(trades), "data_warning": cell.get("data_warning"), "from_cell": True,
            "cost_r": cell.get("cost_r")}                       # the cell's round trip a trade (T-22): the cost guard
