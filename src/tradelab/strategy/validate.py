"""`tradelab validate`: check TSF files before anything runs them (STRATEGY_FORMAT.md §6).

Checks, in order: the schema and meta rules, symbols and timeframes, session and holding limits, the
evolution search space, every expression on every track (after overrides), then a run on synthetic bars
(runtime errors), the mirror test (asymmetric long/short rules), and the file's own `examples`.

A `python:` block is compiled but never executed unless run_python=True (files in strategies/_inbox/
come from other people and are reviewed first); without it the synthetic run, the mirror test and the
examples are skipped for that file, with a note.
"""
from __future__ import annotations

import math
import re
import subprocess
from dataclasses import dataclass, field
from pathlib import Path
from zoneinfo import ZoneInfo

import numpy as np
import yaml

from ..broker.base import TF_MINUTES
from .engine import SIDES, InsufficientData, Track
from .expr import Env, ExprError, NAN, symbol_refs, truth
from .manage import Rounding
from .mirror import mirror_test
from .pyblock import PyBlock, PyError
from .series import DAYS, parse_duration, parse_hm, split_key
from .orders import entry_orders
from .spec import (ALL_TFS, OVERRIDABLE, OVERRIDE_KEY, RESERVED_TOP, TOP_10, TOP_11, TRADING_TFS, VERSIONS, SpecError, load,
                   track_doc, tracks)
from . import drop as D
from . import params as P
from . import synthetic

ID = re.compile(r"^[a-z0-9_]+$")
SHADOW = ("static_bracket", "no_manage", "no_be", "no_trailing")
OBJECTIVES = ("expectancy_r", "profit_factor", "sharpe_r")
ORIGINS = ("human", "lab", "fork", "specialize", "invert", "formation", "harvester", "evolver")   # meta.lineage.origin
                                                                      # (invert: I-012, T-22; evolver: the climb, T-69)
# "formation" = a strategy the Lab wrote from a formation's verdict (formations/to_strategy.py, T-72);
# "harvester" = a free research agent's draft the Lab imported (research/intake.py, T-64)
CLOSE_KEYS = ("stop_loss", "take_profit", "break_even", "trailing", "exit_when", "time_exit", "time_exit_bars",
              "manage")                                               # what engine.Track reads from close:
CLOSE_ALIAS = {"breakeven": "break_even", "exit": "exit_when", "target": "take_profit", "trail": "trailing",
               "tp": "take_profit", "sl": "stop_loss"}               # the names drafts write instead


@dataclass
class Issue:
    code: str
    message: str
    path: str = ""
    level: str = "error"                  # error | warning | note

    def __str__(self) -> str:
        where = f" [{self.path}]" if self.path else ""
        return f"{self.level.upper():7s} {self.code}{where}: {self.message}"


@dataclass
class Report:
    file: str
    strategy: str = ""
    issues: list[Issue] = field(default_factory=list)

    @property
    def errors(self) -> list[Issue]:
        return [i for i in self.issues if i.level == "error"]

    @property
    def ok(self) -> bool:
        return not self.errors

    def add(self, code, message, path="", level="error"):
        if not any(i.code == code and i.message == message for i in self.issues):
            self.issues.append(Issue(code, message, path, level))


# ---------------- helpers ----------------
def _root_of(path: Path) -> Path:
    for p in [path.parent, *path.parents]:
        if (p / "config" / "symbol_groups.yaml").exists():
            return p
    return Path.cwd()


def _yaml(p: Path) -> dict:
    try:
        return yaml.safe_load(p.read_text(encoding="utf-8")) or {}
    except (OSError, yaml.YAMLError):
        return {}


def known_symbols(root: Path, broker: str | None = None) -> tuple[set[str], set[str]]:
    """(symbols mapped by the broker(s), every symbol any config knows)."""
    mapped, known = set(), set()
    for g in (_yaml(root / "config/symbol_groups.yaml").get("groups") or {}).values():
        known |= set(g.get("symbols") or [])
    for f in (root / "config/brokers").glob("*.yaml"):
        cfg = _yaml(f)
        syms = set((cfg.get("symbols") or {}).keys())
        known |= syms | set((cfg.get("unavailable") or {}).keys())
        if broker is None or f.stem == broker:
            mapped |= syms
    return mapped, known


def groups(root: Path) -> dict:
    return _yaml(root / "config/symbol_groups.yaml").get("groups") or {}


# ---------------- the checks ----------------
def validate_file(path, broker: str | None = None, run_python: bool = False, days: int = 20,
                  root: Path | None = None) -> Report:
    path = Path(path)
    rep = Report(str(path))
    try:
        doc = load(path)
    except (OSError, SpecError) as e:
        rep.add(getattr(e, "code", "E_SCHEMA"), str(e))
        return rep
    root = root or _root_of(path.resolve())
    meta = doc.get("meta") or {}
    rep.strategy = f"{meta.get('id')}@v{meta.get('version')}"
    ver = str(doc.get("tsf", ""))
    if ver not in VERSIONS:
        rep.add("E_SCHEMA", f'tsf: must be one of {", ".join(VERSIONS)} (quoted, e.g. tsf: "1.1"), not {doc.get("tsf")!r}', "tsf")
    for k in doc:
        if k in RESERVED_TOP:
            rep.add("E_NOT_SUPPORTED", RESERVED_TOP[k], k)
        elif k in TOP_11 and ver == "1.0":
            rep.add("E_SCHEMA", f'{k}: is TSF 1.1; set tsf: "1.1"', k)
        elif k not in TOP_10 + TOP_11:
            rep.add("E_SCHEMA", f"unknown section {k}:", k)
    _meta(rep, doc, path, root)
    _version_taken(rep, doc, path, root)
    _market(rep, doc, root, broker)
    _session(rep, doc)
    _evolution(rep, doc, ver)
    _tunable_exits(rep, doc)
    _close_keys(rep, doc)
    _constant_price(rep, doc)
    _overrides(rep, doc)
    _v11(rep, doc)
    code = doc.get("python")
    if code:
        try:
            PyBlock(code, rep.strategy)
        except PyError as e:
            rep.add("E_PY_SYNTAX", str(e), "python")
    _times(rep, doc)
    # every track, after its overrides
    trs = tracks(doc)
    compiled = []
    for sym, tf in trs:
        try:
            _, digits, point, pip = synthetic.units(sym)
            t = Track(doc, sym, tf, point=point, pip=pip, digits=digits)
            orders = entry_orders(track_doc(doc, sym, tf), t, passive_ok=True)   # as the backtester reads them
            if any(o.get("passive") for o in orders.values()):
                rep.add("N_PASSIVE_LIMIT", "a limit at the signal price is backtested only: the Trader doesn't place "
                        "it yet (T-160), so this file can't trade", "open", level="note")
            compiled.append(t)
        except SpecError as e:
            rep.add(e.code, e.message, e.path)
        except (ValueError, TypeError, KeyError) as e:
            rep.add("E_SCHEMA", f"{sym}@{tf}: {e}")
    if rep.errors or not compiled:
        return rep
    if code and not run_python:
        rep.add("N_PYTHON", "has a python: block, so the synthetic run, mirror test and examples were skipped "
                "(review the code, then run with --run-python)", "python", level="note")
        return rep
    _synthetic_run(rep, doc, compiled, days)
    if not rep.errors:
        _examples(rep, doc, compiled[0])
    return rep


def taken_on_main(root: Path, rel: str, pattern: str | None = None) -> list[str] | None:
    """Files on origin/main that already hold `rel` (or match `pattern`), when `rel` is new in this working tree.

    None: nothing to check (no git, no origin/main, or `rel` is tracked here, i.e. an edit). The check never fetches."""
    def git(*a):
        try:
            return subprocess.run(["git", "-C", str(root), *a], capture_output=True, text=True, timeout=20)
        except (OSError, subprocess.SubprocessError):
            return None
    tracked, tree = git("ls-files", "--error-unmatch", "--", rel), git("ls-tree", "-r", "--name-only", "origin/main")
    if tracked is None or tree is None or tracked.returncode == 0 or tree.returncode != 0:
        return None
    return [n for n in tree.stdout.splitlines() if n == rel or (pattern and re.fullmatch(pattern, n))]


def _version_taken(rep, doc, path: Path, root):
    """E_VERSION_TAKEN: a new vN file whose family + version origin/main already holds (T-183)."""
    meta = doc.get("meta") or {}
    mid, ver = meta.get("id"), meta.get("version")
    if not isinstance(mid, str) or not isinstance(ver, int) or isinstance(ver, bool):
        return
    try:
        rel = path.resolve().relative_to(Path(root).resolve()).as_posix()
    except ValueError:
        return
    hits = taken_on_main(Path(root), rel, rf"strategies/(archive/)?{re.escape(mid)}/v{ver}\.tsf\.yaml")
    if not hits:
        return
    names = taken_on_main_names(Path(root), mid)
    nxt = max([ver] + names) + 1
    rep.add("E_VERSION_TAKEN", f"v{ver} of {mid} exists on main ({hits[0]}): take v{nxt}", "meta.version")


def taken_on_main_names(root: Path, mid: str) -> list[int]:
    """The version numbers of a family on origin/main (library and archive)."""
    try:
        out = subprocess.run(["git", "-C", str(root), "ls-tree", "-r", "--name-only", "origin/main"],
                             capture_output=True, text=True, timeout=20).stdout
    except (OSError, subprocess.SubprocessError):
        return []
    return [int(m.group(1)) for n in out.splitlines()
            if (m := re.fullmatch(rf"strategies/(?:archive/)?{re.escape(mid)}/v(\d+)\.tsf\.yaml", n))]


def _meta(rep, doc, path: Path, root):
    meta = doc.get("meta")
    if not isinstance(meta, dict):
        rep.add("E_SCHEMA", "meta: is required", "meta")
        return
    mid, ver = meta.get("id"), meta.get("version")
    if not isinstance(mid, str) or not ID.match(mid):
        rep.add("E_SCHEMA", "meta.id must be lowercase letters, digits and _", "meta.id")
    if not isinstance(ver, int) or isinstance(ver, bool) or ver < 1:
        rep.add("E_SCHEMA", "meta.version must be a whole number >= 1", "meta.version")
    in_lib = path.parent.parent.name == "strategies" and path.parent.name != "_inbox"
    if in_lib and mid and path.parent.name != mid:
        rep.add("E_SCHEMA", f"meta.id {mid!r} must equal the folder name {path.parent.name!r}", "meta.id")
    if in_lib and isinstance(ver, int) and path.name != f"v{ver}.tsf.yaml":
        rep.add("E_SCHEMA", f"file name must be v{ver}.tsf.yaml", "meta.version")
    lin = meta.get("lineage") or {}
    origin = lin.get("origin") if isinstance(lin, dict) else None
    if origin is not None and origin not in ORIGINS:
        rep.add("E_SCHEMA", f"meta.lineage.origin must be one of {', '.join(ORIGINS)}", "meta.lineage.origin")
    inverted = origin == "invert"
    if inverted:                                                 # I-012: <parent family>_inv, the parent named
        parent = str(lin.get("parent") or "")
        if not re.fullmatch(r"[a-z0-9_]+@v\d+", parent):
            rep.add("E_SCHEMA", "an inverted strategy names its parent: lineage.parent: <family>@v<N>", "meta.lineage.parent")
        elif mid and mid != parent.split("@")[0] + "_inv":
            rep.add("E_SCHEMA", f"an inverted strategy's id must be <parent family>_inv: expected "
                                f"{parent.split('@')[0]}_inv", "meta.id")
    _one_change(rep, doc, mid, lin, origin, root)
    _drop(rep, doc, mid, lin, root)
    scope = meta.get("scope")
    first = str(meta.get("description") or "").strip().splitlines()[0] if meta.get("description") else ""
    if not isinstance(scope, dict) or scope.get("type") not in ("general", "adjusted"):
        rep.add("E_SCOPE", "meta.scope.type must be general or adjusted", "meta.scope")
        return
    syms = list((doc.get("market") or {}).get("symbols") or [])
    if scope["type"] == "general":
        if not first.startswith("[GENERAL] Works on:"):
            rep.add("E_SCOPE", "the description must start with [GENERAL] Works on: ...", "meta.description")
    else:
        af = scope.get("adjusted_for") or {}
        allowed = list(af.get("symbols") or [])
        if not first.startswith("[ADJUSTED:"):
            rep.add("E_SCOPE", "the description must start with [ADJUSTED: <group or symbol> (<symbols>)] Based on <base>.",
                    "meta.description")
        extra = [s for s in syms if s not in allowed]
        if extra:
            rep.add("E_SCOPE_SYMBOLS", f"trades {extra}, which aren't in scope.adjusted_for.symbols", "market.symbols")
        base = str(scope.get("base") or "")
        tag = af.get("group") or (allowed[0].lower() if len(allowed) == 1 else None)
        want = f"{base.split('@')[0]}_{tag}"
        if inverted:
            want += "_inv"                                       # an inverted adjusted family: <base>_<tag>_inv
        if base and tag and mid and mid != want:
            rep.add("E_SCOPE_SYMBOLS", f"an adjusted id must be <base>_<tag>: expected {want}", "meta.id")
        if af.get("group") and af["group"] not in groups(root):
            rep.add("E_SCOPE_SYMBOLS", f"unknown group {af['group']!r} (config/symbol_groups.yaml)", "meta.scope")


def _one_change(rep, doc, mid, lin, origin, root) -> None:
    """A hand-made version of a family (origin lab or human; owner, 2026-10-07): one real change, and the parent's
    markets, so it compares like for like with its parent. Two ideas are two versions; new symbols or timeframes
    are a new family. Warnings, so `tradelab validate` shows them before the file is committed. Not for the
    evolver's climb (origin evolver, T-69): its version is a chain of steps, each measured on its own (lineage)."""
    if origin not in ("lab", "human") or not isinstance(lin, dict):
        return
    parent = str(lin.get("parent") or "")
    m = re.fullmatch(r"([a-z0-9_]+)@v(\d+)", parent)
    if not m or m[1] != mid:                                     # a new family built on another one: free to differ
        return
    sides = re.compile(r"\b(long|short)\b")                     # a rule and its mirror on the other side: one change
    ideas = {sides.sub("side", str((c or {}).get("path", c))) for c in lin.get("changes") or []}
    if len(ideas) > 1:
        rep.add("W_ONE_CHANGE", f"{len(ideas)} changes from {parent}: one version per change, each from the "
                "same parent, so each one's effect can be measured (INVENTOR.md)", "meta.lineage.changes", level="warning")
    pf = Path(root) / "strategies" / m[1] / f"v{m[2]}.tsf.yaml"
    try:
        pm = (yaml.safe_load(pf.read_text(encoding="utf-8")) or {}).get("market") or {}
    except (OSError, yaml.YAMLError):
        return
    mine = doc.get("market") or {}
    for key in ("symbols", "timeframes"):
        if sorted(mine.get(key) or []) != sorted(pm.get(key) or []):
            rep.add("W_SAME_MARKETS", f"market.{key} differ from {parent}'s: a version trades its parent's markets, so "
                    "it compares like for like; new markets are a new family (INVENTOR.md)", f"market.{key}",
                    level="warning")


def _drop(rep, doc, mid, lin, root) -> None:
    """A version may drop a track its parent trades (`market.avoid`) only when the parent's own history proves the
    track below 0 on 3Y, 5Y and 10Y (strategy/drop.py), and the drop is its only change (owner, 2026-10-15)."""
    if not isinstance(lin, dict):
        return
    parent = str(lin.get("parent") or "")
    m = re.fullmatch(r"([a-z0-9_]+)@v(\d+)", parent)
    if not m or m[1] != mid:
        return
    try:
        pdoc = yaml.safe_load((Path(root) / "strategies" / m[1] / f"v{m[2]}.tsf.yaml").read_text(encoding="utf-8")) or {}
    except (OSError, yaml.YAMLError):
        return
    lost = [t for t in D.tracks(pdoc.get("market")) if t not in D.tracks(doc.get("market"))]
    if lost:
        rep.add("E_DROP_ONLY", f"a version can't bring back a track its parent avoids: {', '.join(lost)}", "market.avoid")
    new = D.added(doc, pdoc)
    if not new:
        return
    changes = [c for c in lin.get("changes") or [] if isinstance(c, dict)]
    others = [str(c.get("path")) for c in changes if c.get("path") != "market.avoid"]
    if others:
        rep.add("E_DROP_ONLY", f"a market drop is the version's only change (also {', '.join(others)})",
                "meta.lineage.changes")
    if not any(c.get("path") == "market.avoid" for c in changes):
        rep.add("E_DROP_ONLY", "name the drop in lineage.changes: {path: market.avoid, from: [...], to: [...]}",
                "meta.lineage.changes")
    pm = pdoc.get("market") or {}
    symbols, tfs = set(pm.get("symbols") or []), set(pm.get("timeframes") or [pm.get("timeframe")])
    rows = D.evidence(root)
    for t in new:
        sym, _, tf = t.partition("@")
        if sym not in symbols or tf not in tfs:
            rep.add("E_DROP_TRACK", f"{t} isn't a track of {parent}", "market.avoid")
            continue
        why = D.judge(rows, parent, t)
        if why:
            rep.add("E_DROP_EVIDENCE", f"{t} isn't proven bad on {parent} (results/data/backtests.csv): "
                    + "; ".join(why), "market.avoid")


def _market(rep, doc, root, broker):
    m = doc.get("market")
    if not isinstance(m, dict) or not m.get("symbols"):
        rep.add("E_SCHEMA", "market.symbols is required", "market.symbols")
        return
    tfs = m.get("timeframes") or ([m["timeframe"]] if m.get("timeframe") else [])
    if not tfs:
        rep.add("E_SCHEMA", "market.timeframes is required", "market.timeframes")
    for tf in tfs:
        if tf not in TRADING_TFS:
            rep.add("E_SCHEMA", f"trading timeframe {tf!r} must be one of {', '.join(TRADING_TFS)}", "market.timeframes")
    for tf in m.get("context_timeframes") or []:
        if tf not in ALL_TFS:
            rep.add("E_SCHEMA", f"context timeframe {tf!r} must be one of {', '.join(ALL_TFS)}", "market.context_timeframes")
    mapped, known = known_symbols(root, broker)
    for s in m["symbols"]:
        if s not in known:
            rep.add("E_SYMBOL_MAP", f"{s} isn't a known logical symbol (config/symbol_groups.yaml, config/brokers/)", "market.symbols")
        elif s not in mapped:
            rep.add("E_SYMBOL_MAP", f"{s} isn't mapped for {'broker ' + broker if broker else 'any broker'}", "market.symbols")
    # E_TF_ORDER: a context timeframe (tf:) smaller than a trading timeframe would read bars from inside the bar
    smallest = min((TF_MINUTES[t] for t in tfs if t in TF_MINUTES), default=0)
    for name, spec in (doc.get("indicators") or {}).items():
        if not isinstance(spec, dict):
            continue
        for tf in spec.get("tfs") or ([spec["tf"]] if spec.get("tf") else []):
            if tf not in ALL_TFS:
                rep.add("E_SCHEMA", f"indicator {name}: unknown timeframe {tf!r}", f"indicators.{name}")
            elif TF_MINUTES[tf] < smallest:
                rep.add("E_TF_ORDER", f"indicator {name} uses {tf}, smaller than a trading timeframe", f"indicators.{name}")
            elif tf not in (m.get("context_timeframes") or []) and tf not in tfs:
                rep.add("E_SCHEMA", f"indicator {name} uses {tf}: add it to market.context_timeframes", f"indicators.{name}")
        sym = spec.get("symbol")
        if sym is not None and (not isinstance(sym, str) or sym not in known):
            rep.add("E_SYMBOL_MAP", f"indicator {name}: symbol {sym!r} isn't a known logical symbol", f"indicators.{name}")
        if spec.get("fn") == "sentiment":
            rep.add("W_LIVE_DATA", f"indicator {name} reads the crowd's mood from results/data/sentiment.csv, which the "
                    "Trader doesn't have: it is unknown there, so this rule tests in the Lab but never trades yet",
                    f"indicators.{name}", "warning")
        if spec.get("fn") == "vix":
            rep.add("W_LIVE_DATA", f"indicator {name} reads Cboe's volatility indexes from results/data/vix.csv, which "
                    "the Trader doesn't have: it is unknown there, so this rule tests in the Lab but never trades yet",
                    f"indicators.{name}", "warning")


    others = symbol_refs(doc) | {str(sp["symbol"]) for sp in (doc.get("indicators") or {}).values()
                                 if isinstance(sp, dict) and sp.get("symbol")}
    for s in sorted(symbol_refs(doc) - set(known)):
        rep.add("E_SYMBOL_MAP", f"{s} (in an expression) isn't a known logical symbol", "")
    others -= set(m["symbols"]) if len(m["symbols"]) == 1 else set()
    if others:
        rep.add("W_OTHER_SYMBOL", f"reads {', '.join(sorted(others))}'s bars: the backtest has them, the Trader doesn't "
                "yet, so this rule tests in the Lab but never trades", "", "warning")


def _session(rep, doc):
    s = doc.get("session") or {}
    tz = s.get("timezone")
    if not tz:
        rep.add("E_SCHEMA", "session.timezone is required (an IANA zone like Europe/London)", "session.timezone")
    else:
        try:
            ZoneInfo(str(tz))
        except Exception:                                                     # noqa: BLE001
            rep.add("E_SCHEMA", f"unknown time zone {tz!r}", "session.timezone")
    for d in s.get("days") or []:
        if d not in DAYS:
            rep.add("E_SCHEMA", f"unknown day {d!r} (mon tue wed thu fri sat sun)", "session.days")
    for w in s.get("entry_windows") or []:
        try:
            parse_hm(w[0]), parse_hm(w[1])
        except (ValueError, TypeError, IndexError):
            rep.add("E_SCHEMA", f"entry window {w!r} must be [\"HH:MM\", \"HH:MM\"]", "session.entry_windows")
    fl = s.get("flatten")
    at = fl.get("at") if isinstance(fl, dict) else None
    if at:
        try:
            parse_hm(at)
        except ValueError as e:
            rep.add("E_SCHEMA", str(e), "session.flatten.at")
    if s.get("max_hold"):
        try:
            parse_duration(_param(doc, s["max_hold"]))
        except ValueError as e:
            rep.add("E_SCHEMA", str(e), "session.max_hold")
    weekend = isinstance(fl, dict) and fl.get("before_weekend")
    if not at and not s.get("max_hold") and not s.get("max_hold_bars") and not weekend:
        rep.add("E_HOLD_FOREVER", "set flatten.at, max_hold or flatten.before_weekend so nothing is held forever", "session")


def _param(doc, v):
    if isinstance(v, str) and v.startswith("$"):
        return (doc.get("params") or {}).get(v[1:], v)
    return v


def _evolution(rep, doc, ver: str = "1.2"):
    ev = doc.get("evolution")
    if not ev:
        return
    params = doc.get("params") or {}
    if ver in ("1.0", "1.1"):
        new = [k for k in ("fixed", "constraints") if k in ev]
        new += [f"tune.{n}.role" for n, r in (ev.get("tune") or {}).items() if isinstance(r, dict) and "role" in r]
        if new:
            rep.add("E_SCHEMA", f'{", ".join(new)}: TSF 1.2; set tsf: "1.2"', "evolution")
    for name, rng in (ev.get("tune") or {}).items():
        where = f"evolution.tune.{name}"
        if name not in params:
            rep.add("E_TUNE_NOT_PARAM", f"{name} isn't in params", where)
            continue
        if not isinstance(rng, dict):
            rep.add("E_SCHEMA", "a tune range is {min, max, step} or {choices: [...]}", where)
            continue
        if "role" in rng and rng["role"] not in P.ROLES:
            rep.add("E_SCHEMA", f"role must be one of {', '.join(P.ROLES)}", where)
        if not P.has_range(rng):
            if "role" not in rng:
                rep.add("E_SCHEMA", "a tune range is {min, max, step}, {choices: [...]} or {role: ...} alone", where)
            elif P.default_range(params[name]) is None:
                rep.add("E_SCHEMA", f"{{role: ...}} alone needs a positive number to put a default range around, "
                        f"not {params[name]!r}: give min, max and step", where)
            continue
        if "choices" in rng:
            if not isinstance(rng["choices"], list) or len(rng["choices"]) < 2:
                rep.add("E_SCHEMA", "choices needs two or more values", where)
            elif params[name] not in rng["choices"]:
                rep.add("W_TUNE_DEFAULT", f"the current value {params[name]!r} isn't one of the choices", where, "warning")
        else:
            try:
                lo, hi, st = float(rng["min"]), float(rng["max"]), float(rng["step"])
                if not (lo < hi and st > 0):
                    raise ValueError
                if not lo <= float(params[name]) <= hi:
                    rep.add("W_TUNE_DEFAULT", f"the current value {params[name]} is outside [{lo}, {hi}]", where, "warning")
            except (KeyError, TypeError, ValueError):
                rep.add("E_SCHEMA", "needs min < max and step > 0", where)
    fx = ev.get("fixed")
    if fx is not None:
        if not isinstance(fx, list):
            rep.add("E_SCHEMA", "fixed: a list of param names", "evolution.fixed")
        else:
            for name in fx:
                if name not in params:
                    rep.add("E_TUNE_NOT_PARAM", f"fixed: {name} isn't in params", "evolution.fixed")
                elif name in (ev.get("tune") or {}):
                    rep.add("E_SCHEMA", f"{name} is both fixed and in tune", "evolution.fixed")
    cons = ev.get("constraints")
    if cons is not None and not isinstance(cons, list):
        rep.add("E_SCHEMA", 'constraints: a list like ["tp_atr > sl_atr"]', "evolution.constraints")
    for c in cons if isinstance(cons, list) else []:
        try:
            unknown = sorted(P.names(c) - set(params))
            if unknown:
                rep.add("E_CONSTRAINT", f"{c!r}: {', '.join(unknown)} isn't in params", "evolution.constraints")
            elif not P.holds(c, params):
                rep.add("E_CONSTRAINT", f"{c!r} doesn't hold for the file's own values", "evolution.constraints")
        except (P.ConstraintError, ZeroDivisionError) as e:
            rep.add("E_CONSTRAINT", str(e), "evolution.constraints")
    if ev.get("objective") and ev["objective"] not in OBJECTIVES:
        rep.add("E_SCHEMA", f"objective must be one of {', '.join(OBJECTIVES)}", "evolution.objective")
    for f in ev.get("optional_filters") or []:
        if not isinstance(f, dict) or not f.get("name") or "when" not in f:
            rep.add("E_SCHEMA", "an optional filter is {name, when, side?}", "evolution.optional_filters")
        elif f.get("side") not in (None, "long", "short"):
            rep.add("E_SCHEMA", "side must be long or short", f"evolution.optional_filters.{f['name']}")


def _tunable_exits(rep, doc):
    """W_STOP_NOT_TUNABLE: a stop or target distance written as a bare number can't be evolved (make it a param)."""
    close = doc.get("close") or {}
    for key, kinds in (("stop_loss", ("atr", "pips", "pct")), ("take_profit", ("r", "atr", "pips", "pct"))):
        sec = close.get(key)
        if not isinstance(sec, dict):
            continue
        for k in kinds:
            v = sec.get(k)
            if isinstance(v, (int, float)) and not isinstance(v, bool):
                rep.add("W_STOP_NOT_TUNABLE", f"{key}.{k} is the number {v}: write it as a param ($name) so the "
                        "evolver can move it", f"close.{key}.{k}", "warning")


def _close_keys(rep, doc):
    """E_SCHEMA for a close: key the engine never reads: it would be ignored without a word, and the strategy
    backtested is not the one written (xauusd_h4_donchian v4's `breakeven`, crypto_donchian_trend's `exit`)."""
    blocks = [("close", doc.get("close"))] + [(f"overrides.{k}.close", (v or {}).get("close"))
                                               for k, v in (doc.get("overrides") or {}).items() if isinstance(v, dict)]
    for where, close in blocks:
        for k in (close or {}) if isinstance(close, dict) else ():
            if k not in CLOSE_KEYS:
                hint = f" (did you mean {CLOSE_ALIAS[k]}:?)" if k in CLOSE_ALIAS else ""
                rep.add("E_SCHEMA", f"{where}.{k}: unknown, the engine would ignore it{hint}; known: "
                        f"{', '.join(CLOSE_KEYS)}", f"{where}.{k}")


def _constant_price(rep, doc):
    """W_PRICE_CONSTANT for a stop or target `price:` that is a plain number (or a param holding one): the engine reads it as
    a fixed price level, not a distance, so every trade gets one far-off stop and R is meaningless (ger40_four_ema_long
    v1's `price: $sl_points` = a stop at the price 350 on a 20,000 index: 2,910 trades of +0.00R). A distance is `pips:`,
    `atr:` or `pct:`. A warning, so the version that ran so stays readable; the intake refuses a draft with it.
    """
    params = doc.get("params") or {}

    def number(v):
        if isinstance(v, str) and v.strip().startswith("$"):
            v = params.get(v.strip()[1:])
        return isinstance(v, (int, float)) and not isinstance(v, bool)

    for key in ("stop_loss", "take_profit"):
        sec = (doc.get("close") or {}).get(key)
        price = sec.get("price") if isinstance(sec, dict) else None
        sides = price.values() if isinstance(price, dict) else [price]
        if price is not None and any(number(v) for v in sides):
            rep.add("W_PRICE_CONSTANT", f"close.{key}.price is a constant ({price!r}): the engine reads it as a fixed "
                    "price level, not a distance; write pips:, atr: or pct:", f"close.{key}.price", "warning")


def _overrides(rep, doc):
    m = doc.get("market") or {}
    syms, tfs = set(m.get("symbols") or []), set(m.get("timeframes") or [])
    for key, val in (doc.get("overrides") or {}).items():
        mm = OVERRIDE_KEY.match(str(key))
        if not mm or not (mm["sym"] or mm["tf"]):
            rep.add("E_SCHEMA", f"override key {key!r} must be SYMBOL, @TF or SYMBOL@TF", f"overrides.{key}")
            continue
        if mm["sym"] and mm["sym"] not in syms:
            rep.add("E_SCHEMA", f"override {key}: {mm['sym']} isn't in market.symbols", f"overrides.{key}")
        if mm["tf"] and mm["tf"] not in tfs:
            rep.add("E_SCHEMA", f"override {key}: {mm['tf']} isn't in market.timeframes", f"overrides.{key}")
        for section in (val or {}):
            if section not in OVERRIDABLE:
                rep.add("E_SCHEMA", f"override {key}: {section} can't be overridden (only {', '.join(OVERRIDABLE)})",
                        f"overrides.{key}.{section}")


def _v11(rep, doc):
    ev = doc.get("evaluation")
    if ev is not None:
        if not isinstance(ev, dict):
            rep.add("E_SCHEMA", "evaluation: {entries: on_bar_close, manage: on_bar_close}", "evaluation")
        else:
            for k, v in ev.items():
                if k not in ("entries", "manage"):
                    rep.add("E_SCHEMA", f"evaluation.{k}: unknown (entries / manage)", f"evaluation.{k}")
                elif v != "on_bar_close":
                    rep.add("E_NOT_SUPPORTED", f"evaluation.{k}: {v!r} - only on_bar_close is built; intrabar "
                            "evaluation needs an explicit clock and won't match bar backtests", f"evaluation.{k}")
    if doc.get("rounding") is not None:
        try:
            Rounding.from_doc(doc["rounding"])
        except (ValueError, TypeError) as e:
            rep.add("E_SCHEMA", str(e), "rounding")
    sh = doc.get("shadow")
    if sh is not None and (not isinstance(sh, list) or any(x not in SHADOW for x in sh)):
        rep.add("E_SCHEMA", f"shadow: a list of {', '.join(SHADOW)}", "shadow")
    rq = doc.get("requirements")
    if rq is not None:
        if not isinstance(rq, dict) or set(rq) - {"history_bars", "ticks"}:
            rep.add("E_SCHEMA", "requirements: {history_bars: {TF: n}, ticks: false}", "requirements")
        else:
            for tf, n in (rq.get("history_bars") or {}).items():
                if tf not in ALL_TFS or not isinstance(n, int) or n < 1:
                    rep.add("E_SCHEMA", f"requirements.history_bars.{tf}: a timeframe and a whole number", "requirements")
            if rq.get("ticks"):
                rep.add("E_NOT_SUPPORTED", "tick data isn't collected yet (M1 bars are the base)", "requirements.ticks")
    ex = doc.get("examples")
    if ex is not None and (not isinstance(ex, list) or any(not isinstance(e, dict) or not {"given", "expect"} <= set(e) for e in ex)):
        rep.add("E_SCHEMA", "examples: a list of {name, given: {...}, expect: {long|short: signal | {rejected_at: X}}}", "examples")


def _times(rep, doc):
    """E_TF_TIME: a time anchor must be a bar close on every trading timeframe."""
    tfs = [t for t in ((doc.get("market") or {}).get("timeframes") or []) if t in TF_MINUTES]
    anchors = []
    for name, spec in (doc.get("indicators") or {}).items():
        if not isinstance(spec, dict):
            continue
        fn = spec.get("fn")
        if fn == "session_range":
            anchors += [(f"indicators.{name}.start", spec.get("start"))]
            if spec.get("end"):
                anchors.append((f"indicators.{name}.end", spec["end"]))
        elif fn == "price_at":
            anchors.append((f"indicators.{name}.time", spec.get("time")))
    texts = []
    for sec in ("filters", "open", "close", "states", "learn"):
        texts.append(yaml.safe_dump(doc.get(sec)))
    for m in re.finditer(r'time_is\(\s*["\']?([^"\')]+)["\']?\s*\)', "\n".join(texts)):
        anchors.append(("time_is", m.group(1)))
    params = doc.get("params") or {}
    choices = {k: (v.get("choices") or []) for k, v in ((doc.get("evolution") or {}).get("tune") or {}).items()
               if isinstance(v, dict)}
    for where, v in anchors:
        values = [v]
        if isinstance(v, str) and v.startswith("$"):
            values = [params.get(v[1:])] + list(choices.get(v[1:], []))
        for x in values:
            try:
                minute = parse_hm(str(x))
            except ValueError:
                continue
            for tf in tfs:
                if TF_MINUTES[tf] <= 60 and minute % TF_MINUTES[tf]:
                    rep.add("E_TF_TIME", f"{x} is never a bar close on {tf}", where)
    # W_FLATTEN_EARLY: a flatten time between two bar closes fires at the close before it (not after, A-17)
    fl = (doc.get("session") or {}).get("flatten")
    try:
        at = parse_hm(str(fl["at"])) if isinstance(fl, dict) and fl.get("at") else None
    except ValueError:
        at = None
    for tf in tfs if at is not None else []:
        step = TF_MINUTES[tf]
        if step <= 60 and at % step:
            early = at - at % step
            rep.add("W_FLATTEN_EARLY", f"flatten.at {fl['at']} isn't a bar close on {tf}: positions close at the "
                    f"{early // 60:02d}:{early % 60:02d} close", "session.flatten.at", "warning")


def _synthetic_run(rep, doc, compiled: list[Track], days: int):
    seen_mirror = set()
    for tr in compiled:
        try:
            data = synthetic.data_for(tr.symbol, tr.needed_tfs(), days=days)
            for k in tr.needed_others():                                       # another symbol's bars: its own walk
                sym, tf = split_key(k)
                data[k] = synthetic.data_for(sym, [tf], days=days, seed=11)[tf]
            tr.prepare(data)
            tr.scan()
        except InsufficientData as e:
            rep.add("W_DATA", str(e), level="warning")
            continue
        except (SpecError, ExprError) as e:
            rep.add(getattr(e, "code", "E_EXPR"), str(e), getattr(e, "path", ""))
            continue
        except Exception as e:                                                 # noqa: BLE001
            rep.add("E_RUNTIME", f"{tr.symbol}@{tr.tf}: {type(e).__name__}: {e}")
            continue
        two_sided = ("long" in tr.sides and ("short" in tr.sides or tr.mirror))
        if two_sided and tr.tf not in seen_mirror:
            seen_mirror.add(tr.tf)
            res = mirror_test(doc, tr.symbol, tr.tf, data)
            if not res.ok:
                first = res.mismatches[0]
                msg = (f"{tr.symbol}@{tr.tf}: long and short decisions differ on mirrored prices in "
                       f"{len(res.mismatches)} of {res.compared} cases (first at bar {first[0]}: {first[1]} {first[2]} {first[3]})")
                if tr.mirror:
                    rep.add("E_MIRROR", msg + " - the engine itself isn't symmetric")
                else:
                    rep.add("W_ASYMMETRIC", msg + "; fine if intended, otherwise one side has a rule the other lacks",
                            level="warning")


# ---------------- examples (golden tests) ----------------
def _example_ts(track: Track, day: int, minute: int | None) -> float:
    """The bar close an example's `date:` and `time:` name, in the track's zone (the event calendar reads it)."""
    from datetime import date, datetime, timedelta
    d = date(1970, 1, 1) + timedelta(days=day)
    m = minute or 0
    return datetime(d.year, d.month, d.day, m // 60 % 24, m % 60, tzinfo=ZoneInfo(track.tz)).timestamp()


def example_env(track: Track, given: dict) -> Env:
    vals: dict[str, list[float]] = {}

    def num(k, v):
        if isinstance(v, bool):
            return 1.0 if v else 0.0
        if isinstance(v, (int, float)):
            return float(v)
        if isinstance(v, str) and v in ("long", "short", "none"):
            return {"long": 1.0, "short": -1.0, "none": 0.0}[v]
        raise ValueError(f"{k}: {v!r} must be a number (or long/short/none)")

    minute = weekday = day = None
    for k, v in given.items():
        if k == "time":
            minute = parse_hm(str(v))
            continue
        if k == "date":                                    # "2026-09-30": the calendar functions read it
            d = np.datetime64(str(v), "D")
            day, weekday = int(d.astype(np.int64)), int((d.astype(np.int64) + 3) % 7)
            continue
        if k == "weekday":
            weekday = DAYS.index(str(v))
            continue
        if isinstance(v, dict):
            for sub, x in v.items():
                key = f"{k}@{sub}" if sub in ALL_TFS else f"{k}.{sub}"
                vals[key] = [num(key, y) for y in (x if isinstance(x, list) else [x])]
        else:
            vals[k] = [num(k, y) for y in (v if isinstance(v, list) else [v])]
    for k in list(vals):                                   # name@<trading tf> and the plain name are the same values
        base, _, tf = k.partition("@")
        if tf == track.tf:
            vals.setdefault(base, vals[k])
        elif not tf and f"{k}@{track.tf}" in track.scope.series:
            vals.setdefault(f"{k}@{track.tf}", vals[k])
    unknown = [k for k in vals if k not in track.scope.series and k.split("@")[0] not in track.scope.series]
    if unknown:
        raise ValueError(f"unknown names in given: {', '.join(unknown)}")
    n = max([2] + [len(v) for v in vals.values()])
    series = {}
    for k in track.scope.series:
        v = vals.get(k)
        if v is None:
            series[k] = np.full(n, NAN)
        else:
            full = list(reversed(v))                                   # given newest first
            series[k] = np.array([full[0]] * (n - len(full)) + full, dtype=np.float64)
    env = Env(series, n, minute=np.full(n, -1 if minute is None else minute),
              weekday=np.full(n, -1 if weekday is None else weekday), point=track.point, pip=track.pip,
              day=None if day is None else np.full(n, day), ts=None if day is None else np.full(n, _example_ts(track, day, minute)),
              close=series["close"])
    for name, st in track.states:
        if name in vals:
            continue
        if "value" in st:
            env.series[name] = np.asarray(st["value"].cached(env), dtype=np.float64) * np.ones(n)
        else:
            lo, sh = truth(st["long"].cached(env) * np.ones(n)), truth(st["short"].cached(env) * np.ones(n))
            env.series[name] = np.where((lo == 1) & (sh != 1), 1.0, np.where((sh == 1) & (lo != 1), -1.0,
                                        np.where(np.isnan(lo) | np.isnan(sh), NAN, 0.0)))
    for side in track.sides.values():
        for stg in side["stages"]:
            track._stage_values(env, stg)
    return env


def explain(track: Track, side: str, env: Env) -> str:
    """'signal', or the name of the first rule that said no (trigger, a filter or a stage)."""
    s, i, st = track.sides[side], env.n - 1, {"position": 0, "trades_today": 0}
    if s["trigger"] is not None and s["trigger"].at(env, i, st) != 1.0:
        return "trigger"
    for name, node in track.filters[side]:
        if node.at(env, i, st) != 1.0:
            return name
    for stg in s["stages"]:
        if track._stage_pass(env, stg, i) != 1.0:
            return stg["name"]
    return "signal"


def _examples(rep, doc, track: Track):
    for k, ex in enumerate(doc.get("examples") or []):
        name = ex.get("name") or f"example {k + 1}"
        try:
            env = example_env(track, ex.get("given") or {})
        except (ValueError, KeyError) as e:
            rep.add("E_EXAMPLE", f"{name}: {e}", f"examples[{k}]")
            continue
        for side, want in (ex.get("expect") or {}).items():
            if side not in SIDES:
                rep.add("E_EXAMPLE", f"{name}: expect has long / short, not {side!r}", f"examples[{k}]")
                continue
            if side not in track.sides:
                rep.add("E_EXAMPLE", f"{name}: the {side} side " + ("mirrors long; write the example for long" if track.mirror
                        else "doesn't exist"), f"examples[{k}]")
                continue
            want_s = "signal" if want == "signal" else (want or {}).get("rejected_at") if isinstance(want, dict) else None
            if want_s is None:
                rep.add("E_EXAMPLE", f"{name}: expect.{side} is signal or {{rejected_at: <rule>}}", f"examples[{k}]")
                continue
            try:
                got = explain(track, side, env)
            except ExprError as e:
                rep.add("E_EXAMPLE", f"{name}: {e}", f"examples[{k}]")
                continue
            if got != want_s:
                rep.add("E_EXAMPLE", f"{name}: expected {side} " + ("signal" if want_s == "signal" else f"rejected at {want_s}") +
                        ", got " + ("signal" if got == "signal" else f"rejected at {got}"), f"examples[{k}]")


def validate_paths(paths, **kw) -> list[Report]:
    files: list[Path] = []
    for p in map(Path, paths):
        if p.is_dir():
            files += sorted(f for f in p.rglob("*.tsf.yaml") if ("_inbox" not in f.parts or p.name == "_inbox")
                           and ("archive" not in f.parts or p.name == "archive"))    # archive/: only when named
        else:
            files.append(p)
    return [validate_file(f, **kw) for f in files]
