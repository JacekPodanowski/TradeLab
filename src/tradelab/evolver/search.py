"""The evolver's search: one family, one parent, one history window, one backtest per step (docs/EVOLUTION.md §4).

    window   the last `validation.history_months` (36) before the holdout (never the 6 sealed months):
             in-sample (IS) = the first 70%; out of sample (OOS) = the most recent 30%, in `folds` (3) walk-forward
             folds, each starting `embargo_days` after its boundary
    parent   the family's champion, backtested on IS over every active track, pooled
             → the gate decide.evolver_parent (≥ 100 trades; control/evidence.yaml, docs/EVIDENCE.md). Its
             trades come from the backfill's cell of the same period (3Y = these 36 months) when that cell's
             continuous run splits exactly like separate runs would (`from_cell`), else it is backtested
    screen   with enough candidates, successive halving (screen.evolver): every candidate on the first part of
             IS, the best 1/eta go on to the full IS; the rest count as tests that can't be findings
    candidates  every single change inside `evolution` (an optional filter on, a tune param ±1 step, then its
             coarse grid: `search.grid_points` values over its whole range) on IS;
             each is a variant tried: a trial in the evidence ledger (pool evolver:<family>) and a row in the
             registry. A finding passes decide.evolver_finding: d ≥ min_effect_r vs the parent on the same
             days, ≥ min_trade_ratio of its trades, and online FDR (LORD++) over every variant ever tried
    combo    the best two findings together (when max_changes_per_version allows 2), also a variant tried
    neighbours  decide.evolver_neighbours: a tuned value's neighbours (±1 step, both sides) must be positive too
    OOS      decide.evolver_oos: parent vs the one finalist, E better by min_e_improvement, enough trades,
             drawdown at most max_dd_worsening worse, on the pooled OOS trades and in at least 2 of the 3 folds
             (every fold's test is a row in the registry); then CPCV (cpcv.py, A-28): the selection redone on
             C(N, K) purged splits of the whole window must beat the parent on `validation.cpcv.min_share` of
             its C(N-1, K-1) out-of-sample paths (an extra rule: decide.evolver_oos is unchanged)
    deploy   strategies/<family>/v<N+1>.tsf.yaml (origin: lab, lineage), `tradelab validate`, CHANGELOG.md

A search is refused at the first rule it fails, with the reason in events.jsonl. The limits (cap, active,
cooldown, per day) are checked when a search starts and again before a file is written.

Two ways to run it: in the Lab, the research scheduler's evolver lane (research/planners.py) hands each backtest
unit of the current stage to a core as its own task (`units`, then `unit_done` with its result) and takes the
decisions between stages itself (`decide`: the lifecycle, a new search, the next stage once every unit is in). In a
shell, `step` runs one batch of units (`parallel.workers` side by side, pool.py), then returns.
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
from ..evidence import EVIDENCE_V, Ledger, Sample, gate
from ..evidence.methods.basic import keep_count
from . import pool
from . import portfolio as pf
from . import variants as V
from ..strategy import params as P
from .cpcv import cpcv
from .stats import difference, plateau, pooled, spearman
from .store import Store

log = logging.getLogger("tradelab.evolver")
UTC = timezone.utc
UNDER_TEST_MIN_TRADES = 100   # a family under test is searched once its 3Y backfill has this many trades (owner, 2026-10-06)


PLATEAU_MIN = 0.7      # a finalist's neighbours must earn >= 70% of its E (A-27; tighter than the neighbour gate alone)
RANKS_HOLD = 0.5       # Spearman of IS vs OOS over the finalist, its neighbours and the parent: the ranking holds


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
        self.grid_points = int((self.cfg.get("search") or {}).get("grid_points") or 0)
        self.plateau_min = float((self.cfg.get("search") or {}).get("plateau_min", PLATEAU_MIN))
        self.cpcv_cfg = dict(self.val.get("cpcv") or {})
        V.set_tune_defaults(P.load_defaults(self.root))   # TSF 1.2: the default stop and target ranges (T-66)

    def search_key(self, fam: str, parent: int, win: dict, symbol: str | None = None) -> str:
        """A family (or its specialization on `symbol`) is searched once per key: new costs, evidence rules, grid or
        CPCV search it again. One builder for both, so a specialization finds its general search's key."""
        key = f"{fam}@v{parent}{'>' + symbol if symbol else ''}|{win['start'][:10]}|costs_v{COSTS_V}|ev{EVIDENCE_V}"
        if self.grid_points >= 2:
            key += f"|g{self.grid_points}"
        if int(self.cpcv_cfg.get("groups") or 0) >= 3:
            key += f"|cpcv{int(self.cpcv_cfg['groups'])}"
        return key + "|tune2"           # T-66: default stop/target ranges and constraints: a new candidate set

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
        """IS and OOS inside the last history_months before the holdout (at least the 6 sealed months); OOS in
        `folds` consecutive walk-forward folds, each starting `embargo_days` after its boundary (a trade opened
        just before a boundary can't lean on the next fold; López de Prado 2018)."""
        end = add_months(month_start(self.now), -max(int(self.val.get("holdout_months") or 0), HOLDOUT_MONTHS))
        start = add_months(end, -int(self.val.get("history_months") or 12))
        midnight = dict(hour=0, minute=0, second=0, microsecond=0)
        oos = (end - (end - start) * float(self.val.get("oos_fraction") or 0.3)).replace(**midnight)
        k, emb = max(1, int(self.val.get("folds") or 1)), timedelta(days=int(self.val.get("embargo_days") or 0))
        cuts = [(oos + (end - oos) * i / k).replace(**midnight) for i in range(k)] + [end]
        folds = [[(a + emb).isoformat(), b.isoformat()] for a, b in zip(cuts, cuts[1:])]
        return {"start": start.isoformat(), "oos": oos.isoformat(), "end": end.isoformat(), "folds": folds}

    def cell_period(self) -> str | None:
        """The backfill period that covers exactly this window (36 months = 3Y), or None."""
        months = int(self.val.get("history_months") or 12)
        p = f"{months // 12}Y"
        return p if months % 12 == 0 and p in PERIODS else None

    def tracks(self, doc: dict) -> list[list[str]]:
        act = active_symbols(self.root)
        return [[s, tf] for s, tf in tracks(doc) if is_active(s, act)]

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
                msg = self.start(st) if not st.get("search") else self.advance(st)
            self.store.save(st)
            return msg
        finally:
            self.store.unlock()

    def searchable(self, fam: str, entry: dict, versions) -> int | None:
        """The version the evolver searches from, or None. A trading family: its champion. A family under test
        (`enabled: false`; owner 2026-10-06): once its 3Y backfill, pooled over its tracks under the current cost
        model, has at least UNDER_TEST_MIN_TRADES trades and a positive total. Its new versions are backfilled and
        judged like any version, never traded (the Trader's bundle takes only enabled families)."""
        if entry.get("enabled", True) is not False:
            return self.champion(entry, self.active(entry, versions))
        on = {**entry, "enabled": True}
        parent = self.champion(on, self.active(on, versions))
        if parent is None:
            return None
        trades, r = self.backfill_3y(fam, parent)
        return parent if trades >= UNDER_TEST_MIN_TRADES and r > 0 else None

    def backfill_3y(self, fam: str, parent: int) -> tuple[int, float]:
        """(trades, total R) of a version's 3Y backfill cells under the current cost model, all tracks pooled."""
        n, r = 0, 0.0
        for p in (self.data / "research" / "backfill" / fam / f"v{parent}").glob("*_3Y.json"):
            try:
                doc = json.loads(p.read_text(encoding="utf-8"))
            except (OSError, ValueError):
                continue
            if doc.get("costs_v", 1) == COSTS_V:
                n += int(doc.get("trades") or 0)
                r += float(doc.get("r") or 0.0)
        return n, r

    def upcoming(self, n: int = 4) -> list[str]:
        """What the evolver does next, read only (the panel's core columns, 2026-10-06): the running search's next
        units, then the families start() would search next, in its order."""
        st = self.store.state()
        out = []
        cur = st.get("search")
        if cur:
            left = len(cur.get("todo") or [])
            out.append(f"search {cur.get('parent')}: {cur.get('stage')}, {left} backtests left")
        win = self.window()
        todo = []
        for fam, entry in self.portfolio().items():
            entry = entry or {}
            if cur and fam == cur.get("family"):
                continue
            vs = self.versions(fam)
            parent = self.searchable(fam, entry, vs)
            if parent is None or not V.candidates(_yaml(vs[parent])):
                continue
            key = self.search_key(fam, parent, win)
            done = (st.get("done") or {}).get(fam) or {}
            if done.get("key") == key:
                continue
            lim = self.limit(fam, entry, vs)
            if lim and lim[0] == "wait":
                continue
            todo.append((done.get("at") or "", fam, parent))
        out += [f"search {fam}@v{parent}" for _, fam, parent in sorted(todo)]
        return out[:n]

    def start(self, st: dict) -> str | None:
        win = self.window()
        port = self.portfolio()
        todo = []
        for fam, entry in port.items():
            entry = entry or {}
            vs = self.versions(fam)
            parent = self.searchable(fam, entry, vs)          # under-test families too, once their 3Y earns it
            if parent is None:
                continue
            doc = _yaml(vs[parent])
            if not V.candidates(doc):
                continue                                    # frozen: nothing the evolver may change
            key = self.search_key(fam, parent, win)          # new costs, rules, grid or CPCV: search again
            done = (st.get("done") or {}).get(fam) or {}
            if done.get("key") == key:
                continue
            todo.append((done.get("at") or "", fam, entry, vs, parent, doc, key))
        for _, fam, entry, vs, parent, doc, key in sorted(todo, key=lambda x: (x[0], x[1])):
            lim = self.limit(fam, entry, vs)
            if lim and lim[0] == "wait":
                continue
            if lim:
                self.store.event("NEEDS_REVIEW", fam, self.now, variant=f"{fam}@v{parent}", why=lim[1])
                return self._done(st, fam, key, "needs_review", lim[1])
            trs = self.tracks(doc)
            if not trs:
                return self._done(st, fam, key, "refused", "no active tracks", refuse=True)
            gate = self.backfill_gate(fam, parent, trs, win)
            if gate:
                return self._done(st, fam, key, "refused", gate, refuse=True, variant=f"{fam}@v{parent}")
            st["seq"] = int(st.get("seq") or 0) + 1
            st["search"] = {"id": f"S-{st['seq']:04d}", "family": fam, "parent": f"{fam}@v{parent}",
                            "path": vs[parent].relative_to(self.root).as_posix(), "key": key, "window": win,
                            "tracks": trs, "started_at": self.now.isoformat(timespec="seconds"), "t0": time.time(),
                            "cpu_s": 0.0, "costs_v": COSTS_V, "stage": "parent", "variants": {"P": {"changes": [], "role": "parent"}},
                            "todo": [["P", s, tf, "is"] for s, tf in trs], "results": {}, "units": 0}
            self.store.event("SEARCH", fam, self.now, variant=f"{fam}@v{parent}", search=st["search"]["id"],
                             why=f"IS {win['start'][:10]}..{win['oos'][:10]}, OOS ..{win['end'][:10]}, {len(trs)} tracks")
            return f"evolver: search {st['search']['id']} {fam}@v{parent} started ({len(trs)} tracks)"
        return self.start_specialize(st, port, win)

    # ---------------- specialize (docs/EVOLUTION.md §4a, T-14) ----------------
    def adjusted_of(self, fam: str) -> dict[str, list[str]]:
        """The adjusted families based on `fam`: {family: its symbols}."""
        out = {}
        for d in (self.root / "strategies").iterdir() if (self.root / "strategies").is_dir() else []:
            for p in sorted(d.glob("v*.tsf.yaml"))[:1]:
                sc = (_yaml(p).get("meta") or {}).get("scope") or {}
                if sc.get("type") == "adjusted" and str(sc.get("base") or "").split("@")[0] == fam:
                    out[d.name] = list((sc.get("adjusted_for") or {}).get("symbols") or [])
        return out

    def specialized_last_week(self) -> int:
        cut = (self.now - timedelta(days=7)).isoformat()
        return sum(1 for e in self.news() if e.get("origin") == "specialize" and e["at"] >= cut)

    def start_specialize(self, st: dict, port: dict, win: dict) -> str | None:
        """A search tuned on one symbol's tracks only, once the family's general search of this window is done:
        the symbol with the most parent trades (≥ specialize.min_symbol_trades) that has no adjusted family yet.
        Limits: specialize.max_adjusted_per_general, max_new_per_week; an adjusted family never specializes."""
        sp = self.cfg.get("specialize") or {}
        if not sp.get("enabled") or self.specialized_last_week() >= int(sp.get("max_new_per_week") or 1):
            return None
        for fam, entry in sorted(port.items()):
            entry = entry or {}
            vs = self.versions(fam)
            parent = self.champion(entry, self.active(entry, vs))
            if parent is None:
                continue
            doc = _yaml(vs[parent])
            if ((doc.get("meta") or {}).get("scope") or {}).get("type") != "general" or not V.candidates(doc):
                continue
            if len({t[0] for t in self.tracks(doc)}) < 2:
                continue                                         # one symbol: the general one is already tuned on it
            general = self.search_key(fam, parent, win)    # was built without the grid suffix: never matched
            done = st.get("done") or {}
            if (done.get(fam) or {}).get("key") != general:
                continue                                         # the general search of this window comes first
            adj = self.adjusted_of(fam)
            if len(adj) >= int(sp.get("max_adjusted_per_general") or 5):
                continue
            taken = {x for syms in adj.values() for x in syms}
            counts = (done.get(fam) or {}).get("symbols") or {}
            for sym, n in sorted(counts.items(), key=lambda x: (-x[1], x[0])):
                key = self.search_key(fam, parent, win, sym)
                if n < int(sp.get("min_symbol_trades") or 100) or sym in taken or \
                        (done.get(f"{fam}>{sym}") or {}).get("key") == key:
                    continue
                trs = [t for t in self.tracks(doc) if t[0] == sym]
                if not trs or (self.root / "strategies" / f"{fam}_{sym.lower()}").exists():
                    continue
                st["seq"] = int(st.get("seq") or 0) + 1
                st["search"] = {"id": f"S-{st['seq']:04d}", "family": fam, "parent": f"{fam}@v{parent}",
                                "path": vs[parent].relative_to(self.root).as_posix(), "key": key, "window": win,
                                "specialize": sym, "done_key": f"{fam}>{sym}",
                                "tracks": trs, "started_at": self.now.isoformat(timespec="seconds"), "t0": time.time(),
                                "cpu_s": 0.0, "costs_v": COSTS_V, "stage": "parent",
                                "variants": {"P": {"changes": [], "role": "parent"}},
                                "todo": [["P", s_, tf, "is"] for s_, tf in trs], "results": {}, "units": 0}
                self.store.event("SEARCH", fam, self.now, variant=f"{fam}@v{parent}", search=st["search"]["id"],
                                 symbol=sym, why=f"specialize on {sym} ({n} parent trades), {len(trs)} tracks")
                return f"evolver: search {st['search']['id']} {fam}@v{parent} specialize on {sym} started"
        return None

    def _done(self, st: dict, fam: str, key: str, outcome: str, why: str, refuse: bool = False, **kw) -> str:
        s = st.get("search") or {}
        mine = s.get("family") == fam and s.get("key") == key
        dur = round(time.time() - s["t0"], 1) if mine and s.get("t0") else 0.0
        slot = s.get("done_key") or fam if mine else fam             # a specialize search: <family>><symbol>
        st.setdefault("done", {})[slot] = {"key": key, "at": self.now.isoformat(timespec="seconds"), "outcome": outcome,
                                           "symbols": s.get("symbols") if mine else None,
                                          "why": why, "search": s.get("id"), "duration_s": dur,
                                          "backtest_s": round(s.get("cpu_s", 0.0), 1), "backtests": s.get("units", 0),
                                          "from_cells": s.get("reused", 0)}
        if refuse:
            self.store.event("REFUSED", fam, self.now, search=s.get("id"), why=why,
                             **({"symbol": s["specialize"]} if mine and s.get("specialize") else {}), **kw)
        if mine:
            st["search"] = None
        return f"evolver: {fam} {outcome}: {why}"

    def backfill_gate(self, fam: str, parent: int, trs, win: dict) -> str | None:
        """The evidence rule on the parent's backfill trades inside IS, before any backtest runs. None when it
        passes or the backfill doesn't cover IS on every track (the search then checks its own parent run)."""
        base = self.data / "research" / "backfill" / fam / f"v{parent}"
        out = []
        for s, tf in trs:
            try:
                doc = json.loads((base / f"{s}_{tf}_{self.cell_period() or '1Y'}.json").read_text(encoding="utf-8"))
            except (OSError, ValueError):
                return None
            if doc.get("costs_v", 1) != COSTS_V:                    # measured with another cost model
                return None
            if not (doc.get("start", "9") <= win["start"] and doc.get("end", "") >= win["oos"]):
                return None
            fields = doc.get("trade_fields") or []
            if "exit" not in fields or "r" not in fields:
                return None
            i_open, i_exit, i_r = fields.index("open"), fields.index("exit"), fields.index("r")
            out += [(t[i_exit], t[i_r]) for t in doc.get("trade_log") or []
                    if t[i_open] >= win["start"][:19] and t[i_exit] < win["oos"][:19]]
        if self.g("decide.evolver_parent").test(Sample.trades(out), family=fam, record=False):
            return None
        return self._evidence_why(pooled(out), "backfill IS")

    def fit(self, s: dict) -> dict[str, str]:
        """FAV / AVOID / OPEN per track from the parent's IS trades (decide.verdict / decide.verdict_avoid), each
        judged from symbols.drop_track_after_trades (100) trades on."""
        need = int((self.cfg.get("symbols") or {}).get("drop_track_after_trades") or 100)
        out = {}
        for sym, tf in s["tracks"]:
            res = self.store.run(s["results"].get(f"P|{sym}|{tf}|is") or "")
            tr = [(t[0], float(t[1])) for t in (res or {}).get("trades") or []]
            v = "OPEN"
            if len(tr) >= need:
                smp = Sample.trades(tr)
                v = "FAV" if self.g("decide.verdict").test(smp, record=False) else \
                    "AVOID" if self.g("decide.verdict_avoid").test(smp, record=False) else "OPEN"
            out[f"{sym}@{tf}"] = v
        return out

    def findings_for(self, variant: str) -> list[dict]:
        """The analyzer's kept segment findings and MFE checks of `variant` (results/data/findings.csv, T-10)."""
        import csv
        try:
            with open(self.root / "results" / "data" / "findings.csv", encoding="utf-8", newline="") as f:
                return [r for r in csv.DictReader(f) if r.get("variant") == variant and r.get("kept") == "1"]
        except OSError:
            return []

    @property
    def min_n(self) -> int:
        return int(self.g("decide.evolver_parent").param("floor", "n", 100))

    def _evidence_why(self, s: dict, where: str) -> str:
        half = "-" if s["half"] is None else f"{s['half']:.2f}"
        return (f"evidence ({where}): parent n={s['n']}, E {_r(s['e'])} ±{half}R; "
                f"needs ≥{self.min_n} trades")

    # ---------------- one backtest ----------------
    def parent_doc(self, s: dict) -> dict:
        return load(self.root / s["path"])

    def workers(self) -> int:
        """`parallel.workers` in control/evolution.yaml: backtests side by side in one step (1 = one at a time)."""
        return max(1, int((self.cfg.get("parallel") or {}).get("workers") or 1))

    def run_backtest(self, doc, symbol, tf, start, end):
        fn, cache = self._runner(1)
        return fn(doc, symbol, tf, start, end, cache=cache)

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
        w = s["window"]
        if period[:1] == "f" and period[1:].isdigit():
            return tuple(w["folds"][int(period[1:]) - 1])
        return {"is": (w["start"], w["oos"]), "oos": (w["oos"], w["end"]),
                "short": (w["start"], s.get("short_end") or w["oos"])}[period]

    def _prepare(self, s: dict, vid: str, sym: str, tf: str, period: str):
        """(doc, start, end, key, the result if already known): from an earlier run, or for the parent from the
        backfill's cell when it splits exactly (`segment`)."""
        a, b = self.period(s, period)
        doc = V.apply(self.parent_doc(s), V.run_changes(s["variants"][vid]["changes"]))   # a drop: kept tracks as before
        key = V.fingerprint([doc, sym, tf, a, b, COSTS_V])           # a new cost model never reuses old results
        res = self.store.run(key)
        if res is None and vid == "P":
            res = self.from_cell(s, sym, tf, a, b)
            if res is not None:
                self.store.keep_run(key, res)
                s["reused"] = int(s.get("reused") or 0) + 1
        return doc, a, b, key, res

    def _keep(self, key: str, out: dict) -> dict:
        f = out.get("trade_fields") or ["open", "exit", "side", "r"]
        ie, ir = f.index("exit"), f.index("r")
        io = f.index("open") if "open" in f else ie
        res = {"trades": [[row[ie], row[ir], row[io]] for row in out.get("trade_log") or []], "n": out.get("trades"),
               "data_warning": out.get("data_warning")}
        self.store.keep_run(key, res)
        return res

    def unit(self, s: dict, vid: str, sym: str, tf: str, period: str) -> None:
        """One unit, here (the batch in advance() does the same for several at once)."""
        doc, a, b, key, res = self._prepare(s, vid, sym, tf, period)
        if res is None:
            t = time.time()
            out = self.run_backtest(doc, sym, tf, datetime.fromisoformat(a), datetime.fromisoformat(b))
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
        """The tracks a variant trades (a drop removes some of the search's tracks)."""
        return V.tracks_after(s["tracks"], s["variants"][vid]["changes"])

    def trades(self, s: dict, vid: str, period: str) -> list[tuple[str, float]]:
        out = []
        for sym, tf in self.vtracks(s, vid):
            key = s["results"].get(f"{vid}|{sym}|{tf}|{period}")
            res = self.store.run(key) if key else None
            out += [(t[0], float(t[1])) for t in (res or {}).get("trades") or []]
        return sorted(out)

    def spans(self, s: dict, vid: str, periods: list[str]) -> list[tuple[str, str, float]]:
        """[(open, exit, R)] of a variant over these periods (a run kept before open times were stored: its exit)."""
        out = []
        for per in periods:
            for sym, tf in self.vtracks(s, vid):
                key = s["results"].get(f"{vid}|{sym}|{tf}|{per}")
                res = self.store.run(key) if key else None
                out += [(t[2] if len(t) > 2 else t[0], t[0], float(t[1])) for t in (res or {}).get("trades") or []]
        return sorted(out)

    def selection(self, s: dict) -> list[str]:
        """The variants the search chose among on the full IS: candidates and the combination, judged."""
        return [v for v, x in s["variants"].items() if x["role"] in ("candidate", "combo") and x.get("d") is not None
                and not x.get("screened_out") and not x.get("invalid")]

    # ---------------- the stages ----------------
    def advance(self, st: dict) -> str:
        s = st["search"]
        fam = s["family"]
        if s.get("costs_v") != COSTS_V:                         # the cost model changed mid-search: never mix
            st["search"] = None
            return f"evolver: {s['id']} {s['parent']} dropped (cost model changed); it starts again"
        if "folds" not in s["window"]:                          # a search from before T-15's walk-forward folds
            st["search"] = None
            return f"evolver: {s['id']} {s['parent']} dropped (the window now has walk-forward folds); it starts again"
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
                jobs.append((doc, sym, tf, a, b))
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
        "unit": (doc, symbol, tf, start, end)}]. A unit whose result is already known (an earlier run, the parent's
        backfill cell) or whose variant doesn't compile is recorded here at once. Returns (units, a message when
        the search ended on one of them)."""
        s = st.get("search")
        if not s or not s.get("todo") or s.get("costs_v") != COSTS_V or "folds" not in s["window"]:
            return [], None                                     # nothing, or a search decide() drops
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
            out.append({"item": item, "key": key, "unit": (doc, sym, tf, a, b)})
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
        if s.get("todo") and s.get("costs_v") == COSTS_V and "folds" in s["window"]:
            return None
        return self.advance(st)                                 # the next stage, or a search from older rules dropped

    def _add(self, s: dict, vid: str, changes: list[dict], role: str, period: str = "is") -> None:
        s["variants"][vid] = {"changes": changes, "role": role}
        s["todo"] += [[vid, sym, tf, period] for sym, tf in self.vtracks(s, vid)]

    def _after_parent(self, st, s) -> str:
        par = self.trades(s, "P", "is")
        p = pooled(par)
        s["parent_is"] = {k: p[k] for k in ("n", "e", "pf", "half", "dd")}
        if not self.g("decide.evolver_parent").test(Sample.trades(par), family=s["family"], subject=s["parent"],
                                                    record=False):
            return self._done(st, s["family"], s["key"], "refused", self._evidence_why(p, "IS"), refuse=True,
                              variant=s["parent"])
        doc = self.parent_doc(s)
        s["fit"] = self.fit(s)                                   # per-track verdicts on the parent's IS (§4a)
        s["symbols"] = {}
        for sym, tf in s["tracks"]:
            res = self.store.run(s["results"].get(f"P|{sym}|{tf}|is") or "")
            s["symbols"][sym] = s["symbols"].get(sym, 0) + len((res or {}).get("trades") or [])
        cands = V.order(V.candidates(doc, self.grid_points) + V.drops(doc, s["tracks"], s["fit"]), self.findings_for(s["parent"]), doc)
        scr = self.g("screen.evolver")
        if len(cands) >= int(scr.param("halving", "min_candidates", 5)):
            w = s["window"]
            a, b = datetime.fromisoformat(w["start"]), datetime.fromisoformat(w["oos"])
            s["short_end"] = (a + (b - a) * float(scr.param("halving", "first", 0.34))).replace(
                hour=0, minute=0, second=0, microsecond=0).isoformat()
            s["todo"] += [["P", sym, tf, "short"] for sym, tf in s["tracks"]]
            for i, ch in enumerate(cands, 1):
                self._add(s, f"C{i}", ch, "candidate", "short")
            s["stage"] = "screen"
            return (f"evolver: {s['id']} parent IS n={p['n']} E {_r(p['e'])}: {len(cands)} candidates screened on "
                    f"IS ..{s['short_end'][:10]} first")
        for i, ch in enumerate(cands, 1):
            self._add(s, f"C{i}", ch, "candidate")
        s["stage"] = "candidates"
        return f"evolver: {s['id']} parent IS n={p['n']} E {_r(p['e'])}: {len(s['variants']) - 1} candidates queued"

    def _after_screen(self, st, s) -> str:
        """Successive halving (screen.evolver): rank the candidates by d vs the parent on the short window; the
        best go on to the full IS, the rest are recorded as tests that can't become findings."""
        par = self.trades(s, "P", "short")
        vids = [v for v, x in s["variants"].items() if x["role"] == "candidate" and not x.get("invalid")]
        meas = {}
        for vid in vids:
            mine = self.trades(s, vid, "short")
            meas[vid] = difference(mine, par)
        ranked = sorted(vids, key=lambda v: (meas[v]["d"] is None, -(meas[v]["d"] or 0.0), v))
        scr = self.g("screen.evolver")
        kept = []
        for rank, vid in enumerate(ranked):
            v = scr.test(family=s["family"], subject=f"{s['id']}:{vid}", rank=rank, of=len(ranked))
            if v:
                kept.append(vid)
                continue
            x = s["variants"][vid]
            x["screened_out"] = True
            d = meas[vid]
            row = self.store.record({"at": self.now.isoformat(timespec="seconds"), "family": s["family"],
                                     "search": s["id"], "parent": s["parent"], "role": "screened",
                                     "changes": x["changes"], "window": {**s["window"], "oos": s["short_end"]},
                                     "d": d["d"], "se": d["se"], "p": d["p"], "ledger": True})
            self.ledger.trial(f"evolver:{s['family']}", f"{s['id']}:{vid}", d["p"], discovery=False,
                              effect_r=d["d"], role="screened", registry=row["id"])
        for vid in kept:
            s["todo"] += [[vid, sym, tf, "is"] for sym, tf in self.vtracks(s, vid)]
        s["stage"] = "candidates"
        keep = keep_count(len(ranked), float(scr.param("halving", "eta", 3)), int(scr.param("halving", "min_keep", 2)))
        return f"evolver: {s['id']} screen: {len(kept)} of {len(ranked)} candidates go on to the full IS (keep {keep})"

    def _judge(self, s: dict, vids: list[str], role: str) -> None:
        """Measure each variant against the parent on IS and record it in the registry (a variant tried)."""
        par = self.trades(s, "P", "is")
        for vid in vids:
            v = s["variants"][vid]
            if v.get("invalid") or v.get("screened_out"):
                continue
            mine = self.trades(s, vid, "is")
            q = pooled(mine)
            d = difference(mine, par)
            row = self.store.record({"at": self.now.isoformat(timespec="seconds"), "family": s["family"],
                                     "search": s["id"], "parent": s["parent"], "role": role, "changes": v["changes"],
                                     "window": s["window"], "n": q["n"], "e": q["e"], "dd": q["dd"],
                                     "d": d["d"], "se": d["se"], "p": d["p"], "ledger": True})
            tr = self.ledger.trial(f"evolver:{s['family']}", f"{s['id']}:{vid}", d["p"],
                                   discovery=role in ("candidate", "combo"), n=q["n"], effect_r=d["d"],
                                   sr=(q["e"] / q["sd"]) if q.get("sd") else None, role=role, registry=row["id"])
            v.update(id=row["id"], n=q["n"], e=q["e"], d=d["d"], p=d["p"], se=d["se"], trial=tr["id"])

    def jobs_tried(self, family: str) -> int:
        try:
            from ..research.jobs import variants_tried
        except ImportError:
            return 0
        return variants_tried(self.data, family)

    def _findings(self, s: dict, record: bool = False) -> tuple[list[str], dict]:
        """Variants of this search that pass decide.evolver_finding (vs the parent on IS; the FDR runs over every
        variant ever tried in the family, plus the research jobs' sweeps as tests that can't be findings).
        Returns (the findings, best first; {variant: why})."""
        g = self.g("decide.evolver_finding")
        par = Sample.trades(self.trades(s, "P", "is"))
        extra = self.jobs_tried(s["family"])
        ok, whys = [], {}
        for vid, v in s["variants"].items():
            if v["role"] not in ("candidate", "combo") or v.get("d") is None or v.get("screened_out"):
                continue
            ver = g.test(Sample.trades(self.trades(s, vid, "is"), base=par), family=s["family"],
                         subject=f"{s['id']}:{vid}", pool=f"evolver:{s['family']}", trial_id=v.get("trial"),
                         p=v.get("p"), extra_m=extra, record=record)
            whys[vid] = ver.why
            if ver:
                ok.append(vid)
        return sorted(ok, key=lambda x: -s["variants"][x]["d"]), whys

    def _after_candidates(self, st, s) -> str:
        self._judge(s, [v for v, x in s["variants"].items() if x["role"] == "candidate"], "candidate")
        ok, _ = self._findings(s)
        if len(ok) >= 2 and V.max_changes(self.parent_doc(s), self.limits) >= 2:
            a = s["variants"][ok[0]]["changes"]
            b = next((s["variants"][x]["changes"] for x in ok[1:]
                      if s["variants"][x]["changes"][0]["path"] != a[0]["path"]), None)
            if b:
                self._add(s, "K", a + b, "combo")
                s["stage"] = "combo"
                return f"evolver: {s['id']} {len(ok)} findings; combining {V.label(a + b)}"
        return self._finalist(st, s)

    def _after_combo(self, st, s) -> str:
        self._judge(s, ["K"], "combo")
        return self._finalist(st, s)

    def _finalist(self, st, s) -> str:
        ok, whys = self._findings(s, record=True)
        tried = [(vid, v) for vid, v in s["variants"].items()
                 if v["role"] in ("candidate", "combo") and v.get("d") is not None and not v.get("screened_out")]
        if not ok:
            best = max(tried, key=lambda x: x[1]["d"], default=None)
            why = "no finding" + (f": best {V.label(best[1]['changes'])}: {whys.get(best[0], '')}"
                                  f" ({len(self.ledger.pool('evolver:' + s['family']))} tried in the family)"
                                  if best else "")
            return self._done(st, s["family"], s["key"], "refused", why, refuse=True, variant=s["parent"])
        s["finalist"] = ok[0]
        doc = self.parent_doc(s)
        fin = s["variants"][ok[0]]["changes"]
        n = 0
        for i, c in enumerate(fin):
            if not c["path"].startswith("params."):
                continue
            name = c["path"].split(".", 1)[1]
            for k in (-1, 1):                               # both sides of the new value; the parent's own
                far = V.neighbour(doc, name, c["to"], k)     # value is known (a ±1 step's near side)
                if far is not None and far != c["from"]:
                    n += 1
                    self._add(s, f"N{n}", fin[:i] + [{**c, "to": far}] + fin[i + 1:], "neighbour")
        s["stage"] = "neighbours"
        return f"evolver: {s['id']} finalist {V.label(fin)} (d {_r(s['variants'][ok[0]]['d'])}R); {n} neighbours queued"

    @staticmethod
    def _order(doc, name, value):
        spec = ((doc.get("evolution") or {}).get("tune") or {}).get(name) or {}
        return list(spec["choices"]).index(value) if "choices" in spec else value

    def _after_neighbours(self, st, s) -> str:
        nb = [v for v, x in s["variants"].items() if x["role"] == "neighbour"]
        self._judge(s, nb, "neighbour")
        fin = s["variants"][s["finalist"]]
        tuned = any(c["path"].startswith("params.") for c in fin["changes"])
        ns = [(V.label(s["variants"][v]["changes"]), None if s["variants"][v].get("invalid") else s["variants"][v].get("e"))
              for v in nb]
        ver = self.g("decide.evolver_neighbours").test(family=s["family"], subject=f"{s['id']}:{s['finalist']}",
                                                      tuned=tuned, neighbours=ns, parent_e=s["parent_is"]["e"])
        if not ver:
            return self._done(st, s["family"], s["key"], "refused", f"lucky spike: {V.label(fin['changes'])}, {ver.why}",
                              refuse=True, variant=s["parent"])
        if tuned:                                           # the plateau score (A-27): a peak or a plateau?
            score = plateau(fin.get("e"), [e for _, e in ns])
            kept = score is not None and score >= self.plateau_min
            s["plateau"] = {"score": score, "kept": kept}
            self.store.record({"at": self.now.isoformat(timespec="seconds"), "family": s["family"], "search": s["id"],
                               "parent": s["parent"], "role": "plateau", "changes": fin["changes"], "e": fin.get("e"),
                               "neighbours_e": [e for _, e in ns], "score": score, "min": self.plateau_min, "ok": kept})
            if not kept:
                return self._done(st, s["family"], s["key"], "refused",
                                  f"a spike, not a plateau: {V.label(fin['changes'])}, neighbours earn "
                                  + ("?" if score is None else f"{score:.0%}") + f" of its E (< {self.plateau_min:.0%})",
                                  refuse=True, variant=s["parent"])
        for per in self.fold_periods(s):
            s["todo"] += [["P", sym, tf, per] for sym, tf in s["tracks"]]
            s["todo"] += [[s["finalist"], sym, tf, per] for sym, tf in self.vtracks(s, s["finalist"])]
            for v in nb:                                    # the neighbours too: does the IS ranking hold OOS?
                if not s["variants"][v].get("invalid"):
                    s["todo"] += [[v, sym, tf, per] for sym, tf in self.vtracks(s, v)]
        if int(self.cpcv_cfg.get("groups") or 0) >= 3:      # CPCV: the parent and every candidate over the whole OOS
            for v in ["P"] + self.selection(s):
                s["todo"] += [[v, sym, tf, "oos"] for sym, tf in self.vtracks(s, v)]
        s["stage"] = "oos"
        return f"evolver: {s['id']} neighbours ok; out of sample queued ({len(self.fold_periods(s))} folds)"

    @staticmethod
    def fold_periods(s: dict) -> list[str]:
        return [f"f{i}" for i in range(1, len(s["window"]["folds"]) + 1)]

    def _after_oos(self, st, s) -> str:
        """decide.evolver_oos on the pooled OOS trades, with the folds' own results (each fold: the gate's `oos`
        step on that fold alone; every fold is a row in the registry)."""
        from ..evidence.gates import Ctx
        from ..evidence.methods import METHODS
        fin = s["variants"][s["finalist"]]
        g = self.g("decide.evolver_oos")
        oos_p = next((dict(p) for m, p in g.steps if m == "oos"), None)
        new, old, fold_ok = [], [], []
        at = self.now.isoformat(timespec="seconds")
        for i, per in enumerate(self.fold_periods(s), 1):
            fn, fo = self.trades(s, s["finalist"], per), self.trades(s, "P", per)
            new, old = new + fn, old + fo
            a, d = pooled(fn), difference(fn, fo)
            step = METHODS["oos"](Sample.trades(fn, base=Sample.trades(fo)), oos_p, Ctx(num={})) if oos_p else None
            fold_ok.append(bool(step and step.ok))
            self.store.record({"at": at, "family": s["family"], "search": s["id"], "parent": s["parent"],
                               "role": "oos_fold", "fold": i, "changes": fin["changes"],
                               "window": {**s["window"], "fold": s["window"]["folds"][i - 1]}, "n": a["n"], "e": a["e"],
                               "dd": a["dd"], "d": d["d"], "se": d["se"], "p": d["p"], "ok": fold_ok[-1],
                               "why": step.why if step else "no oos step"})
        new, old = sorted(new), sorted(old)
        a, b, d = pooled(new), pooled(old), difference(new, old)
        ranks = self.rank_agreement(s)
        s["oos"] = {"n": a["n"], "n_parent": b["n"], "e_new": a["e"], "e_parent": b["e"], "dd_new": a["dd"],
                    "dd_parent": b["dd"], "d": d["d"], "p": d["p"], "folds": fold_ok, "spearman": ranks}
        self.store.record({"at": at, "family": s["family"], "search": s["id"],
                           "parent": s["parent"], "role": "oos", "changes": fin["changes"], "window": s["window"],
                           "n": a["n"], "e": a["e"], "dd": a["dd"], "d": d["d"], "se": d["se"], "p": d["p"],
                           "folds": fold_ok, "spearman": ranks})
        ver = self.g("decide.evolver_oos").test(Sample.trades(new, base=Sample.trades(old)), family=s["family"],
                                                subject=f"{s['id']}:{s['finalist']}", folds=fold_ok)
        if not ver:
            marks = "".join("+" if x else "-" for x in fold_ok)
            return self._done(st, s["family"], s["key"], "refused", f"out of sample: {V.label(fin['changes'])}: "
                              + ver.why + f" (folds {marks})", refuse=True, variant=s["parent"])
        why = self.cpcv_check(s)
        if why:
            return self._done(st, s["family"], s["key"], "refused", f"CPCV: {V.label(fin['changes'])}: {why}",
                              refuse=True, variant=s["parent"])
        return self.deploy(st, s)

    def cpcv_check(self, s: dict) -> str | None:
        """CPCV of the search's selection over the whole window (cpcv.py): None when it passes or is off, else why."""
        c = self.cpcv_cfg
        n = int(c.get("groups") or 0)
        if n < 3:
            return None
        k = int(c.get("test_groups") or 2)
        need = float(c.get("min_share") or 0.6)
        w = s["window"]
        cands = {v: self.spans(s, v, ["is", "oos"]) for v in self.selection(s)}
        res = cpcv(self.spans(s, "P", ["is", "oos"]), cands, w["start"], w["end"], n, k,
                   float(self.val.get("embargo_days") or 0))
        ok = res["share"] is not None and res["share"] >= need
        s["cpcv"] = {**res, "ok": ok}
        self.store.record({"at": self.now.isoformat(timespec="seconds"), "family": s["family"], "search": s["id"],
                           "parent": s["parent"], "role": "cpcv", "changes": s["variants"][s["finalist"]]["changes"],
                           "window": w, "paths": res["paths"], "beat": res["beat"], "share": res["share"],
                           "d": res["mean_d"], "picks": res["picks"], "min": need, "ok": ok})
        if ok:
            return None
        share = "?" if res["share"] is None else f"{res['beat']} of {res['paths']} paths"
        return (f"the selection beats the parent on {share} (< {need:.0%}; N {n}, K {k}, mean d "
                f"{_r(res['mean_d'], 3)}R)")

    def rank_agreement(self, s: dict) -> float | None:
        """Spearman of in-sample vs pooled out-of-sample E over the parent, the finalist and its neighbours (the
        variants that have both): does the search's in-sample ranking hold out of sample? A report line (A-27),
        not a gate: 3-5 points are a hint, the gate is decide.evolver_oos."""
        ins, outs = [], []
        for vid in ["P", s.get("finalist")] + [v for v, x in s["variants"].items() if x["role"] == "neighbour"]:
            if not vid or s["variants"].get(vid, {}).get("invalid"):
                continue
            e_is = s["parent_is"]["e"] if vid == "P" else s["variants"][vid].get("e")
            oos = [t for per in self.fold_periods(s) for t in self.trades(s, vid, per)]
            e_oos = pooled(oos)["e"] if oos else None
            if e_is is not None and e_oos is not None:
                ins.append(e_is)
                outs.append(e_oos)
        return spearman(ins, outs)

    # ---------------- deploy ----------------
    def deploy(self, st, s) -> str:
        if s.get("specialize"):
            return self.deploy_adjusted(st, s)
        fam = s["family"]
        entry = self.portfolio().get(fam) or {}
        vs = self.versions(fam)
        lim = self.limit(fam, entry, vs)
        if lim:
            return self._done(st, fam, s["key"], "refused", f"passed, but {lim[1]}", refuse=True, variant=s["parent"])
        from .deploy import write_version
        fin = s["variants"][s["finalist"]]
        try:
            path = write_version(self.root, s, fin, max(vs) + 1, self.now)
        except ValueError as e:
            return self._done(st, fam, s["key"], "refused", f"the new file isn't valid: {e}"[:300], refuse=True,
                              variant=s["parent"])
        name = f"{fam}@v{max(vs) + 1}"
        self.store.event("NEW", fam, self.now, variant=name, parent=s["parent"], search=s["id"],
                         change=V.label(fin["changes"]), findings=[fin.get("id")],
                         why=f"IS d {_r(fin['d'])}R p={fin['p']:.2g}; OOS E {_r(s['oos']['e_parent'])}→{_r(s['oos']['e_new'])}"
                             f" n={s['oos']['n']}", path=path)
        return self._done(st, fam, s["key"], "new", f"{name}: {V.label(fin['changes'])}")


    def deploy_adjusted(self, st, s) -> str:
        """A specialize search passed: a new adjusted family <family>_<symbol> (v1, origin specialize), its line in
        control/portfolio.yaml. The limits are checked again first."""
        fam, sym = s["family"], s["specialize"]
        sp = self.cfg.get("specialize") or {}
        if self.specialized_last_week() >= int(sp.get("max_new_per_week") or 1) or \
                len(self.adjusted_of(fam)) >= int(sp.get("max_adjusted_per_general") or 5):
            return self._done(st, fam, s["key"], "refused", "passed, but the specialize limits are reached",
                              refuse=True, variant=s["parent"])
        from .deploy import write_adjusted
        fin = s["variants"][s["finalist"]]
        try:
            path, new = write_adjusted(self.root, s, fin, self.now)
        except ValueError as e:
            return self._done(st, fam, s["key"], "refused", f"the adjusted file isn't valid: {e}"[:300], refuse=True,
                              variant=s["parent"])
        pf.add_family(self.root, new, f"adjusted from {s['parent']} for {sym} by the evolver (T-14)")
        self.store.event("NEW", new, self.now, variant=f"{new}@v1", parent=s["parent"], search=s["id"],
                         origin="specialize", symbol=sym, change=V.label(fin["changes"]), findings=[fin.get("id")],
                         why=f"tuned on {sym}: IS d {_r(fin['d'])}R p={fin['p']:.2g}; OOS E "
                             f"{_r(s['oos']['e_parent'])}→{_r(s['oos']['e_new'])} n={s['oos']['n']}", path=path)
        return self._done(st, fam, s["key"], "new", f"{new}@v1 for {sym}: {V.label(fin['changes'])}")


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
    io, ie, ir = f.index("open"), f.index("exit"), f.index("r")
    A, B = datetime.fromisoformat(a), datetime.fromisoformat(b)
    cs, ce = datetime.fromisoformat(cell["start"]), datetime.fromisoformat(cell["end"])
    if not (cs <= A and B <= ce):
        return None
    rows = cell.get("trade_log") or []
    for t in rows:
        o, x = datetime.fromisoformat(t[io]), datetime.fromisoformat(t[ie])
        if A > cs and (o < A <= x or A - timedelta(days=1) <= o < A + timedelta(days=1)):
            return None
        if B < ce and o < B < x:
            return None
    trades = [[t[ie], t[ir], t[io]] for t in rows if A <= datetime.fromisoformat(t[io]) < B]
    return {"trades": trades, "n": len(trades), "data_warning": cell.get("data_warning"), "from_cell": True}
