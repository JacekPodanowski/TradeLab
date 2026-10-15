"""The climb (T-69, the owner's design of 2026-10-09; docs/EVOLUTION.md §4): evolve a strategy step by step from its
best version, on train, and check the steps once on the years it never saw.

    windows  train = the 10Y backfill's start up to `climb.check_months` (36) before the holdout (about 2016-04 to
             2022-12); check = those last 36 months (about 2023-01 to 2026-04); the 6-month holdout stays sealed.
             Fixed per chain (its `window`); the base's trades come from its 10Y backfill cell when it splits cleanly.
    the base each portfolio family's trading version (an enabled family's champion) or, under test, its best finished
             one by the 10Y swing score (the newest while its 10Y runs; `base_version`), when
             its backfill under the current costs earns it: 10Y total > 0 on >= 100 trades, or 3Y and 5Y totals both
             > 0 on >= 100 trades each. The 10Y-positive first, by 10Y total, then the others by 5Y total; one chain at
             a time; decide.climb_base (>= 100 trades on train). A chain runs once per base version and cost model.
    a round  variants of the current best on train: every tune param one step down and one up (in the role order
             stop, target, exit, filter, market, entry, time; a value that breaks a constraint isn't made), every
             optional filter switched on or off, and the widenings (`market`, T-121, `climb.widen`): each symbol
             group of config/symbol_groups.yaml not yet traded added whole (its symbols active, with bars over the
             whole train window), each neighbour timeframe added (variants.py); a widening also needs its added
             tracks' own train total > 0, so a group can't ride on the old symbols; and the invented filters
             (T-144, `climb.invent: [filters]`, under `objective: score`; evolver/features.py): before a round (not a
             half-step retry) the current best runs once more on train recording each trade's features (the round's
             features run), the proposer cuts them, and its best 3 cuts are tried as optional filters; every cut it
             made is a ledger trial; an invented filter must pass decide.climb_invented (a paired gain >= 1.5 se, not
             1.0), at most 2 a chain, one a feature. Better = decide.climb_better against the current best,
             by the swing score (T-120, `objective: score` in control/evolution.yaml; evolver/score.py): the paired
             gain at equal swing (both daily series scaled to a daily sd of 1) >= 1 standard error, better or equal in
             >= 60% of the train years, >= 100 trades, total > 0, R a trade after costs >= its round trip (`cost_r`);
             `objective: total` = the old rule (decide.climb_better_total: total R higher, R a trade not lower, the
             paired gain of total R >= 1 se, 60% of the years); a tuned value also needs its neighbours (the current value and one step
             further) positive (decide.climb_neighbours) and on a plateau (search.plateau_min). The better ones combine
             greedily, the biggest gain first (score: its z; total: its total): an addition stays only if the whole is
             still better than the round's start and raises its score (total: its total). The round's best is evolution e<k>; none better: one retry at half the step; still
             none, or `climb.max_evolutions` (10) reached: the chain ends.
    check    the base and every evolution on check, once, after the chain: the pick = the latest evolution that passes
             decide.climb_check (>= 100 trades; score: the score at least the base's and a total > 0; total: total and
             R a trade at least the base's). Check never chooses a step.
    noise    the pick against the climb on shuffled prices (T-82, tools audit A-27 part 3; `climb.noise_test`): null
             chains, the same climb from the same base on train, each on its own shuffled price path of the tracks'
             symbols (evolver/noise.py: month blocks permuted, each hour from another day of its block, no
             time-of-day drift), one path after another. The gain = (the evolution's train total - the base's) / the
             base's train trades: the pick's for the real chain, the last evolution's (0 if none) for a null. p =
             (1 + nulls at least as good) / (paths + 1) <= alpha (decide.climb_noise: 100 paths, 0.02, the owner's);
             it stops at the first null that makes the bar unreachable. Under `objective: score` the gain is the
             score's (the evolution's train score - the base's), for the chain and its nulls alike. The null chains invent
             filters exactly as the real one (their own features runs on their own path), so inventing only pays
             if it beats inventing on noise. Fails: no version, outcome `noise`. A null
             chain records nothing (no ledger trial, registry row, event or file) and its runs are deleted after it.
             `climb.noise_retest: [C-nnnn]` runs the test once for a chain that already made its version (its
             answer is a NOISE event, shown under the chain in results/EVOLUTIONS.md; nothing is changed).
    version  the pick as strategies/<family>/v<N+1>.tsf.yaml (lineage.origin: evolver, every change of the chain, the
             train and check numbers; deploy.write_evolved); the backfill, the placebo and stress jobs and the switch
             rule take it from there, as for any version. Every evolution is also written, for reading only, as
             results/evolutions/<family>_v<N>_e<k>.tsf.yaml (never loaded, backfilled or traded: those read strategies/).

Every variant tried is a trial in the evidence ledger (pool evolver:<family>) and a row in the registry; a finished
chain is a line in data/evolver/chains.jsonl, which report.py turns into results/EVOLUTIONS.md (each round's change,
the numbers before and after, and the round's MFE hints: the trades' own record of how far they went).
"""
from __future__ import annotations

import json
import os
import statistics
import time
from datetime import datetime

from ..backtest.engine import COSTS_V
from ..evidence import Sample
from ..research.backfill import HOLDOUT_MONTHS, PERIODS, add_months, month_start
from ..strategy import params as P
from ..strategy.spec import SpecError
from ..symbols import active_symbols, is_active
from . import features as F
from . import score as SC
from . import variants as V
from .noise import BLOCK_DAYS
from .search import Evolver, _yaml
from .stats import difference, plateau

CLIMB_V = 4                     # the climb's rules: a new value climbs every family again (3: invented filters, T-144;
                                # 4: a widening never adds the file's inactive symbols)
ORDER = ("stop", "target", "exit", "filter", "market", "entry", "time")
HISTORY_MONTHS, CHECK_MONTHS, MAX_EVOLUTIONS, MIN_TRADES = 120, 36, 10, 100
MAX_INVENTED_FILTERS = 2        # a chain's invented filters (the design's §5 guards)


def summ(trades: list[tuple[str, float]]) -> dict:
    n = len(trades)
    total = sum(r for _, r in trades)
    return {"n": n, "total": round(total, 4), "mean": round(total / n, 4) if n else None}


def _sc(a: dict, b: dict) -> str:
    """", score 1.23→1.56" from two summaries with scores (the NEW event names both rules' numbers, T-120)."""
    x, y = (a or {}).get("score"), (b or {}).get("score")
    return "" if x is None or y is None else f", score {x:.2f}→{y:.2f}"


def merge(changes: list[dict], c: dict) -> list[dict]:
    """The chain's changes from its base with one more step: a path appears once (from = the base's value)."""
    out = [dict(x) for x in changes]
    for x in out:
        if x["path"] == c["path"]:
            x["to"] = c["to"]
            if c.get("group"):                                  # a second group added: both named
                x["group"] = "+".join(dict.fromkeys(filter(None, [x.get("group"), c["group"]])))
            return [y for y in out if y["from"] != y["to"]]
    return out + [dict(c)]


def hints(rows: list[dict]) -> dict:
    """How far the trades went (the analyzer's MFE checks, on train): the losers that first reached +1R, the
    winners' median MFE, the share of target exits, and how far price ran on after a stop. The real backtest
    decides: these only say why a change may help."""
    losers = [t for t in rows if t["r"] is not None and float(t["r"]) < 0 and t.get("mfe_r") is not None]
    winners = [t for t in rows if t["r"] is not None and float(t["r"]) > 0 and t.get("mfe_r") is not None]
    stops = [t for t in rows if t.get("exit_reason") == "SL" and t.get("post_r") is not None]
    out = {"n": len(rows), "measured": len(losers) + len(winners)}
    if losers:
        out["losers_1r"] = round(sum(1 for t in losers if t["mfe_r"] >= 1.0) / len(losers), 3)
    if winners:
        out["winners_mfe"] = round(statistics.median(t["mfe_r"] for t in winners), 3)
    if rows:
        out["tp_share"] = round(sum(1 for t in rows if t.get("exit_reason") == "TP") / len(rows), 3)
    if stops:
        out["stops_back_1r"] = round(sum(1 for t in stops if t["post_r"] >= 1.0) / len(stops), 3)
    return out


def moves(doc: dict, half: bool = False, widen: list[dict] = (), invented: list[dict] = ()) -> list[dict]:
    """Every single step from `doc`: each tune param one step down and up (half the step: the retry), each
    optional filter switched on or off, each widening in `widen` (variants.widenings) and each invented filter in
    `invented` (features.change; none of these in a half-step retry: it would be the same test again)."""
    params = doc.get("params") or {}
    roles = P.roles(doc)
    out = []
    for name in V.tune(doc):
        if name not in params:
            continue
        cur = params[name]
        for k in (-1, 1):
            v = V.neighbour(doc, name, cur, k, half=half)
            if v is not None and v != cur and P.allowed(doc, {**params, name: v}):
                out.append((roles.get(name) or "entry", {"path": f"params.{name}", "from": cur, "to": v}))
    if not half:
        on = V.filters_on(doc)
        for f in (doc.get("evolution") or {}).get("optional_filters") or []:
            if isinstance(f, dict) and f.get("name"):
                was = "on" if f["name"] in on else "off"
                out.append(("filter", {"path": V.FILTER + f["name"], "from": was,
                                       "to": "off" if was == "on" else "on"}))
        out += [("market", c) for c in widen]
        out += [("filter", c) for c in invented]
    rank = {r: i for i, r in enumerate(ORDER)}
    return [c for _, c in sorted(out, key=lambda x: rank.get(x[0], len(ORDER)))]


class Climber(Evolver):
    def __init__(self, *a, **kw):
        super().__init__(*a, **kw)
        c = self.cfg.get("climb") or {}
        self.history_months = int(c.get("history_months") or HISTORY_MONTHS)
        self.check_months = int(c.get("check_months") or CHECK_MONTHS)
        self.max_evolutions = int(c.get("max_evolutions") or MAX_EVOLUTIONS)
        self.plateau_min = float((self.cfg.get("search") or {}).get("plateau_min", 0.7))
        self.noise_on = bool(c.get("noise_test", True))
        self.noise_block = int(c.get("noise_block_days") or BLOCK_DAYS)
        self.noise_retest = [str(x) for x in c.get("noise_retest") or []]
        self.widen_on = bool(c.get("widen", True))
        self.objective = "total" if str(self.cfg.get("objective") or "score") == "total" else "score"   # T-120
        inv = c.get("invent") or []
        self.invent = {str(x) for x in ([inv] if isinstance(inv, str) else inv)} & {"filters"} \
            if self.objective == "score" else set()            # T-144: stage 1, the filters (a score rule)

    # ---------------- the swing score (T-120) ----------------
    def score(self, s: dict, vid: str, period: str) -> float | None:
        """A variant's swing score on a period: its tracks' daily R over the window's weekdays (evolver/score.py)."""
        win = self.window_of(s, period)
        return SC.score(SC.daily_series(self.trades(s, vid, period), SC.weekdays(*win) if win else ()))

    @staticmethod
    def window_of(s: dict, period: str):
        """(start, end) of a chain's period, or None (then only the days with trades count)."""
        w = (s.get("window") or {}).get(period)
        return tuple(w) if w else None

    def summ(self, s: dict, vid: str, period: str) -> dict:
        """summ() of a variant's trades on a period, with its swing score."""
        sc = self.score(s, vid, period)
        return {**summ(self.trades(s, vid, period)), "score": None if sc is None else round(sc, 4)}

    def cost_r(self, s: dict, vid: str, period: str) -> float | None:
        """The round trip a trade in R over the variant's tracks (weighted by trades); None when no unit knows it."""
        n = c = 0.0
        for sym, tf in self.vtracks(s, vid):
            key = (s.get("results") or {}).get(f"{vid}|{sym}|{tf}|{period}")
            res = self.store.run(key) if key else None
            k = len((res or {}).get("trades") or [])
            if res and res.get("cost_r") is not None and k:
                n, c = n + k, c + k * float(res["cost_r"])
        return c / n if n else None

    # ---------------- what a chain is ----------------
    def valid(self, s: dict) -> bool:
        return super().valid(s) and s.get("climb") == CLIMB_V

    def chain_key(self, fam: str, v: int) -> str:
        return f"{fam}@v{v}|costs_v{COSTS_V}|climb{CLIMB_V}"

    def climb_window(self) -> dict:
        end = add_months(month_start(self.now), -max(int(self.val.get("holdout_months") or 0), HOLDOUT_MONTHS))
        check, start = add_months(end, -self.check_months), add_months(end, -self.history_months)
        return {"train": [start.isoformat(), check.isoformat()], "check": [check.isoformat(), end.isoformat()]}

    def cell_period(self) -> str | None:
        """The backfill period whose cell starts where train starts (120 months = 10Y): the base's trades."""
        p = f"{self.history_months // 12}Y"
        return p if self.history_months % 12 == 0 and p in PERIODS else None

    def backfill(self, fam: str, v: int, period: str, trs) -> tuple[int, float] | None:
        """(trades, total R) of a version's backfill cells of one period under the current costs, every track
        pooled; None until every track's cell is there."""
        n, r = 0, 0.0
        for sym, tf in trs:
            try:
                doc = json.loads((self.data / "research" / "backfill" / fam / f"v{v}" / f"{sym}_{tf}_{period}.json")
                                 .read_text(encoding="utf-8"))
            except (OSError, ValueError):
                return None
            if doc.get("costs_v", 1) != COSTS_V:
                return None
            n += int(doc.get("trades") or 0)
            r += float(doc.get("r") or 0.0)
        return n, r

    def base_version(self, fam: str, entry: dict, vs) -> int | None:
        """An enabled family's champion (what trades); under test, the version not pruned with the best 10Y swing score
        (the 10Y total where a cell has no daily trade log) among those whose 10Y backfill is finished on >= 100
        trades, or the newest while its own 10Y is still running (Inventor, 2026-10-15: the newest alone climbed
        keltner_breakout@v7 and golden_master@v8, both below their parents)."""
        if entry.get("enabled", True) is not False:
            return self.champion(entry, self.active(entry, vs))
        act = self.active({**entry, "enabled": True}, vs)
        if not act:
            return None
        newest = max(act)
        best, key = newest, None
        for v in act:
            try:
                trs = self.tracks(_yaml(vs[v]))
            except (OSError, ValueError, SpecError):
                continue
            ten = self.backfill(fam, v, "10Y", trs) if trs else None
            if ten is None or ten[0] < MIN_TRADES:
                if v == newest and ten is None:
                    return newest                                     # its 10Y still runs: wait for it
                continue
            k = (self._score10(fam, v), ten[1])
            if key is None or k > key:
                best, key = v, k
        return best

    def _score10(self, fam: str, v: int) -> float:
        """A version's 10Y swing score over its tracks (evolver/score.py), -inf without daily trade logs."""
        from ..research.candidates import version_period
        per = version_period(self.data, fam, v, "10Y")
        sc = SC.score(per["series"]) if per and per.get("series") else None
        return float("-inf") if sc is None else sc

    def queue(self, st: dict) -> list[dict]:
        """The families a chain may start from now, in order: 10Y-positive by 10Y total, then 3Y and 5Y-positive by
        5Y total."""
        out = []
        for fam, entry in self.portfolio().items():
            entry = entry or {}
            vs = self.versions(fam)
            v = self.base_version(fam, entry, vs)
            if v is None:
                continue
            doc = _yaml(vs[v])
            key = self.chain_key(fam, v)
            if ((st.get("done") or {}).get(fam) or {}).get("key") == key or not self.moves(doc):
                continue                                            # done for this version, or frozen
            trs = self.tracks(doc)
            if not trs:
                continue
            ten, three, five = (self.backfill(fam, v, p, trs) for p in ("10Y", "3Y", "5Y"))
            if ten and ten[0] >= MIN_TRADES and ten[1] > 0:
                rank, why = (0, -ten[1]), f"10Y {ten[1]:+.1f}R on {ten[0]}"
            elif three and five and min(three[0], five[0]) >= MIN_TRADES and three[1] > 0 and five[1] > 0:
                rank, why = (1, -five[1]), f"3Y {three[1]:+.1f}R on {three[0]}, 5Y {five[1]:+.1f}R on {five[0]}"
            else:
                continue
            out.append({"rank": rank, "family": fam, "version": v, "entry": entry, "versions": vs, "doc": doc,
                        "tracks": trs, "key": key, "why": why})
        return sorted(out, key=lambda x: (x["rank"], x["family"]))

    def upcoming(self, n: int = 4) -> list[str]:
        """What the evolver does next, read only (the panel's core columns)."""
        st = self.store.state()
        out = []
        cur = st.get("search")
        if cur and cur.get("noise"):
            nt = (st.get("parked") or {}).get("noise_test") or {}
            out.append(f"noise test {cur.get('parent')}: path {cur['noise']['seed']} of {nt.get('paths', '?')}, "
                       f"{cur.get('stage')}, {len(cur.get('todo') or [])} backtests left")
        elif cur:
            out.append(f"climb {cur.get('parent')}: {cur.get('stage')} (e{cur.get('k', 0)}), "
                       f"{len(cur.get('todo') or [])} backtests left")
        out += [f"climb {q['family']}@v{q['version']}" for q in self.queue(st)
                if not cur or q["family"] != cur.get("family")]
        return out[:n]

    def moves(self, doc: dict, half: bool = False, s: dict | None = None, invented: list[dict] = ()) -> list[dict]:
        """climb.moves, with the widenings when a chain's train window is known (`s`) and the round's invented
        filters."""
        widen = []
        if s is not None and not half and self.widen_on:
            a, b = (datetime.fromisoformat(x).timestamp() for x in s["window"]["train"])
            act = active_symbols(self.root)
            widen = V.widenings(doc, V.symbol_groups(self.root),
                                lambda sym: is_active(sym, act) and V.covers(self.coverage(sym), a, b))
        return moves(doc, half, widen, invented)

    def coverage(self, symbol: str) -> list[list[float]]:
        """The symbol's M1 bar coverage (coverage.json of the bar cache: the backtest's own cache, else the one
        folder under data/bars, or $BROKER's); [] without bars."""
        if hasattr(self.cache, "coverage"):
            return self.cache.coverage(symbol)
        name = os.environ.get("BROKER", "").strip()
        for p in ([self.data / "bars" / name] if name else sorted((self.data / "bars").glob("*"))):
            try:
                return json.loads((p / symbol / "M1" / "coverage.json").read_text(encoding="utf-8"))
            except (OSError, ValueError):
                continue
        return []

    def added(self, s: dict, vid: str, base: str) -> list[list[str]]:
        """The tracks `vid` trades that `base` doesn't (a widening's)."""
        old = {tuple(t) for t in self.vtracks(s, base)}
        return [t for t in self.vtracks(s, vid) if tuple(t) not in old]

    def doc_of(self, s: dict, vid: str) -> dict:
        return V.apply(self.parent_doc(s), s["variants"][vid]["changes"])

    def _queue(self, s: dict, vid: str, period: str) -> None:
        s["todo"] += [[vid, sym, tf, period] for sym, tf in self.vtracks(s, vid)]

    # ---------------- the stages ----------------
    def start(self, st: dict) -> str | None:
        msg = self._retest(st)
        if msg:
            return msg
        win = self.climb_window()
        for q in self.queue(st):
            fam, v = q["family"], q["version"]
            lim = self.limit(fam, q["entry"], q["versions"])
            if lim and lim[0] == "wait":
                continue
            if lim:
                self.store.event("NEEDS_REVIEW", fam, self.now, variant=f"{fam}@v{v}", why=lim[1])
                return self._done(st, fam, q["key"], "needs_review", lim[1])
            st["seq"] = int(st.get("seq") or 0) + 1
            st["search"] = {"id": f"C-{st['seq']:04d}", "family": fam, "parent": f"{fam}@v{v}",
                            "path": q["versions"][v].relative_to(self.root).as_posix(), "key": q["key"], "window": win,
                            "tracks": q["tracks"], "started_at": self.now.isoformat(timespec="seconds"), "t0": time.time(),
                            "cpu_s": 0.0, "costs_v": COSTS_V, "climb": CLIMB_V, "qualified": q["why"], "stage": "base",
                            "variants": {"P": {"changes": [], "role": "base"}}, "todo": [], "results": {}, "units": 0,
                            "best": "P", "k": 0, "round": 0, "half": False, "rounds": [], "evolutions": []}
            self._queue(st["search"], "P", "train")
            self.store.event("SEARCH", fam, self.now, variant=f"{fam}@v{v}", search=st["search"]["id"],
                             why=f"climb ({q['why']}): train {win['train'][0][:10]}..{win['train'][1][:10]}, "
                                 f"check ..{win['check'][1][:10]}, {len(q['tracks'])} tracks")
            return f"evolver: climb {st['search']['id']} {fam}@v{v} started ({q['why']})"
        return None

    def _after_base(self, st: dict, s: dict) -> str:
        par = self.trades(s, "P", "train")
        s["base_train"] = self.summ(s, "P", "train")
        ver = self.g("decide.climb_base").test(Sample.trades(par), family=s["family"], subject=s["parent"], record=False)
        if not ver:
            return self._finish(st, s, "refused", f"the base on train: {ver.why}")
        return self._round(st, s)

    def _round(self, st: dict, s: dict) -> str:
        s["round"] += 1
        r = s["round"]
        s["rounds"].append({"round": r, "k": s["k"] + 1, "half": s["half"], "from": s["best"],
                            "before": self.summ(s, s["best"], "train"),
                            "hints": hints(self.rows(s, s["best"], "train"))})
        if self.inventing(s):                                   # T-144: first the features run of the current best
            fid = f"R{r}F"
            s["variants"][fid] = {"changes": [dict(c) for c in s["variants"][s["best"]]["changes"]],
                                  "role": "features", "features": True, "round": r}
            self._queue(s, fid, "train")
            s["stage"] = "features"
            return f"evolver: {s['id']} {s['parent']} round {r}: measuring the features of e{s['k']} for invented filters"
        return self._variants(st, s, [])

    def inventing(self, s: dict) -> bool:
        """Invented filters this round: switched on, not a half-step retry, under the chain's limit, a feature left."""
        if "filters" not in self.invent or s["half"]:
            return False
        ch = s["variants"][s["best"]]["changes"]
        if sum(1 for c in ch if c.get("invented") and c["to"] == "on") >= MAX_INVENTED_FILTERS:
            return False
        return bool(set(F.FEATURES) - F.taken(self.doc_of(s, s["best"])))

    def _after_features(self, st: dict, s: dict) -> str:
        """The proposer on the features run's trades: its best cuts become this round's invented filters; every
        cut it made is a ledger trial (a null chain records nothing)."""
        r = s["round"]
        fid = f"R{r}F"
        rows = self.rows(s, fid, "train")
        win = self.window_of(s, "train")
        days = SC.weekdays(*win) if win else sorted({SC.day_of(t["exit"]) for t in rows})
        pick, cuts = F.propose(rows, days, skip=F.taken(self.doc_of(s, s["best"])))
        s["rounds"][-1]["invented"] = {"measured": sum(1 for t in rows if t.get("ctx") is not None),
                                       "cuts": len(cuts), "tried": [F.label(x) for x in pick]}
        if not s.get("noise"):
            for c in cuts:                                      # every cut made counts, not only the ones tried
                self.ledger.trial(f"evolver:{s['family']}", f"{s['id']}:{fid}:{F.name_of(c)}@{c['cut']:g}", c["p"],
                                  discovery=False, n=c["kept"], effect_r=c["d"], role="invented")
        return self._variants(st, s, [F.change(x) for x in pick])

    def _variants(self, st: dict, s: dict, invented: list[dict]) -> str:
        best = s["variants"][s["best"]]
        doc = self.doc_of(s, s["best"])
        r = s["round"]
        made = []
        for i, c in enumerate(self.moves(doc, s["half"], s, invented), 1):
            vid = f"R{r}V{i}"
            s["variants"][vid] = {"changes": merge(best["changes"], c), "role": "variant", "step": c, "round": r}
            self._queue(s, vid, "train")
            made.append(vid)
        s["rounds"][-1]["tried"] = len(made)
        if not made:
            return self._to_check(st, s, "nothing left to change")
        s["stage"] = "variants"
        return (f"evolver: {s['id']} {s['parent']} round {r}{' (half steps)' if s['half'] else ''}: "
                f"{len(made)} variants of e{s['k']}")

    def _measure(self, s: dict, vid: str, base: str, role: str, gate_name: str = "decide.climb_better",
                 period: str = "train") -> bool:
        """One variant against `base` on a period: the gate, a registry row and (train) a trial in the ledger; the
        numbers go on the variant (train) or under its `check`."""
        v = s["variants"][vid]
        if v.get("invalid"):
            v.update(ok=False, why=f"doesn't run: {v['invalid']}"[:200])
            return False
        mine, old = self.trades(s, vid, period), self.trades(s, base, period)
        if gate_name == "decide.climb_better" and self.objective == "total":
            gate_name = "decide.climb_better_total"             # the way back (control/evolution.yaml objective)
        elif gate_name == "decide.climb_better" and (v.get("step") or {}).get("invented"):
            gate_name = "decide.climb_invented"                 # T-144: more freedom, a stricter bar (1.5 se)
        ver = self.g(gate_name).test(Sample.trades(mine, base=Sample.trades(old)), family=s["family"],
                                     subject=f"{s['id']}:{vid}", record=False, objective=self.objective,
                                     window=self.window_of(s, period), cost_r=self.cost_r(s, vid, period))
        num = getattr(ver, "num", None) or {}
        sc = {k: round(num[k], 4) for k in ("score", "score_base", "z") if isinstance(num.get(k), (int, float))}
        q, d = summ(mine), difference(mine, old)
        ok, why = bool(ver), ver.why
        new = self.added(s, vid, base) if period == "train" else []
        if new:                                                 # a widening: the added tracks must earn on their own
            own = summ(self.trades(s, vid, period, new))
            if ok and own["total"] <= 0:
                ok, why = False, (f"the added tracks lose on their own: {own['total']:+.2f}R on {own['n']} trades "
                                  f"({len(new)} tracks)")
        if s.get("noise"):                                      # a null chain: measured, never recorded
            v.update(n=q["n"], total=q["total"], mean=q["mean"], d=d["d"], se=d["se"], p=d["p"], ok=ok, why=why, **sc)
            return ok
        row = self.store.record({"at": self.now.isoformat(timespec="seconds"), "family": s["family"], "search": s["id"],
                                 "parent": s["parent"], "role": role, "round": v.get("round"), "period": period,
                                 "changes": v["changes"], "step": v.get("step"), "against": base, **q,
                                 "d": d["d"], "se": d["se"], "p": d["p"], "ok": ok, "why": why, **sc,
                                 "ledger": period == "train", **({"added": len(new)} if new else {})})
        if period == "train":                                   # every variant tried counts (check picks, not tries)
            self.ledger.trial(f"evolver:{s['family']}", f"{s['id']}:{vid}", d["p"], discovery=False, n=q["n"],
                              effect_r=d["d"], role=role, registry=row["id"])
        if period == "train":
            v.update(n=q["n"], total=q["total"], mean=q["mean"], d=d["d"], se=d["se"], p=d["p"], ok=ok, why=why, **sc)
        else:
            v[period] = {**q, "ok": ok, "why": why, **sc}
        return ok

    def _after_variants(self, st: dict, s: dict) -> str:
        r = s["round"]
        doc = self.doc_of(s, s["best"])
        better = [vid for vid, v in s["variants"].items() if v.get("round") == r and v["role"] == "variant"
                  and self._measure(s, vid, s["best"], "climb")]
        s["better"] = better
        for vid in better:                                      # a tuned value: its far neighbour too
            c = s["variants"][vid]["step"]
            if not c["path"].startswith("params."):
                continue
            name = c["path"].split(".", 1)[1]
            spec = V.tune(doc).get(name) or {}
            pos = (lambda x: list(spec["choices"]).index(x)) if "choices" in spec else (lambda x: x)
            k = 1 if pos(c["to"]) > pos(c["from"]) else -1
            far = V.neighbour(doc, name, c["to"], k, half=s["half"])
            params = {**(doc.get("params") or {}), name: far}
            if far is None or not P.allowed(doc, params):
                continue
            nid = f"R{r}N{vid.split('V')[-1]}"
            s["variants"][nid] = {"changes": merge(s["variants"][vid]["changes"], {**c, "from": c["to"], "to": far}),
                                  "role": "neighbour", "of": vid, "round": r}
            s["variants"][vid]["neighbour"] = nid
            self._queue(s, nid, "train")
        s["stage"] = "neighbours"
        if s["todo"]:
            return f"evolver: {s['id']} round {r}: {len(better)} better; their neighbours queued"
        return self._after_neighbours(st, s)

    def _after_neighbours(self, st: dict, s: dict) -> str:
        r = s["round"]
        cur = summ(self.trades(s, s["best"], "train"))["mean"]
        ok = []
        for vid in s.pop("better", []):
            v = s["variants"][vid]
            if v["step"]["path"].startswith("params."):
                nid = v.get("neighbour")
                far = None
                if nid:
                    nv = s["variants"][nid]
                    far = None if nv.get("invalid") else summ(self.trades(s, nid, "train"))["mean"]
                ns = [(V.label([v["step"]]) + " further", far)] if nid else []
                ver = self.g("decide.climb_neighbours").test(family=s["family"], subject=f"{s['id']}:{vid}",
                                                            tuned=True, neighbours=ns, parent_e=cur, record=False)
                score = plateau(v.get("mean"), [cur] + ([far] if nid else []))
                flat = score is not None and score >= self.plateau_min
                if not s.get("noise"):
                    self.store.record({"at": self.now.isoformat(timespec="seconds"), "family": s["family"],
                                       "search": s["id"], "parent": s["parent"], "role": "plateau", "round": r,
                                       "changes": v["changes"], "e": v.get("mean"), "neighbours_e": [cur, far],
                                       "score": score, "min": self.plateau_min, "ok": bool(ver) and flat})
                if not ver or not flat:
                    v.update(ok=False, why=(ver.why if not ver else "a spike, not a plateau: neighbours earn "
                                            + ("?" if score is None else f"{score:.0%}") + " of its R a trade"))
                    continue
            ok.append(vid)
        key = "z" if self.objective == "score" else "total"      # the biggest gain first (T-120: the score's z)
        ok.sort(key=lambda x: -(s["variants"][x].get(key) or 0.0))
        rd = s["rounds"][-1]
        rd["better"] = len(ok)
        if not ok:
            if not s["half"]:
                s["half"] = True
                rd["kept"] = False
                return self._round(st, s)
            rd["kept"] = False
            return self._to_check(st, s, "no step better on train, at full and half steps")
        s["combo"] = {"kept": [ok[0]], "queue": ok[1:], "cur": ok[0], "n": 0}
        return self._next_combo(st, s)

    def _next_combo(self, st: dict, s: dict) -> str:
        cb = s["combo"]
        while cb["queue"]:
            vid = cb["queue"].pop(0)
            step = s["variants"][vid]["step"]
            if any(s["variants"][k]["step"]["path"] == step["path"] for k in cb["kept"]):
                continue                                         # the same param the other way: never both
            cb["n"] += 1
            cid = f"R{s['round']}K{cb['n']}"
            s["variants"][cid] = {"changes": merge(s["variants"][cb["cur"]]["changes"], step), "role": "combo",
                                  "round": s["round"], "adds": vid}
            cb["trying"] = cid
            self._queue(s, cid, "train")
            s["stage"] = "combo"
            return f"evolver: {s['id']} round {s['round']}: combining {V.label([step])} with the best so far"
        return self._evolve(st, s)

    def _after_combo(self, st: dict, s: dict) -> str:
        cb = s["combo"]
        cid = cb.pop("trying")
        ok = self._measure(s, cid, s["best"], "combo")
        if self.objective == "score":                           # the whole must raise the score (T-120)
            now_, cur = self.score(s, cid, "train"), self.score(s, cb["cur"], "train")
            adds = ok and now_ is not None and (cur is None or now_ > cur)
        else:
            adds = ok and s["variants"][cid]["total"] > summ(self.trades(s, cb["cur"], "train"))["total"]
        if adds:
            cb["kept"].append(s["variants"][cid]["adds"])
            cb["cur"] = cid
        else:
            s["variants"][cid]["ok"] = False
        return self._next_combo(st, s)

    def _evolve(self, st: dict, s: dict) -> str:
        cb = s.pop("combo")
        vid = cb["cur"]
        s["k"] += 1
        k = s["k"]
        v = s["variants"][vid]
        v["evolution"] = k
        s["evolutions"].append(vid)
        rd = s["rounds"][-1]
        rd.update(kept=True, vid=vid, steps=[s["variants"][x]["step"] for x in cb["kept"]],
                  change=V.label([s["variants"][x]["step"] for x in cb["kept"]]),
                  after=self.summ(s, vid, "train"))
        rd["file"] = None
        if not s.get("noise"):
            try:
                from .deploy import write_evolution
                rd["file"] = write_evolution(self.root, s, vid, k, self.now)
            except (OSError, ValueError, SpecError) as e:          # a report file: never stops the chain
                rd["file_error"] = str(e)[:200]
        s["best"], s["half"] = vid, False
        if k >= self.max_evolutions:
            return self._to_check(st, s, f"{k} evolutions (climb.max_evolutions)")
        return self._round(st, s)

    def _to_check(self, st: dict, s: dict, why: str) -> str:
        s["ended"] = why
        if s.get("noise"):                                      # a null chain: train only, its gain is all it gives
            return self._null_done(st, s, why)
        if not s["evolutions"]:
            return self._finish(st, s, "nothing", f"no evolution: {why}")
        for vid in ["P"] + s["evolutions"]:
            self._queue(s, vid, "check")
        s["stage"] = "check"
        return f"evolver: {s['id']} {s['parent']}: {len(s['evolutions'])} evolutions ({why}); check queued"

    def _after_check(self, st: dict, s: dict) -> str:
        s["checks"] = {"P": self.summ(s, "P", "check")}
        need = int(self.g("decide.climb_check").param("floor", "n", MIN_TRADES))
        pick, few = None, 0
        for vid in s["evolutions"]:
            ok = self._measure(s, vid, "P", "check", "decide.climb_check", period="check")
            s["checks"][vid] = s["variants"][vid]["check"]
            few += s["checks"][vid]["n"] < need
            if ok:
                pick = vid                                      # the latest one that holds
        if pick is None:
            if few == len(s["evolutions"]):
                return self._finish(st, s, "too_few", f"too few trades to check (each evolution under {need} on check)")
            return self._finish(st, s, "nothing", "no evolution holds on check: " + (
                "at least the base's score there, on a total above 0" if self.objective == "score"
                else "at least the base's total and R a trade there"))
        s["pick"] = pick
        return self._noise(st, s, pick) if self.noise_on else self._deploy(st, s, pick)

    def _deploy(self, st: dict, s: dict, pick: str) -> str:
        fam = s["family"]
        vs = self.versions(fam)
        lim = self.limit(fam, self.portfolio().get(fam) or {}, vs)
        if lim:
            return self._finish(st, s, "refused", f"e{s['variants'][pick]['evolution']} holds, but {lim[1]}")
        from .deploy import write_evolved
        n = max(vs) + 1
        s["objective"] = self.objective                          # the rule the version's lineage names (T-120)
        try:
            path = write_evolved(self.root, s, pick, n, self.now)
        except ValueError as e:
            return self._finish(st, s, "refused", f"the new file isn't valid: {e}"[:300])
        v = s["variants"][pick]
        name = f"{fam}@v{n}"
        self.store.event("NEW", fam, self.now, variant=name, parent=s["parent"], search=s["id"], origin="evolver",
                         change=V.label(v["changes"]), path=path,
                         why=f"e{v['evolution']} ({self.objective} rule): train {s['base_train']['total']:+.1f}→{summ(self.trades(s, pick, 'train'))['total']:+.1f}R"
                             f"{_sc(s['base_train'], self.summ(s, pick, 'train'))}; "
                             f"check {s['checks']['P']['total']:+.1f}→{s['checks'][pick]['total']:+.1f}R"
                             f"{_sc(s['checks']['P'], s['checks'][pick])} on {s['checks'][pick]['n']}")
        return self._finish(st, s, "new", f"{name}: {V.label(v['changes'])}", version=name)

    def _finish(self, st: dict, s: dict, outcome: str, why: str, version: str | None = None) -> str:
        """The chain's line in data/evolver/chains.jsonl (results/EVOLUTIONS.md), then done for this base."""
        if s.get("noise"):                                      # a null chain's base refused: it found nothing
            return self._null_done(st, s, why)
        if s.get("retest"):
            return self._retest_done(st, s, False, why)
        evo = []
        for vid in s.get("evolutions") or []:
            v = s["variants"][vid]
            rd = next((x for x in s["rounds"] if x.get("vid") == vid), {})
            evo.append({"k": v["evolution"], "variant": vid, "changes": v["changes"], "label": V.label(v["changes"]),
                        "train": self.summ(s, vid, "train"), "check": (s.get("checks") or {}).get(vid),
                        "file": rd.get("file")})
        self.store.chain({"id": s["id"], "at": self.now.isoformat(timespec="seconds"), "family": s["family"],
                          "base": s["parent"], "qualified": s.get("qualified"), "window": s["window"],
                          "outcome": outcome, "why": why, "version": version, "ended": s.get("ended"),
                          "base_train": s.get("base_train"), "base_check": (s.get("checks") or {}).get("P"),
                          "rounds": s["rounds"], "evolutions": evo, "pick": s.get("pick"), "noise": s.get("noise_test"),
                          "backtests": s.get("units", 0), "from_cells": s.get("reused", 0),
                          "hours": round((time.time() - s.get("t0", time.time())) / 3600, 2)})
        return self._done(st, s["family"], s["key"], outcome, why, refuse=outcome not in ("new",),
                          variant=s["parent"])

    # ---------------- the noise test (T-82) ----------------
    def gain(self, s: dict, vid: str | None, measure: str | None = None) -> float:
        """(vid's train total - the base's) / the base's train trades; under the score (T-120) vid's train score -
        the base's. 0 without an evolution or base trades."""
        base = s.get("base_train") or {}
        if vid is None or not base.get("n"):
            return 0.0
        if (measure or self.objective) == "score":
            a = self.score(s, vid, "train")
            b = base.get("score") if base.get("score") is not None else self.score(s, "P", "train")  # a chain begun before T-120
            return 0.0 if a is None or b is None else a - float(b)
        return (summ(self.trades(s, vid, "train"))["total"] - float(base["total"])) / int(base["n"])

    def _noise_spec(self) -> dict:
        g = self.g("decide.climb_noise")
        return {"paths": int(g.param("climb_noise", "paths", 100)), "alpha": float(g.param("climb_noise", "alpha", 0.02)),
                "block_days": self.noise_block, "nulls": []}

    def _noise(self, st: dict, s: dict, pick: str) -> str:
        s["stage"] = "noise"
        s["noise_test"] = {"gain": round(self.gain(s, pick), 5), "measure": self.objective, **self._noise_spec()}
        return self._next_null(st, s)

    def _next_null(self, st: dict, s: dict) -> str:
        """The next null chain, or the verdict once every path ran or the bar can no longer be met."""
        nt = s["noise_test"]
        nulls = [x["gain"] for x in nt["nulls"]]
        k = sum(1 for x in nulls if x >= nt["gain"] - 1e-9)
        nt.update(k=k, p=round((1 + k) / (nt["paths"] + 1), 4))
        if len(nulls) >= nt["paths"] or (1 + k) / (nt["paths"] + 1) > nt["alpha"]:
            ver = self.g("decide.climb_noise").test(family=s["family"], subject=s["id"], gain=nt["gain"], nulls=nulls,
                                                    record=False)
            nt.update(ok=bool(ver), why=ver.why)
            if s.get("retest"):
                return self._retest_done(st, s, bool(ver), ver.why)
            if ver:
                return self._deploy(st, s, s["pick"])
            return self._finish(st, s, "noise", f"the climb finds as much on shuffled prices: {ver.why}")
        seed = len(nulls) + 1
        ns = {"id": f"{s['id']}/N{seed:03d}", "family": s["family"], "parent": s["parent"], "path": s["path"],
              "key": s["key"], "window": s["window"], "tracks": s["tracks"],
              "started_at": self.now.isoformat(timespec="seconds"), "t0": time.time(), "cpu_s": 0.0, "costs_v": COSTS_V,
              "climb": CLIMB_V, "stage": "base", "variants": {"P": {"changes": [], "role": "base"}}, "todo": [],
              "results": {}, "units": 0, "best": "P", "k": 0, "round": 0, "half": False, "rounds": [],
              "evolutions": [], "noise": {"seed": seed, "block_days": nt["block_days"],
                                          "until": s["window"]["train"][1]}}
        self._queue(ns, "P", "train")
        st["parked"], st["search"] = s, ns
        return (f"evolver: {s['id']} {s['parent']} noise test: path {seed} of {nt['paths']} "
                f"({k} of {len(nulls)} at least as good so far)")

    def _null_done(self, st: dict, ns: dict, why: str) -> str:
        """A null chain ended: its gain goes to the parked chain, its runs are deleted, the next path starts."""
        s = st.pop("parked")
        last = ns["evolutions"][-1] if ns.get("evolutions") else None
        s["noise_test"]["nulls"].append({"seed": ns["noise"]["seed"],
                                         "gain": round(self.gain(ns, last, s["noise_test"].get("measure", "total")), 5),
                                         "evolutions": len(ns.get("evolutions") or []), "base": ns.get("base_train"),
                                         "backtests": ns.get("units", 0), "why": str(why)[:160]})
        s["units"] = int(s.get("units") or 0) + int(ns.get("units") or 0)
        s["cpu_s"] = float(s.get("cpu_s") or 0.0) + float(ns.get("cpu_s") or 0.0)
        for key in set((ns.get("results") or {}).values()):
            self.store.drop_run(key)
        st["search"] = s
        return self._next_null(st, s)

    def _retest(self, st: dict) -> str | None:
        """`climb.noise_retest`: the noise test once for a finished chain that made its version (nothing else)."""
        done = st.setdefault("noise_done", [])
        for cid in self.noise_retest:
            if cid in done:
                continue
            done.append(cid)
            c = next((x for x in self.store.chains() if x.get("id") == cid), None) or {}
            evo = next((e for e in c.get("evolutions") or [] if e.get("variant") == c.get("pick")), None)
            base = c.get("base_train") or {}
            path = None
            if evo and base.get("n"):
                fam, v = c["base"].split("@v")
                path = self.versions(fam).get(int(v))
            if path is None:
                self.store.event("NOISE", c.get("family") or "?", self.now, search=cid,
                                 why="not retested: no such chain with a pick and its base file")
                return f"evolver: noise retest {cid}: no such chain with a pick and its base file"
            measure = ("score" if self.objective == "score" and evo["train"].get("score") is not None
                       and base.get("score") is not None else "total")     # an older chain: its total's gain
            gain = (float(evo["train"]["score"]) - float(base["score"]) if measure == "score"
                    else (float(evo["train"]["total"]) - float(base["total"])) / int(base["n"]))
            s = {"id": f"{cid}/noise", "family": fam, "parent": c["base"], "path": path.relative_to(self.root).as_posix(),
                 "key": f"noise:{cid}", "window": c["window"], "tracks": self.tracks(_yaml(path)),
                 "started_at": self.now.isoformat(timespec="seconds"), "t0": time.time(), "cpu_s": 0.0, "costs_v": COSTS_V,
                 "climb": CLIMB_V, "stage": "noise", "variants": {"P": {"changes": [], "role": "base"}}, "todo": [],
                 "results": {}, "units": 0, "best": "P", "k": 0, "round": 0, "half": False, "rounds": [],
                 "evolutions": [], "retest": cid, "version": c.get("version"), "pick": c["pick"], "base_train": base,
                 "noise_test": {"gain": round(gain, 5), "measure": measure, **self._noise_spec()}}
            st["search"] = s
            return self._next_null(st, s)
        return None

    def _retest_done(self, st: dict, s: dict, ok: bool, why: str) -> str:
        nt = s.get("noise_test") or {}
        self.store.event("NOISE", s["family"], self.now, search=s["retest"], variant=s.get("version"), ok=ok,
                         gain=nt.get("gain"), k=nt.get("k"), paths=len(nt.get("nulls") or []), p=nt.get("p"),
                         backtests=s.get("units", 0), hours=round((time.time() - s.get("t0", time.time())) / 3600, 2),
                         why=("passes: " if ok else "fails: ") + str(why))
        st["search"] = None
        return f"evolver: noise retest {s['retest']} ({s.get('version')}): {'passes' if ok else 'fails'}: {why}"

    def _done(self, st: dict, fam: str, key: str, outcome: str, why: str, refuse: bool = False, **kw) -> str:
        s = st.get("search") or {}
        if s.get("noise") and st.get("parked"):                 # a null chain broke (no bars): the test stops
            parent = st.pop("parked")
            for k in set((s.get("results") or {}).values()):
                self.store.drop_run(k)
            st["search"] = parent
            why = f"the noise test stopped on path {s['noise']['seed']}: {why}"
            if parent.get("retest"):
                return self._retest_done(st, parent, False, why)
            return self._finish(st, parent, outcome, why)
        return super()._done(st, fam, key, outcome, why, refuse, **kw)

    def _after_noise(self, st: dict, s: dict) -> str:
        return self._next_null(st, s)

    def advance(self, st: dict) -> str:
        s = st.get("search") or {}
        if (s.get("noise") or s.get("retest")) and not self.valid(s):
            p = st.pop("parked", None) or s                    # measured under older rules: the test starts again
            if p.get("retest"):
                st["noise_done"] = [x for x in st.get("noise_done") or [] if x != p["retest"]]
        return super().advance(st)


def evolution_name(family: str, version: str, k: int) -> str:
    """results/evolutions/<family>_v<N>_e<k>.tsf.yaml"""
    return f"{family}_v{version}_e{k}.tsf.yaml"


__all__ = ["Climber", "CLIMB_V", "merge", "hints", "summ", "evolution_name"]
