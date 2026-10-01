"""The evolver's search: one family, one parent, one history window, one backtest per step (docs/EVOLUTION.md §4).

    window   the last `validation.history_months` before the holdout (never the 6 sealed months):
             in-sample (IS) = the first 70%, out-of-sample (OOS) = the most recent 30%
    parent   the family's champion, backtested on IS over every active track, pooled
             → the gate decide.evolver_parent (≥ 100 trades; control/evidence.yaml, docs/EVIDENCE.md)
    screen   with enough candidates, successive halving (screen.evolver): every candidate on the first part of
             IS, the best 1/eta go on to the full IS; the rest count as tests that can't be findings
    candidates  every single change inside `evolution` (an optional filter on, a tune param ±1 step) on IS;
             each is a variant tried: a trial in the evidence ledger (pool evolver:<family>) and a row in the
             registry. A finding passes decide.evolver_finding: d ≥ min_effect_r vs the parent on the same
             days, ≥ min_trade_ratio of its trades, and online FDR (LORD++) over every variant ever tried
    combo    the best two findings together (when max_changes_per_version allows 2), also a variant tried
    neighbours  decide.evolver_neighbours: a tuned value's neighbours (±1 step) must be positive too
    OOS      decide.evolver_oos: parent vs the one finalist, E better by min_e_improvement, enough trades,
             drawdown at most max_dd_worsening worse
    deploy   strategies/<family>/v<N+1>.tsf.yaml (origin: lab, lineage), `tradelab validate`, CHANGELOG.md

A search is refused at the first rule it fails, with the reason in events.jsonl. The limits (cap, active,
cooldown, per day) are checked when a search starts and again before a file is written.
"""
from __future__ import annotations

import json
import logging
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path

import yaml

from ..backtest.engine import COSTS_V
from ..research.backfill import HOLDOUT_MONTHS, add_months, month_start
from ..strategy.spec import SpecError, load, tracks
from ..symbols import active_symbols, is_active
from ..evidence import EVIDENCE_V, Ledger, Sample, gate
from ..evidence.methods.basic import keep_count
from . import portfolio as pf
from . import variants as V
from .stats import difference, pooled
from .store import Store

log = logging.getLogger("tradelab.evolver")
UTC = timezone.utc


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
        """IS and OOS inside the last history_months before the holdout (at least the 6 sealed months)."""
        end = add_months(month_start(self.now), -max(int(self.val.get("holdout_months") or 0), HOLDOUT_MONTHS))
        start = add_months(end, -int(self.val.get("history_months") or 12))
        oos = end - (end - start) * float(self.val.get("oos_fraction") or 0.3)
        oos = oos.replace(hour=0, minute=0, second=0, microsecond=0)
        return {"start": start.isoformat(), "oos": oos.isoformat(), "end": end.isoformat()}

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

    def start(self, st: dict) -> str | None:
        win = self.window()
        port = self.portfolio()
        todo = []
        for fam, entry in port.items():
            entry = entry or {}
            vs = self.versions(fam)
            parent = self.champion(entry, self.active(entry, vs))
            if parent is None:
                continue
            doc = _yaml(vs[parent])
            if not V.candidates(doc):
                continue                                    # frozen: nothing the evolver may change
            key = f"{fam}@v{parent}|{win['start'][:10]}|costs_v{COSTS_V}|ev{EVIDENCE_V}"   # new costs or rules: search again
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
        return None

    def _done(self, st: dict, fam: str, key: str, outcome: str, why: str, refuse: bool = False, **kw) -> str:
        s = st.get("search") or {}
        dur = round(time.time() - s["t0"], 1) if s.get("family") == fam and s.get("t0") else 0.0
        st.setdefault("done", {})[fam] = {"key": key, "at": self.now.isoformat(timespec="seconds"), "outcome": outcome,
                                          "why": why, "search": s.get("id"), "duration_s": dur,
                                          "backtest_s": round(s.get("cpu_s", 0.0), 1), "backtests": s.get("units", 0)}
        if refuse:
            self.store.event("REFUSED", fam, self.now, search=s.get("id"), why=why, **kw)
        if s.get("family") == fam:
            st["search"] = None
        return f"evolver: {fam} {outcome}: {why}"

    def backfill_gate(self, fam: str, parent: int, trs, win: dict) -> str | None:
        """The evidence rule on the parent's backfill trades inside IS, before any backtest runs. None when it
        passes or the backfill doesn't cover IS on every track (the search then checks its own parent run)."""
        base = self.data / "research" / "backfill" / fam / f"v{parent}"
        out = []
        for s, tf in trs:
            try:
                doc = json.loads((base / f"{s}_{tf}_1Y.json").read_text(encoding="utf-8"))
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

    def run_backtest(self, doc, symbol, tf, start, end):
        if self._backtest is None:
            from ..backtest.run import backtest
            self._backtest = backtest
        if self.cache is None and self._backtest.__module__ == "tradelab.backtest.run":
            from ..backtest.run import default_cache
            self.cache = default_cache(self.root, self.data)
        return self._backtest(doc, symbol, tf, start, end, cache=self.cache)

    def unit(self, s: dict, vid: str, sym: str, tf: str, period: str) -> None:
        w = s["window"]
        a, b = {"is": (w["start"], w["oos"]), "oos": (w["oos"], w["end"]),
                "short": (w["start"], s.get("short_end") or w["oos"])}[period]
        doc = V.apply(self.parent_doc(s), s["variants"][vid]["changes"])
        key = V.fingerprint([doc, sym, tf, a, b, COSTS_V])           # a new cost model never reuses old results
        res = self.store.run(key)
        if res is None:
            t = time.time()
            out = self.run_backtest(doc, sym, tf, datetime.fromisoformat(a), datetime.fromisoformat(b))
            s["cpu_s"] = s.get("cpu_s", 0.0) + time.time() - t
            f = out.get("trade_fields") or ["open", "exit", "side", "r"]
            ie, ir = f.index("exit"), f.index("r")
            res = {"trades": [[row[ie], row[ir]] for row in out.get("trade_log") or []], "n": out.get("trades"),
                   "data_warning": out.get("data_warning")}
            self.store.keep_run(key, res)
        s["results"][f"{vid}|{sym}|{tf}|{period}"] = key
        s["units"] += 1

    def trades(self, s: dict, vid: str, period: str) -> list[tuple[str, float]]:
        out = []
        for sym, tf in s["tracks"]:
            key = s["results"].get(f"{vid}|{sym}|{tf}|{period}")
            res = self.store.run(key) if key else None
            out += [(t, float(r)) for t, r in (res or {}).get("trades") or []]
        return sorted(out)

    # ---------------- the stages ----------------
    def advance(self, st: dict) -> str:
        s = st["search"]
        fam = s["family"]
        if s.get("costs_v") != COSTS_V:                         # the cost model changed mid-search: never mix
            st["search"] = None
            return f"evolver: {s['id']} {s['parent']} dropped (cost model changed); it starts again"
        if s["todo"]:
            vid, sym, tf, period = s["todo"][0]
            try:
                self.unit(s, vid, sym, tf, period)
            except SpecError as e:
                if vid == "P":
                    return self._done(st, fam, s["key"], "error", f"the parent doesn't run: {e}", refuse=True)
                s["variants"][vid]["invalid"] = str(e)
                s["todo"] = [x for x in s["todo"] if x[0] != vid]
                return f"evolver: {s['id']} variant {vid} skipped: {e}"
            except Exception as e:                            # no bars, a broken cache: try again next window
                log.exception("evolver backtest")
                return self._done(st, fam, s["key"], "error", f"{type(e).__name__}: {e}"[:200], refuse=True)
            s["todo"].pop(0)
            left = len(s["todo"])
            return f"evolver: {s['id']} {s['parent']} {s['stage']} {vid} {sym}@{tf} {period} ({left} left in stage)"
        return getattr(self, f"_after_{s['stage']}")(st, s)

    def _add(self, s: dict, vid: str, changes: list[dict], role: str, period: str = "is") -> None:
        s["variants"][vid] = {"changes": changes, "role": role}
        s["todo"] += [[vid, sym, tf, period] for sym, tf in s["tracks"]]

    def _after_parent(self, st, s) -> str:
        par = self.trades(s, "P", "is")
        p = pooled(par)
        s["parent_is"] = {k: p[k] for k in ("n", "e", "pf", "half", "dd")}
        if not self.g("decide.evolver_parent").test(Sample.trades(par), family=s["family"], subject=s["parent"],
                                                    record=False):
            return self._done(st, s["family"], s["key"], "refused", self._evidence_why(p, "IS"), refuse=True,
                              variant=s["parent"])
        doc = self.parent_doc(s)
        cands = V.candidates(doc)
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
            s["todo"] += [[vid, sym, tf, "is"] for sym, tf in s["tracks"]]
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
            k = 1 if self._order(doc, name, c["to"]) > self._order(doc, name, c["from"]) else -1
            far = V.neighbour(doc, name, c["to"], k)
            if far is not None:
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
        s["todo"] += [["P", sym, tf, "oos"] for sym, tf in s["tracks"]]
        s["todo"] += [[s["finalist"], sym, tf, "oos"] for sym, tf in s["tracks"]]
        s["stage"] = "oos"
        return f"evolver: {s['id']} neighbours ok; out-of-sample queued"

    def _after_oos(self, st, s) -> str:
        fin = s["variants"][s["finalist"]]
        new, old = self.trades(s, s["finalist"], "oos"), self.trades(s, "P", "oos")
        a, b, d = pooled(new), pooled(old), difference(new, old)
        s["oos"] = {"n": a["n"], "n_parent": b["n"], "e_new": a["e"], "e_parent": b["e"], "dd_new": a["dd"],
                    "dd_parent": b["dd"], "d": d["d"], "p": d["p"]}
        self.store.record({"at": self.now.isoformat(timespec="seconds"), "family": s["family"], "search": s["id"],
                           "parent": s["parent"], "role": "oos", "changes": fin["changes"], "window": s["window"],
                           "n": a["n"], "e": a["e"], "dd": a["dd"], "d": d["d"], "se": d["se"], "p": d["p"]})
        ver = self.g("decide.evolver_oos").test(Sample.trades(new, base=Sample.trades(old)), family=s["family"],
                                                subject=f"{s['id']}:{s['finalist']}")
        if not ver:
            return self._done(st, s["family"], s["key"], "refused", f"out of sample: {V.label(fin['changes'])}: "
                              + ver.why, refuse=True, variant=s["parent"])
        return self.deploy(st, s)

    # ---------------- deploy ----------------
    def deploy(self, st, s) -> str:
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
