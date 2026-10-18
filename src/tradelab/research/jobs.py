"""Research jobs (T-07, docs/RESEARCH.md): the Executor uses the Lab as an instrument.

A job is a file `control/jobs/<id>.yaml`:

    job: sweep                       # backtest | sweep | filter | placebo | metalabel | execution
    question: "Is 10R still best on NAS100 after costs?"
    strategies: [index_orb@v1]       # sweep: exactly one; backtest, filter: any number
    symbols: [NAS100]                # optional: the version's active symbols (a backtest or placebo: any active one,
                                     # and timeframes: any of M1-H4: the rule on new markets, owner 2026-10-07)
    timeframes: [M5]                 # optional: the version's timeframes
    periods: [1Y, 3Y]                # optional (1Y); or {from: 2020-01-01, to: 2024-01-01}; never into the holdout
    params: {rr: [2, 3, 5, 10]}      # sweep only: `evolution.tune` params, values inside its bounds
    costs: {NAS100: {slippage: 7}}   # optional cost stress (tools audit A-25): spread / commission / slippage set
                                     # over config/costs.yaml for this job's runs; never below the model's values
    indicators: {big: {fn: structure, swing: 3, tf: H4}}            # filter only: added to every strategy
    filters: {trend_h4: {long: "big.dir == 1", short: "big.dir == -1"}, room: "lv.count > 2"}   # filter only
    draws: 2000                      # placebo only: random direction draws (200-20000)
    timing: true                     # placebo only: also the random-moment placebo (the `anytime` twin)
    orders: {offset_ticks: [0, 2], wait_bars: [1, 3], then: [market, skip]}    # execution only (its default grid)

A filter job asks whether a condition (a detector: levels, the trend) makes existing strategies better: each
filter runs as two variants beside the version itself, `+name` (the version with the filter added: the trades
it keeps) and `-name` (with its negation: the trades it removes). It helps when `+` beats the base and `-` is
below it, both by more than the noise. Every `+` variant is counted for the evolver's FDR like a sweep's.

A placebo job (tools audit A-26) asks whether a version's direction carries an edge, or only its timing: it runs
the version and its flip (strategy.invert.flip: the same signals traded the other way, the same stop and target
distances), pairs their trades by entry time, and draws the direction at random per signal `draws` times
(evidence.stats.direction_placebo). The real mean R ranks among the draws: p <= 0.05 = the direction beats a coin;
otherwise the result comes from when it trades (volatility, a session), and a version that can't beat its placebo
has no edge of its own (validatedstrategies.com retires an archetype at this gate). Nothing is counted for the FDR:
it tests a version, it tries no new one.

A metalabel job (T-79, I-019) asks whether a second, shallow model can tell a version's losing trades from its
winners before they open (research/metalabel.py): each run is the version itself with every trade's features (the
session, the volatility, where price stands in its range, the trend, the last trades' results), and at the end the
model is trained and judged on purged out-of-sample folds of the pooled trades (the CPCV of T-59). It helps when the
trades it would skip lose beyond the noise (the gate decide.verdict_avoid) on most CPCV paths, and the trades it
keeps earn (screen.job): skipping them adds their R to a version that earns. Its `+meta` variant (the kept
trades) is counted for the evolver's FDR like a filter's `+`. Give it a long period (10Y): a model needs 100
training trades a fold.

`timing: true` adds the random-moment placebo (tools audit A-32, 2026-10-10): a twin, `anytime`, enters at market
whenever it is flat and the version's filters pass (every entry trigger set to true, the same filters, stop, target
and exits; a two-sided version gets one twin per side, `anytime_long` and `anytime_short`), and the version's mean R
ranks among random sets of as many `anytime` trades per track and side (evidence.stats.timing_placebo). A long-only version in a market that rose beats the direction placebo by the drift
alone (xauusd_h4_donchian, gold 2016-2026); this asks whether its trigger picks better moments than any moment.

An execution job (T-159, the Execution Lab) asks whether a version pays less with a limit entry at the signal price
than with its own market entry, and what the trades a limit misses were worth: research/execution.py has the variants,
the pairing by signal and results/EXECUTION.md. Its variants are counted, keep their daily R and scores like a sweep's.

Every run (strategy or variant x symbol x timeframe x period) goes through backtest.run.backtest; the answer is
`results/jobs/<id>.md`, and one line of it goes into every knowledge rule whose `Tested by` names the job
(knowledge.record_result: `job <id>`). A bad file is refused with its reason (in the same place), and runs again
once it is edited (its content hash changes) or the code changes (a job written with the code it needs is read once
by the old code before the workers restart: 2026-10-18, the five execution jobs). In the Lab each run is one task on the research scheduler's cores
(research/planners.py); runs are saved in data/research/jobs/state.json as they end, so a pause loses at most the
runs in flight. Every variant a sweep tries is appended to data/research/jobs/variants.jsonl: the evolver
counts them in its multiple-testing total (docs/EVOLUTION.md). A sweep's or filter's variants on the luck periods
(5Y, 10Y: research/luck.py) also keep their daily R, each variant's tracks summed (not the trades: state.json holds
them only while the job runs), in data/research/jobs/daily/<id>-<hash>.json, so the Reality Check bootstraps them
beside the backfilled versions. Every sweep and filter row of the answer also carries its swing score (the base's
too, all periods; `_scores`), so a variant reads at once against the better-version switch's measure.
"""
from __future__ import annotations

import copy
import hashlib
import itertools
import json
import logging
import math
import os
import re
import statistics
import threading
import time
from dataclasses import dataclass, field
from datetime import date, datetime, timezone
from pathlib import Path
from typing import Callable

import yaml

from ..analyzer.stats import Z
from .backfill import PERIODS, holdout_start, period_range

log = logging.getLogger("tradelab.jobs")
UTC = timezone.utc
KINDS = ("backtest", "sweep", "filter", "placebo", "metalabel", "execution")
LATER = ("walkforward", "compare", "replay")
KEYS = {"job", "question", "strategies", "target", "symbols", "timeframes", "periods", "params", "costs",
        "indicators", "filters", "draws", "timing", "orders"}
COST_KEYS = ("spread", "commission", "slippage")
MAX_RUNS = 200                         # one job; more is several jobs
MIN_TRADES = 100                       # below this nothing is concluded (docs/EVOLUTION.md)
PLACEBO_P = 0.05                       # a placebo job's bar: the real direction beats 95% of random ones
ID = re.compile(r"^[a-z0-9][a-z0-9_-]{0,63}$")


class JobError(ValueError):
    """The job file is refused; the message is the reason."""


@dataclass
class Run:
    strategy: str                      # family@vN
    variant: str                       # "base" or "rr=5,range_minutes=15"
    symbol: str
    tf: str
    period: str                        # 1Y ... or 2020-01-01..2024-01-01
    start: datetime
    end: datetime

    @property
    def key(self) -> str:
        return f"{self.strategy}|{self.variant}|{self.symbol}|{self.tf}|{self.period}"


@dataclass
class Job:
    id: str
    kind: str
    question: str
    hash: str
    runs: list[Run]
    docs: dict[tuple[str, str], dict] = field(default_factory=dict)      # (strategy, variant) -> TSF document
    paths: dict[str, Path] = field(default_factory=dict)                  # strategy -> file
    costs: dict[str, dict] = field(default_factory=dict)                  # symbol -> stressed cost values
    draws: int = 2000                                                     # placebo: random direction draws
    timing: bool = False                                                  # placebo: the `anytime` twin too


# ---------------- reading a job ----------------
def job_files(root: Path) -> list[Path]:
    return sorted((Path(root) / "control" / "jobs").glob("*.yaml"))


def file_hash(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()[:16]


def parse(root: Path, path: Path, now: datetime | None = None) -> Job:
    """The job in `path`, every run spelled out; JobError with the reason when it can't run as written."""
    from ..symbols import active_symbols, is_active
    now = now or datetime.now(UTC)
    root, path = Path(root), Path(path)
    jid = path.stem
    if not ID.match(jid):
        raise JobError(f"the file name {path.name!r} must be a short id: a-z, 0-9, - and _")
    try:
        doc = yaml.safe_load(path.read_text(encoding="utf-8"))
    except yaml.YAMLError as e:
        raise JobError(f"not valid YAML: {e}".splitlines()[0]) from None
    if not isinstance(doc, dict):
        raise JobError("the file must be a YAML mapping (job:, strategies:, ...)")
    unknown = sorted(set(doc) - KEYS)
    if unknown:
        raise JobError(f"unknown keys: {', '.join(unknown)} (allowed: {', '.join(sorted(KEYS))})")
    kind = str(doc.get("job") or "")
    if kind in LATER:
        raise JobError(f"job: {kind} is not built yet (now: {' | '.join(KINDS)})")
    if kind not in KINDS:
        raise JobError(f"job: must be one of {' | '.join(KINDS)}, not {kind!r}")

    names = doc.get("strategies") if doc.get("strategies") is not None else doc.get("target")
    names = [names] if isinstance(names, str) else names
    if not isinstance(names, list) or not names or not all(isinstance(n, str) for n in names):
        raise JobError("strategies: a list of family@vN (or target: family@vN)")
    if kind == "sweep" and len(names) != 1:
        raise JobError("a sweep varies one strategy version: give exactly one in strategies:")
    active = active_symbols(root)
    job = Job(jid, kind, str(doc.get("question") or "").strip(), file_hash(path), [])
    periods = _periods(doc.get("periods"), now)
    job.costs = _stress(doc.get("costs"))
    if doc.get("draws") is not None:
        d = doc["draws"]
        if kind != "placebo":
            raise JobError("draws: belongs to a placebo job (job: placebo)")
        if isinstance(d, bool) or not isinstance(d, int) or not 200 <= d <= 20000:
            raise JobError("draws: a whole number from 200 to 20000")
        job.draws = d
    if doc.get("timing") is not None:
        if kind != "placebo":
            raise JobError("timing: belongs to a placebo job (job: placebo)")
        if not isinstance(doc["timing"], bool):
            raise JobError("timing: true or false")
        job.timing = doc["timing"]

    for name in dict.fromkeys(names):
        m = re.fullmatch(r"([a-z0-9_]+)@v(\d+)", name.strip())
        if not m:
            raise JobError(f"{name!r}: write a strategy version as family@vN")
        sp = root / "strategies" / m[1] / f"v{m[2]}.tsf.yaml"
        if not sp.exists():
            raise JobError(f"{name}: no file strategies/{m[1]}/v{m[2]}.tsf.yaml")
        sdoc = yaml.safe_load(sp.read_text(encoding="utf-8")) or {}
        market = sdoc.get("market") or {}
        own_syms = [s for s in market.get("symbols") or [] if is_active(s, active)]
        own_tfs = list(market.get("timeframes") or [market.get("timeframe")])
        # a backtest or a placebo may run a version on new markets (owner, 2026-10-07: "does this rule work on
        # US500, on H4?" is a job, not a new family): any active symbol, any timeframe the engine trades; a filter
        # job too ("does the regime split hold beyond gold?", Inventor 2026-10-16): its base is that backtest
        wide = kind in ("backtest", "placebo", "filter")
        others = (sorted(active) if active is not None                       # no symbol policy: every one counts
                  else [str(x) for x in ([doc["symbols"]] if isinstance(doc.get("symbols"), str) else doc.get("symbols") or [])])
        syms = _pick(doc.get("symbols"), own_syms, "symbols", name, others if wide else None)
        tfs = _pick(doc.get("timeframes"), own_tfs, "timeframes", name, list(TRADE_TFS) if wide else None)
        if not syms:
            raise JobError(f"{name}: none of its symbols is active (control/symbols.yaml)")
        job.paths[name] = sp
        if kind != "sweep" and doc.get("params"):
            raise JobError("params: only a sweep varies parameters (job: sweep)")
        if kind != "filter" and (doc.get("filters") or doc.get("indicators")):
            raise JobError("filters: / indicators: belong to a filter job (job: filter)")
        if kind != "execution" and doc.get("orders") is not None:
            raise JobError("orders: belongs to an execution job (job: execution)")
        if kind == "sweep":
            variants = _variants(root, name, sdoc, doc.get("params"))
        elif kind == "filter":
            variants = _filter_variants(name, sdoc, doc.get("indicators"), doc.get("filters"), syms[0], tfs[0])
        elif kind == "placebo":
            variants = _placebo_variants(name, sdoc, syms[0], tfs[0], job.timing)
        elif kind == "execution":
            from .execution import ExecutionError, variants as execution_variants
            try:
                variants = execution_variants(name, sdoc, doc.get("orders"), syms[0], tfs[0])
            except ExecutionError as e:
                raise JobError(str(e)) from None
        else:
            variants = {"base": sdoc}
        for v, vdoc in variants.items():
            job.docs[(name, v)] = vdoc
            for s, tf, (pname, a, b) in itertools.product(syms, tfs, periods):
                job.runs.append(Run(name, v, s, tf, pname, a, b))
    unused = sorted(set(job.costs) - {r.symbol for r in job.runs})
    if unused:
        raise JobError(f"costs: {', '.join(unused)} is not a symbol this job runs")
    if len(job.runs) > MAX_RUNS:
        raise JobError(f"{len(job.runs)} runs; one job may have at most {MAX_RUNS} (split it, or fewer values)")
    return job


def _stress(spec) -> dict[str, dict]:
    """costs: {SYMBOL: {spread|commission|slippage: number}}: a stress test, so never cheaper than the model
    (config/costs.yaml); a cheaper value would flatter the strategy."""
    from ..execution.costs import NoCosts, costs_for
    if spec is None:
        return {}
    if not isinstance(spec, dict):
        raise JobError("costs: a mapping of symbol to {spread, commission, slippage}")
    out = {}
    for sym, vals in spec.items():
        if not isinstance(vals, dict) or not vals:
            raise JobError(f"costs: {sym}: give spread, commission and/or slippage")
        bad = sorted(set(vals) - set(COST_KEYS))
        if bad:
            raise JobError(f"costs: {sym}: unknown {', '.join(bad)} (allowed: {', '.join(COST_KEYS)})")
        try:
            model = costs_for(str(sym))
        except NoCosts as e:
            raise JobError(f"costs: {e}") from None
        for k, v in vals.items():
            if isinstance(v, bool) or not isinstance(v, (int, float)) or not math.isfinite(v):
                raise JobError(f"costs: {sym}.{k} must be a number")
            if v < getattr(model, k):
                raise JobError(f"costs: {sym}.{k} {v:g} is below the model's {getattr(model, k):g}: a stress test only adds costs")
        out[str(sym)] = {k: float(v) for k, v in vals.items()}
    return out


TRADE_TFS = ("M1", "M5", "M15", "M30", "H1", "H4")     # the timeframes the engine trades (D1 is context)


def _pick(asked, own: list[str], what: str, name: str, wider: list[str] | None = None) -> list[str]:
    """The job's symbols or timeframes: the version's own, or (`wider`, a backtest or placebo) any of those too."""
    if asked is None:
        return own
    asked = [asked] if isinstance(asked, str) else asked
    if not isinstance(asked, list):
        raise JobError(f"{what}: a list")
    allowed = list(own) + [x for x in (wider or []) if x not in own]
    bad = [str(x) for x in asked if str(x) not in allowed]
    if bad:
        where = f"the active ones: {', '.join(allowed)}" if wider else f"it has: {', '.join(own) or 'none active'}"
        raise JobError(f"{name} can't run on {what} {', '.join(bad)} ({where})")
    return [str(x) for x in asked]


def _day(v, what: str) -> datetime:
    if isinstance(v, datetime):
        return v if v.tzinfo else v.replace(tzinfo=UTC)
    if isinstance(v, date):
        return datetime(v.year, v.month, v.day, tzinfo=UTC)
    try:
        return datetime.fromisoformat(str(v)).replace(tzinfo=UTC)
    except ValueError:
        raise JobError(f"periods: {what} {v!r} is not a date (YYYY-MM-DD)") from None


def _periods(spec, now: datetime) -> list[tuple[str, datetime, datetime]]:
    spec = ["1Y"] if spec is None else spec
    items = spec if isinstance(spec, list) else [spec]
    out, sealed = [], holdout_start(now)
    for p in items:
        if isinstance(p, str) and p in PERIODS:
            a, b = period_range(p, now)
            out.append((p, a, b))
        elif isinstance(p, dict) and set(p) == {"from", "to"}:
            a, b = _day(p["from"], "from"), _day(p["to"], "to")
            if b <= a:
                raise JobError(f"periods: from {a:%Y-%m-%d} must be before to {b:%Y-%m-%d}")
            if b > sealed:
                raise JobError(f"periods: to {b:%Y-%m-%d} reaches into the holdout (it begins {sealed:%Y-%m-%d}; "
                               "the last 6 full months are sealed)")
            out.append((f"{a:%Y-%m-%d}..{b:%Y-%m-%d}", a, b))
        else:
            raise JobError(f"periods: {p!r} must be one of {', '.join(PERIODS)} or {{from: YYYY-MM-DD, to: YYYY-MM-DD}}")
    return out


# ---------------- a sweep's variants ----------------
def allowed(value, rule: dict) -> bool:
    """Is `value` inside an `evolution.tune` rule: {choices: [...]} or {min, max, step}?"""
    if "choices" in rule:
        return value in rule["choices"]
    try:
        x, lo, hi = float(value), float(rule["min"]), float(rule["max"])
    except (KeyError, TypeError, ValueError):
        return False
    if not lo - 1e-9 <= x <= hi + 1e-9:
        return False
    step = rule.get("step")
    return step is None or abs((x - lo) / float(step) - round((x - lo) / float(step))) < 1e-6


def _max_changes(root: Path, sdoc: dict) -> int:
    try:
        ctl = yaml.safe_load((root / "control" / "evolution.yaml").read_text(encoding="utf-8")) or {}
    except (OSError, yaml.YAMLError):
        ctl = {}
    a = (ctl.get("limits") or {}).get("max_changes_per_version")
    b = (sdoc.get("evolution") or {}).get("max_changes_per_version")
    return int(min(x for x in (a, b, 2) if x is not None))


def _variants(root: Path, name: str, sdoc: dict, params) -> dict[str, dict]:
    from ..strategy.params import effective_tune, load_defaults
    # the evolver's own ranges: a `{role: stop}` entry alone, or a stop / target param the tune leaves out, gets
    # the default range around its value (STRATEGY_FORMAT.md §3.11), so a sweep may vary it like the climb does
    tune = {k: {x: y for x, y in v.items() if x != "default"}
            for k, v in effective_tune(sdoc, load_defaults(root)).items()}
    if not tune:
        raise JobError(f"{name} has no evolution.tune: it is frozen, a sweep may not vary it")
    if not isinstance(params, dict) or not params:
        raise JobError("params: {name: [values]} for a sweep")
    limit = _max_changes(root, sdoc)
    if len(params) > limit:
        raise JobError(f"a sweep may vary at most {limit} parameters at once (max_changes_per_version)")
    grid = {}
    for k, vals in params.items():
        if k not in tune:
            raise JobError(f"params: {k} is not in {name}'s evolution.tune ({', '.join(tune) or 'nothing'})")
        vals = vals if isinstance(vals, list) else [vals]
        bad = [v for v in vals if not allowed(v, tune[k])]
        if bad:
            raise JobError(f"params: {k} = {', '.join(map(str, bad))} is outside its evolution.tune range {tune[k]}")
        grid[k] = list(dict.fromkeys(vals))
        capped = [v for v in grid[k] if _past_max_hold(sdoc, k, v)]
        if capped:     # tokyo-fix-hold-sweep 2026-10-15: its 30 and 40 minute holds equalled 25 and counted as tries
            raise JobError(f"params: {k} = {', '.join(map(str, capped))} holds past session.max_hold "
                           f"({(sdoc.get('session') or {}).get('max_hold')}): those variants would be the cap itself; "
                           "raise max_hold in a version first")
    base = sdoc.get("params") or {}
    out = {"base": sdoc}
    for combo in itertools.product(*grid.values()):
        change = dict(zip(grid, combo))
        if all(base.get(k) == v for k, v in change.items()):
            continue                                            # that is the version itself
        out[",".join(f"{k}={v}" for k, v in change.items())] = variant_doc(sdoc, change)
    return out


def _past_max_hold(sdoc: dict, k: str, v) -> bool:
    """Would `k = v` hold a trade past session.max_hold? Only for a param that sets close.time_exit_bars (on the
    shortest timeframe) or close.time_exit: past the cap the engine closes at max_hold, so the variant isn't one."""
    from ..broker.base import TF_MINUTES
    from ..strategy.series import parse_duration
    try:
        cap = parse_duration((sdoc.get("session") or {}).get("max_hold"))
    except ValueError:
        return False
    close = sdoc.get("close") or {}
    tfs = [t for t in (sdoc.get("market") or {}).get("timeframes") or [] if t in TF_MINUTES]
    try:
        if close.get("time_exit_bars") == f"${k}" and tfs:
            return float(v) * min(TF_MINUTES[t] for t in tfs) > cap + 1e-9
        if close.get("time_exit") == f"${k}":
            return parse_duration(v) > cap + 1e-9
    except (TypeError, ValueError):
        return False
    return False


def variant_doc(sdoc: dict, change: dict) -> dict:
    """The version with `change` applied to its params, in the base and in every override that sets them,
    so the swept value holds on every track."""
    d = copy.deepcopy(sdoc)
    d.setdefault("params", {}).update(change)
    for over in (d.get("overrides") or {}).values():
        ps = (over or {}).get("params")
        if isinstance(ps, dict):
            for k in change:
                if k in ps:
                    ps[k] = change[k]
    return d


# ---------------- a filter job's variants ----------------
def _filter_variants(name: str, sdoc: dict, indicators, filters, symbol: str, tf: str) -> dict[str, dict]:
    """base, then `+f` (filter f added) and `-f` (its negation added) for every filter: a condition string for
    both sides or {long: ..., short: ...}. The job's indicators are added under their own names (a clash with the
    version's is refused) and their timeframes become context timeframes."""
    from ..strategy.engine import Track
    from ..strategy.spec import SpecError
    if not isinstance(filters, dict) or not filters:
        raise JobError("filters: {name: condition} or {name: {long: condition, short: condition}} for a filter job")
    indicators = indicators or {}
    if not isinstance(indicators, dict) or not all(isinstance(s, dict) for s in indicators.values()):
        raise JobError("indicators: a mapping of name to {fn: ..., ...}, as in a strategy file")
    clash = sorted(set(indicators) & (set(sdoc.get("indicators") or {}) | set(sdoc.get("params") or {})))
    if clash:
        raise JobError(f"indicators: {', '.join(clash)} already exists in {name}: give the job's another name")
    base = copy.deepcopy(sdoc)
    base.setdefault("indicators", {}).update(copy.deepcopy(indicators))
    mk = base.setdefault("market", {})
    own = set(mk.get("timeframes") or []) | set(mk.get("context_timeframes") or [])
    for spec in indicators.values():
        for x in spec.get("tfs") or ([spec["tf"]] if spec.get("tf") else []):
            if x not in own:
                mk.setdefault("context_timeframes", []).append(x)
                own.add(x)
    out = {"base": sdoc}
    for fname, cond in filters.items():
        if not re.fullmatch(r"[a-z0-9_]{1,40}", str(fname)):
            raise JobError(f"filters: {fname!r}: a short name (a-z, 0-9, _)")
        sides = cond if isinstance(cond, dict) else {"both": cond}
        if not sides or set(sides) - {"long", "short", "both"} or not all(isinstance(c, str) and c.strip() for c in sides.values()):
            raise JobError(f"filters: {fname}: a condition string, or {{long: ..., short: ...}}")
        for sign in ("+", "-"):
            d = copy.deepcopy(base)
            for side, c in sides.items():
                _add_filter(d, side, {"name": f"job_{fname}", "when": c if sign == "+" else f"not ({c})"})
            if not d.get("python"):                              # compile it now: a typo is refused, not 100 failed runs
                try:
                    Track(d, symbol, tf)
                except (SpecError, ValueError, KeyError, TypeError) as e:
                    raise JobError(f"filters: {fname} on {name}: {e}") from None
            out[f"{sign}{fname}"] = d
    return out


def _add_filter(d: dict, side: str, f: dict) -> None:
    """Append a filter on `side` (long / short / both) to the base and to every override that sets filters
    (an override's list replaces the base's on its tracks)."""
    def add(holder: dict) -> None:
        fl = holder.get("filters")
        if fl is None or isinstance(fl, list):
            fl = holder["filters"] = {"both": list(fl or [])}
        fl.setdefault(side, []).append(dict(f))
    add(d)
    for over in (d.get("overrides") or {}).values():
        if isinstance(over, dict) and "filters" in over:
            add(over)


# ---------------- a placebo job's twin ----------------
def _placebo_variants(name: str, sdoc: dict, symbol: str, tf: str, timing: bool = False) -> dict[str, dict]:
    """base and `flip` (the same signals the other way, the same distances: strategy.invert.flip), and with
    `timing` the `anytime` twin (anytime())."""
    from ..strategy.engine import Track
    from ..strategy.invert import InvertError, flip
    from ..strategy.spec import SpecError
    try:
        d = flip(sdoc, name)
    except InvertError as e:
        raise JobError(f"{name} has no clean flip for a placebo: {e}") from None
    if not d.get("python"):
        try:
            Track(d, symbol, tf)
        except (SpecError, ValueError, KeyError, TypeError) as e:
            raise JobError(f"{name}'s flip doesn't compile: {e}") from None
    out = {"base": sdoc, "flip": d}
    if timing:
        if "def on_bar" in str(sdoc.get("python") or ""):
            raise JobError(f"{name}: python on_bar emits its own entries; a timing placebo can't replace them")
        op = sdoc.get("open") or {}
        if any(isinstance(op.get(x), dict) and op[x].get("mirror_of") for x in ("long", "short")):
            raise JobError(f"{name}: a mirror_of side has no anytime twin of its own; write both sides out first")
        sides = [x for x in ("long", "short") if isinstance(op.get(x), dict)]
        for side in sides:                                      # two sides: one twin each (any moment, that side)
            t = anytime(sdoc, side if len(sides) > 1 else None)
            if not t.get("python"):
                try:
                    Track(t, symbol, tf)
                except (SpecError, ValueError, KeyError, TypeError) as e:
                    raise JobError(f"{name}'s anytime twin doesn't compile: {e}") from None
            out["anytime" if len(sides) == 1 else f"anytime_{side}"] = t
    return out


def anytime(sdoc: dict, only: str | None = None) -> dict:
    """The version entering whenever it is flat and its filters pass: every side's trigger (or stages) set to
    `true` and its order to market, in the base and in every override that sets `open`; filters, stop, target,
    exits, session and limits (max_per_day, one_position) kept. `only` = "long" or "short": the other side never
    enters (a two-sided version gets one twin per side, or the side the engine tries first would take every bar)."""
    d = copy.deepcopy(sdoc)

    def free(op) -> None:
        if not isinstance(op, dict):
            return
        for side in ("long", "short"):
            x = op.get(side)
            if not isinstance(x, dict) or x.get("mirror_of"):
                continue
            x.pop("stages", None)
            x["trigger"] = "true" if only in (None, side) else "false"
            x["order"] = {"type": "market"}
    free(d.get("open"))
    for over in (d.get("overrides") or {}).values():
        if isinstance(over, dict):
            free(over.get("open"))
    return d


def _side(x) -> str:
    return "short" if str(x).lower() in ("short", "-1", "-1.0", "sell") else "long"


def level_stop(sdoc: dict) -> bool:
    """True when the version's stop is a price level (`stop_loss: {price: <expr>}`, base or an override): its 1R is
    wherever that level happens to be, so an `anytime` entry right beside it has a tiny R and an outsized result."""
    closes = [sdoc.get("close")] + [o.get("close") for o in (sdoc.get("overrides") or {}).values() if isinstance(o, dict)]
    return any(isinstance(c, dict) and isinstance(c.get("stop_loss"), dict) and "price" in c["stop_loss"] for c in closes)


def _one_unit(real: list, pool: list) -> tuple[list[float], list[float]] | None:
    """A level stop's trades in one unit: each trade's R times its 1R over the version's median 1R on the track (its
    net result in price, per the version's typical risk); None when a 1R is missing (a log from before 2026-10-16)."""
    import statistics
    risks = [x[3] if len(x) > 3 else None for x in real + pool]
    if not real or any(not isinstance(v, (int, float)) or v <= 0 for v in risks):
        return None
    ref = statistics.median(x[3] for x in real)
    return [x[1] * x[3] / ref for x in real], [x[1] * x[3] / ref for x in pool]


SAME_TRADES = "not measurable: the anytime twin took the same trades (the entry is its time window)"


def timing_samples(job: Job, runs: dict, strategy: str, period: str) -> tuple[dict, dict]:
    """({track: R of the version's trades}, {track: R of its `anytime` twin's}) in `period`; a two-sided version's
    track is split by side, each side against its own twin (`anytime_long`, `anytime_short`). A level stop
    (level_stop()) puts both on one unit, the version's median 1R on the track (_one_unit): measured in each trade's
    own R, an `anytime` entry beside the level wins or loses tens of R and its costs alone come to whole R."""
    real, pool = {}, {}
    two = any(v.startswith("anytime_") for (s_, v) in job.docs if s_ == strategy)
    twin_doc = next((d for (s_, v), d in job.docs.items() if s_ == strategy and v.startswith("anytime")), None)
    level = bool(twin_doc) and level_stop(twin_doc)
    for sym, tf in dict.fromkeys((r.symbol, r.tf) for r in job.runs if r.strategy == strategy and r.period == period):
        log_ = (runs.get(f"{strategy}|base|{sym}|{tf}|{period}") or {}).get("log") or []
        for side in (("long", "short") if two else (None,)):
            k = f"{sym} {tf}" + (f" {side}" if side else "")
            a = [x for x in log_ if side is None or (len(x) > 2 and _side(x[2]) == side)]
            twin = f"anytime_{side}" if side else "anytime"
            b = list((runs.get(f"{strategy}|{twin}|{sym}|{tf}|{period}") or {}).get("log") or [])
            both = _one_unit(a, b) if level else None
            real[k], pool[k] = both if both else ([x[1] for x in a], [x[1] for x in b])
    return real, pool


def _timing_verdict(t: dict) -> str:
    """A twin that took the very same trades (a fixed-time entry: its `anytime` is its trigger's window) can't tell
    the trigger from the filters: not measurable, never "no better" (tokyo_fix_gotobi's 09:55 sell read p 1.000)."""
    if t["pool"] == t["n"] and t["real"] == t["anytime"]:
        return SAME_TRADES
    return ("too few to conclude" if t["n"] < MIN_TRADES else
            "beats any moment" if t["p"] <= PLACEBO_P else "no better than any moment its filters allow")


def placebo_pairs(job: Job, runs: dict, strategy: str, period: str) -> tuple[list[tuple[float, float]], int, int]:
    """(R as traded, R flipped) for every signal both took, over the strategy's tracks in `period`, and the
    trades only one of the two took (an exit apart in time changed what came next): (pairs, base only, flip only)."""
    pairs, only_a, only_b = [], 0, 0
    tracks = dict.fromkeys((r.symbol, r.tf) for r in job.runs if r.strategy == strategy and r.period == period)
    for sym, tf in tracks:
        a = [(x[0], x[1]) for x in (runs.get(f"{strategy}|base|{sym}|{tf}|{period}") or {}).get("log") or []]
        b = {x[0]: x[1] for x in (runs.get(f"{strategy}|flip|{sym}|{tf}|{period}") or {}).get("log") or []}
        seen = set()
        for t, r in a:
            if t in b:
                pairs.append((r, b[t]))
                seen.add(t)
            else:
                only_a += 1
        only_b += len(set(b) - seen)
    return pairs, only_a, only_b


# ---------------- state ----------------
def _dir(data: Path) -> Path:
    return Path(data) / "research" / "jobs"


def load_state(data: Path) -> dict:
    try:
        return json.loads((_dir(data) / "state.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}


def _save(data: Path, st: dict) -> None:
    d = _dir(data)
    d.mkdir(parents=True, exist_ok=True)
    tmp = d / "state.tmp"
    tmp.write_text(json.dumps(st, indent=1, default=str), encoding="utf-8")
    os.replace(tmp, d / "state.json")


_CODE: dict[str, str] = {}


def code_tree(root: Path) -> str:
    """The src/ tree this process runs, read once: a worker exits on new code, so it never changes in a process."""
    k = str(root)
    if k not in _CODE:
        from ..codeversion import fingerprint
        _CODE[k] = fingerprint(root)["src"]
    return _CODE[k]


def _answered(rec: dict, h: str, code: str) -> bool:
    if rec.get("hash") != h:
        return False
    if rec.get("state") == "done":
        return True                                     # a refusal stands only for the code that refused it
    return rec.get("state") == "refused" and rec.get("code", "") == code


def pending(root: Path, data: Path) -> list[Path]:
    """Job files not answered yet (new, edited since, paused, or refused by older code)."""
    st = load_state(data)
    code = code_tree(root)
    return [p for p in job_files(root) if not _answered(st.get(p.stem) or {}, file_hash(p), code)]


# ---------------- running ----------------
def open_job(root: Path, data: Path, path: Path, now: datetime | None = None) -> tuple[Job | None, str | None]:
    """(the job, None) ready to run, its record `running` in the state; or (None, what happened) when the file is
    refused: answered with its reason in results/jobs/<id>.md, never run again until the file changes."""
    st = load_state(data)
    h = file_hash(path)
    rec = st.get(path.stem) or {}
    if rec.get("hash") != h:
        rec = {"hash": h, "runs": {}, "started_at": None}
    try:
        job = parse(root, path, now)
    except JobError as e:
        st[path.stem] = {"hash": h, "state": "refused", "reason": str(e), "code": code_tree(root),
                         "finished_at": datetime.now(UTC).isoformat(timespec="seconds")}
        _save(data, st)
        write_refused(root, path.stem, str(e))
        log.warning("job %s refused: %s", path.stem, e)
        return None, f"job {path.stem} refused: {e}"
    if rec.get("state") != "running" or job.id not in st:
        rec.update(state="running", kind=job.kind,
                   started_at=rec.get("started_at") or datetime.now(UTC).isoformat(timespec="seconds"))
        st[job.id] = rec
        _save(data, st)
    return job, None


def unit(job: Job, r: Run) -> tuple:
    """One run as a backtest unit (evolver/pool._one's job tuple), the cost stress included."""
    kw = (({"costs": job.costs} if job.costs else {}) | ({"features": True} if job.kind == "metalabel" else {})
          | ({"twin": True} if job.kind == "execution" else {}))
    return (job.docs[(r.strategy, r.variant)] if r.variant != "base" else str(job.paths[r.strategy]),
            r.symbol, r.tf, r.start.isoformat(), r.end.isoformat(), kw)


def store_run(job: Job, rec: dict, r: Run, got: tuple) -> None:
    """A run's result into the job's record: got = (kind, summary or error, seconds)."""
    kind, s, _secs = got
    if kind == "ok":
        rec["runs"][r.key] = {k: v for k, v in s.items() if not isinstance(v, list) and k != "m1_bars"}
        if job.kind == "placebo":                                # the trades' entry times and R, to pair them
            rec["runs"][r.key]["log"] = [[t[0], t[3], t[2], t[10] if len(t) > 10 else None]   # time, R, side, 1R in price
                                         for t in s.get("trade_log") or []]
        if job.kind == "metalabel":                              # open, exit, R, features (None: too little history)
            fs = s.get("trade_features") or []
            rec["runs"][r.key]["log"] = [[t[0], t[1], t[3], fs[i] if i < len(fs) else None]
                                         for i, t in enumerate(s.get("trade_log") or [])]
        if job.kind == "execution":                              # signal bar, side, R: the pairing by signal
            from .execution import trade_log
            rec["runs"][r.key]["log"] = trade_log(s)
        if job.kind in ("sweep", "filter", "execution"):         # the luck bootstrap's input and each variant's score
            from ..evolver.score import cell_series
            sr = cell_series(s) or {}
            rec["runs"][r.key]["daily"] = [[d, round(v, 4)] for d, v in sr.items()]
    else:                                                        # one bad run is reported, the job goes on
        log.warning("job %s run %s: %s", job.id, r.key, s)
        rec["runs"][r.key] = {"error": str(s)[:300]}


def record(root: Path, data: Path, job: Job, r: Run, got: tuple, seconds: float = 0.0) -> str | None:
    """One run's result (the research scheduler's knowledge lane), saved at once; when it was the job's last run,
    the job is answered (close_job). Returns the answer's message then, else None."""
    st = load_state(data)
    rec = st.get(job.id)
    if not rec or rec.get("hash") != job.hash:
        return None                                              # the file changed meanwhile: its runs start over
    rec.setdefault("runs", {})
    store_run(job, rec, r, got)
    rec["seconds"] = round(rec.get("seconds", 0) + seconds, 1)
    _save(data, st)
    if all(x.key in rec["runs"] for x in job.runs):
        return close_job(root, data, job)
    return None


def close_job(root: Path, data: Path, job: Job) -> str:
    """Every run is in: the job is done, its sweep or filter variants are counted, its answer written to
    results/jobs/<id>.md and into every knowledge rule it tests (knowledge.record_result)."""
    st = load_state(data)
    rec = st[job.id]
    rec.update(state="done", finished_at=datetime.now(UTC).isoformat(timespec="seconds"))
    _save(data, st)
    if job.kind == "metalabel":
        rec["metalabel"] = metalabel_results(root, job, rec)
        _save(data, st)
        _count_meta(data, job, rec)
    if job.kind in ("sweep", "filter", "execution"):
        _count_variants(data, job, rec)
        _save_daily(data, job, rec)
        rec["scores"] = _scores(job, rec)
        for x in rec["runs"].values():
            x.pop("daily", None)
        _save(data, st)
    if job.kind == "execution":
        from . import execution
        rows = execution.results(job, rec)
        rec["execution"] = {"rows": rows, "best": execution.best(rows)}
        for x in rec["runs"].values():                           # the pairing is done: the trades leave the state
            x.pop("log", None)
        _save(data, st)
        try:
            execution.report(root, data)
        except Exception as e:                                    # noqa: BLE001  the job's answer stands without it
            log.warning("job %s: results/EXECUTION.md: %s", job.id, e)
    write_answer(root, job, rec)
    try:
        from ..knowledge import record_result
        record_result(root, "job", job.id, summary(root, job, rec), link=f"results/jobs/{job.id}.md")
    except Exception as e:                                        # noqa: BLE001  the answer stands without it
        log.warning("job %s: knowledge result line: %s", job.id, e)
    return f"job {job.id} done: {len(job.runs)} runs"


def step(root: Path, data: Path, cache, stop: threading.Event | None = None,
         progress: Callable[[str, float], None] | None = None, now: datetime | None = None,
         only: str | None = None, workers: int | None = None) -> str | None:
    """Run (or resume) the first job waiting (or the job `only`) in this shell; None when every job is answered.
    Returns what it did. Its runs go `workers` side by side (default: control/bot.yaml `backfill.workers`). The
    Lab's research service runs the same runs one task each on its cores (research/planners.py)."""
    from ..backtest.run import backtest
    root, data = Path(root), Path(data)
    stop = stop or threading.Event()
    todo = [p for p in pending(root, data) if only is None or p.stem == only]
    if not todo:
        return None
    job, said = open_job(root, data, todo[0], now)
    if job is None:
        return said
    st = load_state(data)
    rec = st[job.id]
    t0 = time.monotonic()
    todo = [r for r in job.runs if r.key not in rec["runs"]]
    n = workers if workers is not None else _workers(root)
    for b in range(0, len(todo), max(1, n)):                     # `n` runs side by side (2026-10-06: 1 before)
        batch = todo[b:b + max(1, n)]
        done = len(job.runs) - len(todo) + b
        if stop.is_set():
            rec["state"] = "paused"
            _save(data, st)
            return f"job {job.id} paused at run {done + 1}/{len(job.runs)}"
        if progress:
            progress(job.id, done / len(job.runs))
        units = [unit(job, r) for r in batch]
        got = None
        if n > 1 and len(units) > 1:
            from ..evolver import pool
            try:
                got = pool.run(units, n, root=root, data=data)
            except Exception as err:                             # a process died (out of memory?): one by one
                log.warning("job %s: %d runs side by side failed (%s), one by one", job.id, len(units), err)
        if got is None:
            got = [_one_run(backtest, cache, u) for u in units]
        for r, g in zip(batch, got):
            store_run(job, rec, r, g)
        rec["seconds"] = round(rec.get("seconds", 0) + time.monotonic() - t0, 1)
        t0 = time.monotonic()
        _save(data, st)
    return close_job(root, data, job)


def _workers(root: Path) -> int:
    from .backfill import settings
    return max(1, int(settings(root)["workers"]))


def _one_run(backtest, cache, unit) -> tuple[str, object, float]:
    """One run here, in this process (the same result shape as evolver/pool.run)."""
    from ..evolver.pool import _one
    return _one(backtest, cache, unit)


def _count_variants(data: Path, job: Job, rec: dict) -> None:
    """One line per variant tried, for the evolver's multiple-testing total (docs/EVOLUTION.md): its family, the
    pooled trades and R over its runs (the first period only: periods overlap), and p = the two-sided t-test of
    mean R per trade against 0 (None below 2 trades)."""
    from ..analyzer.stats import p_two_sided
    at = datetime.now(UTC).isoformat(timespec="seconds")
    first = job.runs[0].period if job.runs else None
    with (_dir(data) / "variants.jsonl").open("a", encoding="utf-8") as f:
        for (strategy, variant), _ in job.docs.items():
            if variant == "base" or variant.startswith("-"):      # a filter's `-` is the same split as its `+`
                continue
            runs = [rec["runs"].get(r.key) or {} for r in job.runs
                    if r.strategy == strategy and r.variant == variant and r.period == first]
            pool = _pool(runs)
            n, sd = pool["trades"], pool["sd_r"]
            p = p_two_sided(pool["r"] / n / (sd / math.sqrt(n)), n - 1) if n >= 2 and sd else None
            f.write(json.dumps({"at": at, "job": job.id, "hash": job.hash, "family": strategy.split("@")[0],
                                "strategy": strategy, "variant": variant, "period": first, "runs": len(runs),
                                "trades": n, "r": round(pool["r"], 4), "p": None if p is None else round(p, 6)}) + "\n")


def _keeps_daily(job: Job, r: Run) -> bool:
    """A run whose daily R the luck bootstrap reads: a sweep's variant or a filter's `+`, on a luck period."""
    from .luck import PERIODS as LP
    return (job.kind in ("sweep", "filter", "execution") and r.variant != "base" and not r.variant.startswith("-")
            and r.period in LP)


def _save_daily(data: Path, job: Job, rec: dict) -> None:
    """Each variant's daily R per luck period, its tracks summed, into data/research/jobs/daily/<id>-<hash>.json
    (one file per version of the job file: an edited job adds its own, as variants.jsonl counts it again)."""
    from ..evolver.score import combine
    out: dict[tuple[str, str, str], list[dict]] = {}
    for r in job.runs:
        if _keeps_daily(job, r) and "daily" in (rec["runs"].get(r.key) or {}):
            out.setdefault((r.strategy, r.variant, r.period), []).append(
                {int(d): float(v) for d, v in rec["runs"][r.key]["daily"]})
    if not out:
        return
    series = []
    for (strategy, variant, period), parts in out.items():
        s = combine(parts)
        series.append({"strategy": strategy, "variant": variant, "period": period, "tracks": len(parts),
                       "days": list(s), "r": [round(v, 4) for v in s.values()]})
    d = _dir(data) / "daily"
    d.mkdir(parents=True, exist_ok=True)
    tmp = d / f"{job.id}-{job.hash}.tmp"
    tmp.write_text(json.dumps({"job": job.id, "hash": job.hash, "series": series}, separators=(",", ":")),
                   encoding="utf-8")
    os.replace(tmp, d / f"{job.id}-{job.hash}.json")


def _scores(job: Job, rec: dict) -> dict[str, float]:
    """{"strategy|variant|period": swing score} of a sweep's or filter's variants, the base included, their tracks
    summed day by day (the score the better-version switch compares: evolver/score.py); a group with a run lacking
    its daily R has none."""
    from ..evolver.score import combine, score
    parts: dict[str, list[dict] | None] = {}
    for r in job.runs:
        k, x = f"{r.strategy}|{r.variant}|{r.period}", rec["runs"].get(r.key) or {}
        if "daily" not in x:
            parts[k] = None
        elif parts.get(k, []) is not None:
            parts.setdefault(k, []).append({int(d): float(v) for d, v in x["daily"]})
    out = {}
    for k, ps in parts.items():
        sc = score(combine(ps)) if ps else None
        if sc is not None:
            out[k] = round(sc, 2)
    return out


def variant_series(data: Path, period: str) -> dict[str, tuple[str, list[int], list[float]]]:
    """{"<job>-<hash>:family@vN|variant": (family, days, daily R)} of every job variant kept for `period`
    (data/research/jobs/daily/); a file that can't be read is skipped."""
    out = {}
    d = _dir(data) / "daily"
    for f in sorted(d.glob("*.json")) if d.is_dir() else []:
        try:
            doc = json.loads(f.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            continue
        for x in doc.get("series") or []:
            if x.get("period") == period and x.get("days"):
                out[f"{f.stem}:{x['strategy']}|{x['variant']}"] = (str(x["strategy"]).split("@")[0], x["days"], x["r"])
    return out


def _count_meta(data: Path, job: Job, rec: dict) -> None:
    """A metalabel job's `+meta` variant (the trades its model keeps, out of sample) into variants.jsonl, one line
    per strategy, the first period only (as _count_variants)."""
    at = datetime.now(UTC).isoformat(timespec="seconds")
    first = job.runs[0].period if job.runs else None
    with (_dir(data) / "variants.jsonl").open("a", encoding="utf-8") as f:
        for strategy in job.paths:
            m = (rec.get("metalabel") or {}).get(f"{strategy}|{first}") or {}
            k = m.get("kept") or {}
            f.write(json.dumps({"at": at, "job": job.id, "hash": job.hash, "family": strategy.split("@")[0],
                                "strategy": strategy, "variant": "+meta", "period": first, "runs": None,
                                "trades": k.get("n", 0), "r": k.get("r", 0.0), "p": k.get("p")}) + "\n")


# ---------------- a metalabel job's model ----------------
def metalabel_trades(job: Job, runs: dict, strategy: str, period: str) -> list[dict]:
    """Every trade of `strategy` in `period`, its tracks pooled: [{open, exit, r, x (features or None)}]."""
    out = []
    for r in job.runs:
        if r.strategy == strategy and r.period == period:
            out += [{"open": x[0], "exit": x[1], "r": float(x[2]), "x": x[3]}
                    for x in (runs.get(r.key) or {}).get("log") or []]
    return out


def metalabel_results(root: Path, job: Job, rec: dict) -> dict[str, dict]:
    """{"strategy|period": the model judged out of sample (metalabel.evaluate), its numbers and verdict}."""
    from ..analyzer.stats import p_two_sided
    from ..evidence import Sample, gate
    from . import metalabel as ML
    out = {}
    for strat, per in dict.fromkeys((r.strategy, r.period) for r in job.runs):
        runs_ = [r for r in job.runs if r.strategy == strat and r.period == per]
        e = ML.evaluate(metalabel_trades(job, rec["runs"], strat, per), runs_[0].start.isoformat(),
                        runs_[0].end.isoformat())

        def part(ts: list[dict]) -> dict:
            rs = [t["r"] for t in ts]
            m, half = ML.mean_ci(rs, Z)
            sd = statistics.stdev(rs) if len(rs) >= 2 else None
            p = p_two_sided(m / (sd / math.sqrt(len(rs))), len(rs) - 1) if sd else None
            return {"n": len(rs), "r": round(sum(rs), 4), "mean": None if m is None else round(m, 4),
                    "half": None if half is None else round(half, 4), "sd_r": None if sd is None else round(sd, 4),
                    "p": None if p is None else round(p, 6)}
        res = {"n": e["n"], "no_features": e["no_features"], "unjudged": e["unjudged"],
               "all": part(e["kept"] + e["skipped"]), "kept": part(e["kept"]), "skipped": part(e["skipped"]),
               "paths": e["paths"], "beat": e["beat"], "share": e["share"],
               "mean_d": None if e["mean_d"] is None else round(e["mean_d"], 4), "splits": e["splits"]}
        avoid = gate("decide.verdict_avoid", root).test(
            Sample.trades([(t["exit"], t["r"]) for t in e["skipped"]]), record=False) if e["skipped"] else None
        res["screen"] = screened(root, {"trades": res["kept"]["n"], "r": res["kept"]["r"], "sd_r": res["kept"]["sd_r"]})
        res["verdict"] = ("too few to conclude" if e["n"] < MIN_TRADES else
                          "skips nothing: the model expects every trade to earn" if not e["skipped"] else
                          "no help: the skipped trades don't clearly lose" if not avoid else
                          "no help: the skipped trades lose on too few paths" if (e["share"] or 0) <= 0.5 else
                          "no help: the kept trades don't earn either (skipping a loser's trades)" if not res["screen"] else
                          "helps: the skipped trades lose, on most paths")
        out[f"{strat}|{per}"] = res
    return out


def variants_tried(data: Path, family: str | None = None) -> int:
    """Sweep variants tried so far (all, or one family's): the evolver adds them to its FDR total."""
    try:
        rows = [json.loads(x) for x in (_dir(data) / "variants.jsonl").read_text(encoding="utf-8").splitlines()
                if x.strip()]
    except (OSError, ValueError):
        return 0
    return sum(1 for r in rows if family is None or r.get("family") == family)


# ---------------- the answer ----------------
def _ci(s: dict) -> tuple[float | None, float | None]:
    n, sd = s.get("trades") or 0, s.get("sd_r")
    if not n or sd is None:
        return (s["r"] / n if n else None), None
    return s["r"] / n, Z * sd / math.sqrt(n)


def _pool(parts: list[dict]) -> dict:
    """Trades, R, mean and SD over several runs' summaries (the same pooling as the backfill grid)."""
    from .backfill import pooled
    ok = [p for p in parts if "error" not in p]
    n, r = sum(p.get("trades") or 0 for p in ok), sum(p.get("r") or 0.0 for p in ok)
    pool = pooled(ok)
    return {"trades": n, "r": r, "sd_r": pool[2] if pool else None}


def _fmt(s: dict) -> list[str]:
    mean, half = _ci(s)
    return [str(s.get("trades") or 0), f"{s.get('r', 0.0):+.1f}",
            "-" if mean is None else (f"{mean:+.3f} ±{half:.3f}" if half is not None else f"{mean:+.3f}")]


def screened(root: Path, s: dict) -> bool:
    """A pooled result worth a closer look: the gate screen.job (control/evidence.yaml)."""
    n = int(s.get("trades") or 0)
    if not n or s.get("sd_r") is None:
        return False
    from ..evidence import Sample, gate
    return bool(gate("screen.job", root).test(Sample.summary(n, (s.get("r") or 0.0) / n, s["sd_r"]), record=False))


def write_answer(root: Path, job: Job, rec: dict) -> Path:
    runs = rec["runs"]
    groups: dict[tuple[str, str, str], list[dict]] = {}
    for r in job.runs:
        groups.setdefault((r.strategy, r.variant, r.period), []).append(runs.get(r.key) or {"error": "missing"})
    errors = sum(1 for x in runs.values() if "error" in x)
    swept = list(dict.fromkeys(kv.split("=")[0] for (_, v) in job.docs if v != "base" for kv in v.split(","))) \
        if job.kind == "sweep" else []

    def label(strategy: str, variant: str) -> str:                  # the version's own values, next to "base"
        if variant != "base" or not swept:
            return variant
        ps = job.docs[(strategy, "base")].get("params") or {}
        return "base (" + ",".join(f"{k}={ps.get(k)}" for k in swept) + ")"
    tried = sum(1 for (_, v) in job.docs if v != "base")
    lines = [f"# JOB {job.id} | {job.kind} | {', '.join(job.paths)} | {rec.get('finished_at', '')[:16].replace('T', ' ')} UTC"
             f" | {len(job.runs)} runs in {rec.get('seconds', 0):.0f}s" + (f" | {errors} failed" if errors else ""),
             f"Q: {job.question or '(no question given)'}",
             "read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; "
             "`screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); "
             f"`n<{MIN_TRADES}` = too few trades to conclude anything; `!` = data warning; every period ends where "
             "the holdout begins."]
    if job.costs:
        lines.append("costs stressed (over config/costs.yaml): " + "; ".join(
            f"{sym} " + ", ".join(f"{k} {v:g}" for k, v in vals.items()) for sym, vals in job.costs.items()))
    if job.kind == "filter":
        lines.append("filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its "
                     "negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter "
                     "helps when + beats base and - is below it, both by more than the intervals; every + variant is "
                     "counted for the evolver's FDR (data/research/jobs/variants.jsonl).")
    if job.kind == "placebo":
        lines.append("placebo: `flip` = the same signals traded the other way, the same stop and target distances; the "
                     "table below draws the direction at random per signal. p = the share of random directions doing at "
                     f"least as well as the real one: p <= {PLACEBO_P} = the direction beats a coin; above it the result "
                     "comes from when the version trades, not which way.")
    if job.kind == "metalabel":
        lines.append("metalabel: a shallow model (bagged depth-2 trees on R) learns from each trade's features when it "
                     "opened which trades to skip (research/metalabel.py); every trade is judged once by a model "
                     "trained on the other 5 of 6 time groups, purged and embargoed. `kept` = the trades it takes, "
                     "`skipped` = the ones it would skip; `paths` = the CPCV paths (every 2 of 6 groups) on which the "
                     "kept trades' total R beats all the trades'. It helps when the skipped trades lose beyond the "
                     "noise (decide.verdict_avoid) on most paths and the kept trades earn (screen ✓); `+meta` is "
                     "counted for the evolver's FDR.")
    if job.kind == "sweep":
        lines.append(f"tried {tried} variants besides the version itself: the best of {tried + 1} flatters itself "
                     "(counted for the evolver's FDR in data/research/jobs/variants.jsonl); a difference inside "
                     "the intervals is noise.")
    if job.kind == "execution":
        lines.append(f"execution: each variant is the version with every entry a limit at the signal price (`limit <k>t "
                     "<n>b <then>`: k points better than the market order would pay, waiting n bars, then a market "
                     "order or no trade); a touch is no fill. Its trades pair with the version's by signal: `saved` = "
                     "the R a trade saved on the signals both traded, `missed` = the version's R on the signals the "
                     f"variant never traded. Every variant is counted for the evolver's FDR ({tried} here); a winner "
                     "becomes a version only by the better-version switch (results/EXECUTION.md).")
    scores = rec.get("scores") if job.kind in ("sweep", "filter", "execution") else None
    if scores is not None:
        lines.append("score = the swing score of the variant's tracks together, total R ÷ (sd of daily R × √days): the "
                     "measure the better-version switch compares (CLAUDE.md task F); a version wins on a higher score, "
                     "not a higher mean, so a filter whose + scores below base removes trades that still pay.")
    lines += ["", "## By " + ("variant" if job.kind != "backtest" else "strategy") + " and period (tracks pooled)",
              "| strategy | variant | period | N | R | mean R/tr ±90% | " + ("score | " if scores is not None else "")
              + "note |", "|---|---|---|---|---|---|---|" + ("---|" if scores is not None else "")]
    for (strat, var, per), parts in groups.items():
        p = _pool(parts)
        note = [f"n<{MIN_TRADES}"] if p["trades"] < MIN_TRADES else []
        if screened(root, p):
            note.append("screen ✓")
        sc = "" if scores is None else (f" {scores[k]:+.2f} |" if (k := f"{strat}|{var}|{per}") in scores else " - |")
        lines.append(f"| {strat} | {label(strat, var)} | {per} | " + " | ".join(_fmt(p)) + f" |{sc} {' '.join(note)} |")
    if job.kind == "placebo":
        from ..evidence.stats import direction_placebo
        lines += ["", f"## Placebo: the direction drawn at random ({job.draws} draws a row, tracks pooled)",
                  "| strategy | period | signals paired | real mean R | flipped mean R | random median | random 95% | p | verdict |",
                  "|---|---|---|---|---|---|---|---|---|"]
        for strat, per in dict.fromkeys((r.strategy, r.period) for r in job.runs):
            pairs, only_a, only_b = placebo_pairs(job, runs, strat, per)
            t = direction_placebo(pairs, job.draws)
            if not t["n"]:
                lines.append(f"| {strat} | {per} | 0 | - | - | - | - | - | no trades to pair |")
                continue
            verdict = ("too few to conclude" if t["n"] < MIN_TRADES else
                       "beats the placebo" if t["p"] <= PLACEBO_P else "no better than a random direction")
            if (only_a + only_b) > 0.2 * (2 * t["n"] + only_a + only_b):
                verdict += "; weak pairing: over 20% of trades unpaired (positions block later signals)"
            extra = f" ({only_a} + {only_b} unpaired)" if only_a or only_b else ""
            lines.append(f"| {strat} | {per} | {t['n']}{extra} | {t['real']:+.3f} | {t['flipped']:+.3f} | "
                         f"{t['median']:+.3f} | {t['p95']:+.3f} | {t['p']:.3f} | {verdict} |")
        if job.timing:                                          # rows named `<strategy> (timing)`: candidates.gates
            from ..evidence.stats import timing_placebo         # reads only the direction table's rows
            lines += ["", f"## Timing: the version against entries at any moment its filters allow ({job.draws} draws a row)",
                      "`anytime` = the version entering at market whenever it is flat and its filters pass (the same "
                      "filters, stop, target and exits); each draw takes as many `anytime` trades per track as the "
                      f"version took. p <= {PLACEBO_P} = its trigger picks better moments than any moment; above it the "
                      "result is the filters' (a trend, a drift), not the trigger's. A stop at a price level (the band's "
                      "mid-line, the 4-bar low) puts both on one unit, the version's median 1R on each track (an anytime "
                      "entry beside the level would otherwise win or lose tens of R).",
                      "| strategy | period | trades | anytime pool | real mean R | anytime mean R | random median | random 95% | p | verdict |",
                      "|---|---|---|---|---|---|---|---|---|---|"]
            for strat, per in dict.fromkeys((r.strategy, r.period) for r in job.runs):
                t = timing_placebo(*timing_samples(job, runs, strat, per), draws=job.draws)
                if not t["n"]:
                    lines.append(f"| {strat} (timing) | {per} | 0 | {t['pool']} | - | - | - | - | - | no trades to compare |")
                    continue
                lines.append(f"| {strat} (timing) | {per} | {t['n']} | {t['pool']} | {t['real']:+.3f} | "
                             f"{t['anytime']:+.3f} | {t['median']:+.3f} | {t['p95']:+.3f} | {t['p']:.3f} | "
                             f"{_timing_verdict(t)} |")
    if job.kind == "metalabel":
        lines += ["", "## Meta-label model: out of sample (tracks pooled)",
                  "| strategy | period | trades | all mean R ±90% | kept N | kept mean R ±90% | skipped N | "
                  "skipped mean R ±90% | R added | paths better | verdict |", "|---|---|---|---|---|---|---|---|---|---|---|"]
        for key, m in (rec.get("metalabel") or {}).items():
            strat, per = key.split("|", 1)
            f = lambda p: "-" if p["mean"] is None else f"{p['mean']:+.3f}" + (f" ±{p['half']:.3f}" if p["half"] is not None else "")  # noqa: E731
            extra = "".join([f" ({m['unjudged']} unjudged)" if m["unjudged"] else "",
                             f" ({m['no_features']} without history)" if m["no_features"] else ""])
            lines.append(f"| {strat} | {per} | {m['n']}{extra} | {f(m['all'])} | {m['kept']['n']} | {f(m['kept'])}"
                         f"{' screen ✓' if m['screen'] else ''} | {m['skipped']['n']} | {f(m['skipped'])} | "
                         f"{-m['skipped']['r']:+.1f} | {m['beat']}/{m['paths']} | {m['verdict']} |")
            if m["splits"]:
                lines.append("| | | reads: " + ", ".join(f"{k} {v}" for k, v in list(m["splits"].items())[:5])
                             + " | | | | | | | | |")
    if job.kind == "execution":
        ex = rec.get("execution") or {}
        lines += ["", "## Execution: each limit entry against the version's own (tracks pooled)",
                  "| strategy | variant | period | paired | saved R/tr ±90% | missed | missed mean R ±90% | extra | "
                  "limits filled / to market / missed | score vs base |", "|---|---|---|---|---|---|---|---|---|---|"]
        base = {(x["strategy"], x["period"]): x.get("score") for x in ex.get("rows") or [] if x["variant"] == "base"}
        for x in ex.get("rows") or []:
            if x["variant"] == "base":
                continue
            f = lambda m, h: "-" if m is None else f"{m:+.3f}" + (f" ±{h:.3f}" if h is not None else "")  # noqa: E731
            b, sc = base.get((x["strategy"], x["period"])), x.get("score")
            vs = "-" if b is None or sc is None else f"{sc - b:+.2f}"
            lim = x.get("limits") or {}
            lines.append(f"| {x['strategy']} | {x['variant']} | {x['period']} | {x['paired']} | "
                         f"{f(x['saved'], x['saved_half'])} | {x['missed']} | {f(x['missed_mean'], x['missed_half'])} | "
                         f"{x['extra']} | {lim.get('filled', 0)} / {lim.get('to_market', 0)} / {lim.get('missed', 0)} | {vs} |")
        lines.append("")
        for strat, pick in (ex.get("best") or {}).items():
            lines.append(f"best for {strat}: " + (f"**{pick['variant']}** (its swing score beats the version's by "
                                                  f"{pick['gain']:+.2f} or more in every period)" if pick.get("variant")
                                                  else "none: no limit entry beats the version's own in every period"))
    lines += ["", "## Runs", "| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |",
              "|---|---|---|---|---|---|---|---|---|---|---|"]
    for r in job.runs:
        s = runs.get(r.key) or {"error": "missing"}
        if "error" in s:
            lines.append(f"| {r.strategy} | {label(r.strategy, r.variant)} | {r.symbol} | {r.tf} | {r.period} | - | - | - | - | - | "
                         f"failed: {s['error'][:120]} |")
            continue
        note = ([f"n<{MIN_TRADES}"] if s["trades"] < MIN_TRADES else []) + (["!"] if s.get("data_warning") else [])
        lines.append(f"| {r.strategy} | {label(r.strategy, r.variant)} | {r.symbol} | {r.tf} | {r.period} | " + " | ".join(_fmt(s))
                     + f" | {s.get('pf') if s.get('pf') is not None else '-'} | {s.get('max_dd_r', 0):.1f} | {' '.join(note)} |")
    warns = [f"- {r.key}: {runs[r.key]['data_warning']}" for r in job.runs if (runs.get(r.key) or {}).get("data_warning")]
    if warns:
        lines += ["", "Data warnings:", *warns]
    return _write(root, job.id, "\n".join(lines) + "\n")


def summary(root: Path, job: Job, rec: dict, most: int = 6) -> str:
    """The answer in one line, for the knowledge rules the job tests: a placebo's verdict per strategy and period,
    else each strategy x variant x period pooled (mean R per trade ±90%, trades, `screen ✓`)."""
    runs = rec["runs"]
    parts = []
    if job.kind == "placebo":
        from ..evidence.stats import direction_placebo
        for strat, per in dict.fromkeys((r.strategy, r.period) for r in job.runs):
            pairs, _, _ = placebo_pairs(job, runs, strat, per)
            t = direction_placebo(pairs, job.draws)
            if not t["n"]:
                parts.append(f"{strat} {per}: no trades to pair")
                continue
            verdict = ("too few to conclude" if t["n"] < MIN_TRADES else
                       "beats the placebo" if t["p"] <= PLACEBO_P else "no better than a random direction")
            parts.append(f"{strat} {per}: {verdict} (p {t['p']:.3f}, {t['n']} signals)")
            if job.timing:
                from ..evidence.stats import timing_placebo
                tt = timing_placebo(*timing_samples(job, runs, strat, per), draws=job.draws)
                if tt["n"]:
                    parts[-1] += f", timing: {_timing_verdict(tt)} (p {tt['p']:.3f})"
    elif job.kind == "execution":
        for strat, pick in ((rec.get("execution") or {}).get("best") or {}).items():
            parts.append(f"{strat}: " + (f"best entry {pick['variant']} (score +{pick['gain']:.2f} or more in every "
                                         "period)" if pick.get("variant") else "no limit entry beats its own"))
    elif job.kind == "metalabel":
        for key, m in (rec.get("metalabel") or {}).items():
            strat, per = key.split("|", 1)
            parts.append(f"{strat} {per}: meta-label {m['verdict']} (skips {m['skipped']['n']} of {m['n']}, "
                         f"R added {-m['skipped']['r']:+.1f}, {m['beat']}/{m['paths']} paths)")
    else:
        groups: dict[tuple[str, str, str], list[dict]] = {}
        for r in job.runs:
            groups.setdefault((r.strategy, r.variant, r.period), []).append(runs.get(r.key) or {"error": "missing"})
        for (strat, var, per), g in groups.items():
            p = _pool(g)
            mean, half = _ci(p) if p["trades"] else (None, None)
            num = "no trades" if mean is None else f"{mean:+.3f}" + (f" ±{half:.3f}" if half is not None else "") + "R/tr"
            note = (f" n<{MIN_TRADES}" if p["trades"] < MIN_TRADES else "") + (" screen ✓" if screened(root, p) else "")
            parts.append(f"{strat} {var} {per}: {num}, {p['trades']} trades{note}")
    more = f"; … {len(parts) - most} more" if len(parts) > most else ""
    return "; ".join(parts[:most]) + more


def write_refused(root: Path, jid: str, reason: str) -> Path:
    return _write(root, jid, f"# JOB {jid} | REFUSED | {datetime.now(UTC):%Y-%m-%d %H:%M} UTC\n"
                             f"reason: {reason}\nFix control/jobs/{jid}.yaml; the job runs again once the file changes.\n")


def _write(root: Path, jid: str, text: str) -> Path:
    p = Path(root) / "results" / "jobs" / f"{jid}.md"
    p.parent.mkdir(parents=True, exist_ok=True)
    tmp = p.with_suffix(".tmp")
    tmp.write_text(text, encoding="utf-8")
    os.replace(tmp, p)
    return p
