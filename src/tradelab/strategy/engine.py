"""The strategy engine: one strategy version on one track (symbol x timeframe), on closed bars.

    track = Track(doc, "EURUSD", "M15")            # compile (raises SpecError / ExprError)
    track.prepare({"M15": bars_m15, "H1": bars_h1, "D1": bars_d1})
    for i in range(len(bars_m15)):
        decisions = track.entry(i, {"position": 0, "trades_today": 0})
        actions = track.manage(i, position)        # for an open position

`entry()` returns Decisions: a Signal, or the first rule that rejected it (a filter, a stage, SL_INVALID,
ONE_POSITION ...). `manage()` returns Actions (close, set SL, set TP) after the engine's invariants:
the stop only tightens, the target stays ahead of price and on the profit side. The engine never talks to
a broker; the Trader and the backtester act on what it returns.

Another symbol's bars (the Inventor's ask, 2026-10-15: gold/silver, lead-lag, pairs): an indicator with `symbol:
XAGUSD` is computed on that symbol's bars, and `close@XAGUSD` (open high low close volume) reads its bars on the
track's timeframe. Their bars come in `prepare()` under `data_key("XAGUSD", tf)` ("XAGUSD:H1"; `needed_others()`).
Each value is that symbol's last bar closed by this bar's close; on the track's timeframe or a shorter one it is
unknown when that bar closed before this bar opened (its market shut, a gap, no history yet), so a value is never
an hour old beside a fresh one. An empty series is all unknown. The Trader has no such feed yet: its tracks stay
NOT_EVALUATED (validate warns W_OTHER_SYMBOL).
"""
from __future__ import annotations

import math
from dataclasses import dataclass, field

import numpy as np

from ..broker.base import TF_MINUTES
from . import indicators as I
from .expr import (NAN, SYMBOL_FIELDS, Compiler, Const, Env, ExprError, Node, Ref, Scope, STATE_CLOSE, STATE_ENTRY,
                   is_true, symbol_refs, truth)
from .manage import Rounding, better_sl, round_price, tp_allowed
from .pyblock import BarCtx, PyBlock, Request, condition_series
from .series import DAYS, BarSeries, data_key, parse_duration, parse_hm
from ..symbols import trading_day, weekend_cutoff
from .spec import SpecError, identity, resolve, track_doc

SIDES = ("long", "short")
SIGN = {"long": 1, "short": -1}
BASE_KEYS = ("open", "high", "low", "close", "volume", "spread")


@dataclass
class Signal:
    strategy: str
    symbol: str
    tf: str
    side: str
    time: float                       # bar close, unix seconds UTC
    entry: float                      # the signal bar's close (the order goes at the next price)
    sl: float
    tp: float | None
    reason: str = ""                  # trigger / the passing stages / py.on_bar
    context: dict = field(default_factory=dict)

    @property
    def risk(self) -> float:
        return abs(self.entry - self.sl)


@dataclass
class Decision:
    i: int
    time: float
    side: str
    outcome: str                      # signal | rejected
    code: str = ""                    # the rule that said no: a filter or stage name, SL_INVALID, ONE_POSITION ...
    signal: Signal | None = None
    stages: dict = field(default_factory=dict)      # stage -> points / grade / passed
    context: dict = field(default_factory=dict)     # learn.context + optional filters, recorded either way


@dataclass
class Position:
    side: str
    entry: float
    sl: float
    tp: float | None
    initial_sl: float
    open_i: int
    open_time: float                  # unix seconds
    trades_today: int = 0
    be_done: bool = False


@dataclass
class Action:
    kind: str                         # close | set_sl | set_tp
    reason: str                       # FLATTEN TIME SIGNAL BE TRAIL SL_UPDATE TP_UPDATE <manage rule name>
    price: float | None = None


class InsufficientData(ValueError):
    """The track doesn't have the history `requirements` asks for: it isn't evaluated (not a WAIT)."""


# ---------------- small parsers ----------------
def _sided(v) -> dict:
    return v if isinstance(v, dict) and set(v) <= {"long", "short", "both"} and v else {"long": v, "short": v}


def _num(v, params, what) -> float:
    v = resolve(v, params)
    if isinstance(v, bool) or not isinstance(v, (int, float)):
        raise SpecError("E_SCHEMA", f"{what} must be a number, not {v!r}")
    return float(v)


class Track:
    def __init__(self, doc: dict, symbol: str, tf: str, *, point: float | None = None, pip: float | None = None,
                 digits: int | None = None, py: PyBlock | None = None):
        self.src = doc
        self.doc = d = track_doc(doc, symbol, tf)
        self.symbol, self.tf, self.id = symbol, tf, identity(doc)
        self.tf_min = TF_MINUTES[tf]
        self.params = dict(d.get("params") or {})
        ses = d.get("session") or {}
        self.tz = ses.get("timezone", "UTC")
        self.days = [DAYS.index(x) for x in (ses.get("days") or DAYS[:5])]
        self.windows = [(parse_hm(a), parse_hm(b)) for a, b in (ses.get("entry_windows") or [["00:00", "24:00"]])]
        fl = ses.get("flatten")
        self.flatten_at = parse_hm(fl["at"]) if isinstance(fl, dict) and fl.get("at") else None
        self.before_weekend = bool(isinstance(fl, dict) and fl.get("before_weekend"))
        self.weekend_ny = weekend_cutoff(symbol)          # Friday, New York: 16:45 or earlier (symbols.py, A-07)
        self.max_hold = parse_duration(resolve(ses["max_hold"], self.params)) if ses.get("max_hold") else None
        mhb = ses.get("max_hold_bars")
        self.max_hold_bars = int(_num(mhb, self.params, "session.max_hold_bars")) if mhb is not None else None
        self.point = point or 0.00001
        self.pip = pip or self.point * 10
        self.digits = digits
        self.py = py if py is not None else (PyBlock(d["python"], self.id) if d.get("python") else None)
        self.rounding = Rounding.from_doc(d.get("rounding"))
        req = d.get("requirements") or {}
        self.need_bars = {k: int(v) for k, v in (req.get("history_bars") or {}).items()}

        self._indicator_specs()
        self._scope()
        self._compile()

    # ---------------- compile ----------------
    def _indicator_specs(self):
        mk = self.doc.get("market") or {}
        self.context_tfs = list(mk.get("context_timeframes") or [])
        self.inds: dict[str, dict] = {}
        for name, spec in (self.doc.get("indicators") or {}).items():
            if not isinstance(spec, dict) or "fn" not in spec:
                raise SpecError("E_SCHEMA", f"indicator {name}: needs fn:", f"indicators.{name}")
            fn = str(spec["fn"])
            if fn in I.RESERVED:
                raise SpecError("E_NOT_SUPPORTED", I.RESERVED[fn], f"indicators.{name}")
            if fn.startswith("py."):
                outputs = None
            elif fn in I.LIBRARY:
                outputs = I.LIBRARY[fn][1]
            else:
                raise SpecError("E_SCHEMA", f"indicator {name}: unknown fn {fn!r}", f"indicators.{name}")
            tfs = spec.get("tfs") or ([spec["tf"]] if spec.get("tf") else [self.tf])
            sym = spec.get("symbol")
            if sym is not None and (not isinstance(sym, str) or not sym.strip()):
                raise SpecError("E_SCHEMA", f"indicator {name}: symbol: must be a symbol name like XAGUSD",
                                f"indicators.{name}")
            sym = None if sym is None or sym == self.symbol else str(sym)
            if sym and fn.startswith("py."):
                raise SpecError("E_NOT_SUPPORTED", f"indicator {name}: a python indicator on another symbol isn't "
                                "supported", f"indicators.{name}")
            args = {k: resolve(v, self.params) for k, v in spec.items() if k not in ("fn", "tf", "tfs", "symbol")}
            if fn == "prev_day" and "rollover" not in args:            # the symbol's trading day (I-003)
                close, day_tz = trading_day(sym or self.symbol)
                args.update(rollover=f"{close // 60:02d}:{close % 60:02d}", timezone=day_tz)
            if fn in I.LIBRARY and I.LIBRARY[fn][2]:
                args.setdefault("timezone", self.tz)
            self.inds[name] = {"fn": fn, "args": args, "tfs": [str(t) for t in tfs], "plain": spec.get("tf"),
                               "outputs": outputs, "symbol": sym}
        refs = symbol_refs(self.doc)
        self.sym_refs = sorted(refs - {self.symbol})                    # close@XAGUSD: on the track's timeframe
        self.own_ref = self.symbol in refs                              # close@XAUUSD on XAUUSD: its own bars

    def _keys(self, name, spec) -> list[tuple[str, str, str]]:
        """(series key, tf, output) for every value an indicator provides."""
        outs = spec["outputs"] or ["value"]
        multi = len(outs) > 1
        keys = []
        for tf in spec["tfs"]:
            for o in outs:
                base = f"{name}.{o}" if multi else name
                keys.append((f"{base}@{tf}", tf, o))
                if tf == self.tf or spec["plain"] == tf:
                    keys.append((base, tf, o))
        return keys

    def _scope(self):
        py_ind, py_cond = {}, set()
        if self.doc.get("python"):
            py_ind, py_cond, _ = PyBlock.names(self.doc["python"])
        for name, spec in self.inds.items():
            if spec["fn"].startswith("py."):
                if spec["fn"][3:] not in py_ind:
                    raise SpecError("E_SCHEMA", f"indicator {name}: {spec['fn']} isn't an @indicator in the python block",
                                    f"indicators.{name}")
                spec["outputs"] = py_ind[spec["fn"][3:]]
        series = set(BASE_KEYS)
        multi = {}
        context = set()
        for name, spec in self.inds.items():
            outs = spec["outputs"] or ["value"]
            if len(outs) > 1:
                multi[name] = outs
            keys = self._keys(name, spec)
            series |= {k for k, _, _ in keys}
            context |= {k for k, tf, _ in keys if tf != self.tf or spec["symbol"]}
        for sym in self.sym_refs:
            series |= {f"{f}@{sym}" for f in SYMBOL_FIELDS}
            context |= {f"{f}@{sym}" for f in SYMBOL_FIELDS}
        if self.own_ref:
            series |= {f"{f}@{self.symbol}" for f in SYMBOL_FIELDS}
        self.scope = Scope(series=series, multi=multi, params=self.params, py_conditions=set(py_cond), context=context)

    def _c(self, text, where: str, scope: Scope | None = None) -> Node:
        try:
            return Compiler(scope or self.scope).compile(text)
        except ExprError as e:
            raise SpecError("E_EXPR", f"{where}: {e}", where) from None

    def _compile(self):
        d = self.doc
        # states (TSF 1.1): named values usable by everything after them
        self.states: list[tuple[str, dict]] = []
        for name, st in (d.get("states") or {}).items():
            if not isinstance(st, dict) or not (set(st) <= {"long", "short"} and st or set(st) == {"value"}):
                raise SpecError("E_SCHEMA", f"state {name}: use {{long: cond, short: cond}} or {{value: expr}}",
                                f"states.{name}")
            self.states.append((name, {k: self._c(v, f"states.{name}.{k}") for k, v in st.items()}))
            self.scope.series.add(name)
        # filters
        self.filters = {"long": [], "short": []}
        fl = d.get("filters") or []
        groups = fl if isinstance(fl, dict) else {"both": fl}
        n = 0
        for grp in ("both", "long", "short"):
            for item in groups.get(grp) or []:
                n += 1
                name, when = (item.get("name") or f"F_{n}", item.get("when")) if isinstance(item, dict) else (f"F_{n}", item)
                node = self._c(when, f"filters.{name}")
                for side in (SIDES if grp == "both" else [grp]):
                    self.filters[side].append((name, node))
        # open
        op = d.get("open") or {}
        self.max_per_day = op.get("max_per_day")
        self.one_position = op.get("one_position", True)
        self.allow_reverse = bool(op.get("allow_reverse", False))
        self.sides: dict[str, dict] = {}
        self.mirror = False
        for side in SIDES:
            s = op.get(side)
            if s is None:
                continue
            if isinstance(s, dict) and s.get("mirror_of"):
                if side != "short" or s["mirror_of"] != "long":
                    raise SpecError("E_SCHEMA", "only `short: {mirror_of: long}` is supported", f"open.{side}")
                self.mirror = True
                continue
            self.sides[side] = self._side(side, s)
        if self.mirror and "long" not in self.sides:
            raise SpecError("E_SCHEMA", "short mirrors long, but there is no long side", "open.short")
        if self.mirror and self.needed_others():
            raise SpecError("E_NOT_SUPPORTED", "short: {mirror_of: long} with another symbol's values has no clean "
                            "mirror: write the short side out", "open.short")
        # close
        cl = d.get("close") or {}
        if not cl.get("stop_loss"):
            raise SpecError("E_NO_SL", "close.stop_loss is required", "close.stop_loss")
        self.close_scope = self.scope.with_(state=set(STATE_ENTRY) | set(STATE_CLOSE))
        self.sl = self._level(cl["stop_loss"], "close.stop_loss")
        self.tp = self._level(cl["take_profit"], "close.take_profit") if cl.get("take_profit") else None
        self.be = cl.get("break_even")
        self.trail = cl.get("trailing")
        if self.trail and self.trail.get("type", "atr") == "price":
            self.trail_node = self._c(self.trail.get("value"), "close.trailing.value")
        self.exit_when = {side: self._c(v, f"close.exit_when.{side}", self.close_scope)
                          for side, v in _sided(cl.get("exit_when")).items() if v is not None} if cl.get("exit_when") else {}
        te = cl.get("time_exit")
        self.time_exit = parse_duration(resolve(te, self.params)) if te else None
        teb = cl.get("time_exit_bars")
        self.time_exit_bars = int(_num(teb, self.params, "close.time_exit_bars")) if teb is not None else None
        self.manage_rules = [self._manage_rule(r, k) for k, r in enumerate(cl.get("manage") or [])]
        needs_atr = ("atr" in self.sl) or self.sl.get("min_atr") or self.sl.get("max_atr") or (
            self.tp and "atr" in self.tp) or (self.trail and self.trail.get("type", "atr") == "atr")
        if needs_atr and "atr" not in self.scope.series:
            raise SpecError("E_SCHEMA", "an ATR-based stop, target or trail needs an indicator named `atr`", "close")
        # learn + optional filters: recorded with every decision
        self.learn = {k: self._c(v, f"learn.context.{k}") for k, v in ((d.get("learn") or {}).get("context") or {}).items()}
        self.optional = {}
        for f in (d.get("evolution") or {}).get("optional_filters") or []:
            self.optional[f["name"]] = (self._c(f["when"], f"evolution.optional_filters.{f['name']}"), f.get("side"))

    def _side(self, side: str, s: dict) -> dict:
        if not isinstance(s, dict):
            raise SpecError("E_SCHEMA", f"open.{side} must be a mapping with trigger: or stages:", f"open.{side}")
        out = {"trigger": self._c(s["trigger"], f"open.{side}.trigger") if s.get("trigger") is not None else None,
               "stages": [], "order": s.get("order") or {"type": "market"}}
        scope = self.scope.with_()
        grades_seen: dict[str, str] = {}
        for k, st in enumerate(s.get("stages") or []):
            out["stages"].append(self._stage(side, st, k, scope, grades_seen))
        if out["trigger"] is None and not out["stages"]:
            raise SpecError("E_SCHEMA", f"open.{side} needs a trigger: or stages:", f"open.{side}")
        return out

    def _stage(self, side, st, k, scope: Scope, grades_seen) -> dict:
        where = f"open.{side}.stages[{k}]"
        if not isinstance(st, dict) or not st.get("name"):
            raise SpecError("E_SCHEMA", f"{where}: each stage needs a name:", where)
        name = str(st["name"])
        kinds = [x for x in ("when", "any", "all", "score") if x in st]
        if len(kinds) != 1:
            raise SpecError("E_SCHEMA", f"{where} ({name}): use exactly one of when / any / all / score", where)
        kind = kinds[0]
        stage = {"name": name, "kind": kind}
        if kind == "when":
            stage["node"] = self._c(st["when"], f"{where}.when", scope)
        elif kind in ("any", "all"):
            subs = []
            for j, it in enumerate(st[kind]):
                sname, when = (it.get("name") or f"{name}_{j + 1}", it.get("when")) if isinstance(it, dict) else (f"{name}_{j + 1}", it)
                subs.append((sname, self._c(when, f"{where}.{kind}[{j}]", scope)))
            stage["subs"] = subs
        else:
            items = [self._score_item(it, f"{where}.score[{j}]", scope) for j, it in enumerate(st["score"])]
            grades = {str(g): _num(v, self.params, f"{where}.grades.{g}") for g, v in (st.get("grades") or {}).items()}
            if not grades and st.get("require") is None:
                raise SpecError("E_SCHEMA", f"{where} ({name}): a score needs grades: or require:", where)
            for g, thr in grades.items():
                if g in grades_seen:
                    raise SpecError("E_SCHEMA", f"{where}: grade {g} is already used by stage {grades_seen[g][0]}", where)
                grades_seen[g] = (name, thr)
            stage.update(items=items, grades=dict(sorted(grades.items(), key=lambda kv: -kv[1])))
            rscope = scope.with_()
            for g, (owner, thr) in grades_seen.items():      # in `require`: a grade in a comparison is its threshold,
                rscope.consts[g] = thr                        # on its own it means "that stage reached it"
                rscope.bool_names[g] = f"__grade:{owner}:{g}"
                rscope.series.add(f"__grade:{owner}:{g}")
            rscope.series.add(name)
            req = st.get("require")
            if req is None:
                req = min(grades, key=grades.get)
            stage["require"] = self._c(req, f"{where}.require", rscope)
            stage["reject"] = self._c(st["reject_when"], f"{where}.reject_when", scope) if st.get("reject_when") else None
        scope.series.add(name)                                  # later stages may read this stage's points / result
        return stage

    def _score_item(self, it, where, scope):
        if not isinstance(it, dict) or "when" not in it or "points" not in it:
            raise SpecError("E_SCHEMA", f"{where}: needs when: and points:", where)
        nxt = it.get("elif")
        return {"when": self._c(it["when"], f"{where}.when", scope), "points": _num(it["points"], self.params, f"{where}.points"),
                "elif": self._score_item(nxt, f"{where}.elif", scope) if nxt else None,
                "else": _num(it.get("else", 0), self.params, f"{where}.else")}

    def _level(self, spec, where) -> dict:
        if not isinstance(spec, dict):
            raise SpecError("E_SCHEMA", f"{where} must be a mapping (price: / atr: / pips: / pct: / r:)", where)
        ways = [k for k in ("price", "atr", "pips", "pct", "r") if k in spec]
        if len(ways) != 1:
            raise SpecError("E_SCHEMA", f"{where}: use exactly one of price / atr / pips / pct" +
                            (" / r" if "take_profit" in where else ""), where)
        way = ways[0]
        if way == "r" and "take_profit" not in where:
            raise SpecError("E_SCHEMA", f"{where}: r: is only for take_profit", where)
        out = {"way": way, "update": spec.get("update") == "each_bar"}
        if way == "price":
            out["price"] = {side: self._c(v, f"{where}.price.{side}") for side, v in _sided(spec["price"]).items()}
        else:
            out["k"] = _num(spec[way], self.params, f"{where}.{way}")
        for x in ("min_atr", "max_atr"):
            if spec.get(x) is not None:
                out[x] = _num(spec[x], self.params, f"{where}.{x}")
        out.update({k: 1 for k in ("atr",) if way == "atr"})
        return out

    def _manage_rule(self, r, k) -> dict:
        where = f"close.manage[{k}]"
        if not isinstance(r, dict) or "when" not in r or not ({"set_sl", "set_tp"} & set(r)):
            raise SpecError("E_SCHEMA", f"{where}: needs when: and set_sl: or set_tp:", where)
        rule = {"name": r.get("name") or f"manage_{k + 1}", "when": self._c(r["when"], f"{where}.when", self.close_scope),
                "only": r.get("only"), "allow_loss_side": bool(r.get("allow_loss_side", False))}
        if rule["only"] not in (None, "tighten", "extend"):
            raise SpecError("E_SCHEMA", f"{where}: only: must be tighten or extend", where)
        for key in ("set_sl", "set_tp"):
            if key in r:
                v = r[key]
                if not isinstance(v, dict) or len([x for x in ("r", "atr", "price") if x in v]) != 1:
                    raise SpecError("E_SCHEMA", f"{where}.{key}: use one of r / atr / price", where)
                way = next(x for x in ("r", "atr", "price") if x in v)
                spec = {"way": way, "from": v.get("from", "entry" if way == "r" else "price")}
                if spec["from"] not in ("entry", "price"):
                    raise SpecError("E_SCHEMA", f"{where}.{key}.from must be entry or price", where)
                spec["value"] = self._c(v[way], f"{where}.{key}.{way}") if way == "price" else _num(v[way], self.params, f"{where}.{key}.{way}")
                rule[key] = spec
        if "set_sl" in rule and rule["set_sl"]["way"] == "atr" or "set_tp" in rule and rule["set_tp"]["way"] == "atr":
            if "atr" not in self.scope.series:
                raise SpecError("E_SCHEMA", f"{where}: atr distances need an indicator named `atr`", where)
        return rule

    # ---------------- data ----------------
    def needed_tfs(self) -> list[str]:
        """The track's own symbol's timeframes."""
        tfs = {self.tf}
        for spec in self.inds.values():
            if not spec["symbol"]:
                tfs |= set(spec["tfs"])
        return sorted(tfs, key=lambda t: TF_MINUTES[t])

    def needed_others(self) -> list[str]:
        """The data keys of other symbols' bars the track reads ("XAGUSD:H1"), none for most strategies."""
        keys = {data_key(sym, self.tf) for sym in self.sym_refs}
        for spec in self.inds.values():
            if spec["symbol"]:
                keys |= {data_key(spec["symbol"], tf) for tf in spec["tfs"]}
        return sorted(keys)

    def prepare(self, data: dict[str, BarSeries]) -> None:
        missing = [t for t in self.needed_tfs() + self.needed_others() if t not in data]
        if missing:
            raise InsufficientData(f"{self.symbol}@{self.tf}: no bars for {', '.join(missing)}")
        for tf, n in self.need_bars.items():
            if len(data.get(tf, ())) < n:
                raise InsufficientData(f"{self.symbol}@{self.tf}: needs {n} {tf} bars, has {len(data.get(tf, ()))}")
        main = data[self.tf]
        self.data, self.main = data, main
        self.env = self._env(data)
        self.env_m = None
        if self.mirror:
            from .mirror import mirror_data, reference
            self.ref = reference(main)
            self.env_m = self._env(mirror_data(data, self.ref))
        self.local = main.close_local(self.tz)
        self._ready = self._readiness(data)

    def _env(self, data: dict[str, BarSeries]) -> Env:
        main = data[self.tf]
        series = {k: getattr(main, k) for k in BASE_KEYS}
        ctx = {}
        close_t = main.close_time
        if self.own_ref:
            series.update({f"{f}@{self.symbol}": getattr(main, f) for f in SYMBOL_FIELDS})
        for sym in self.sym_refs:                                            # close@XAGUSD
            src = data[data_key(sym, self.tf)]
            idx = self._other_index(src, main)
            for f in SYMBOL_FIELDS:
                raw = np.asarray(getattr(src, f), dtype=np.float64)
                series[f"{f}@{sym}"] = np.where(idx >= 0, raw[np.clip(idx, 0, None)], NAN) if len(raw) else np.full(len(main), NAN)
                ctx[f"{f}@{sym}"] = (raw, idx)
        for name, spec in self.inds.items():
            for tf in spec["tfs"]:
                src = data[data_key(spec["symbol"], tf)]
                if spec["symbol"] and not len(src):                          # no history of that symbol yet
                    vals = {o: np.array([], dtype=np.float64) for o in (spec["outputs"] or ["value"])}
                elif spec["fn"].startswith("py."):
                    vals = self.py.indicator(spec["fn"][3:], src, spec["args"])
                else:
                    try:
                        vals = I.LIBRARY[spec["fn"]][0](src, **spec["args"])
                    except (TypeError, ValueError) as e:
                        raise SpecError("E_SCHEMA", f"indicator {name}: {e}", f"indicators.{name}") from None
                raw = vals
                if tf != self.tf or spec["symbol"]:                          # align: the last context bar CLOSED by now
                    idx = self._other_index(src, main) if spec["symbol"] else \
                        np.searchsorted(src.close_time, close_t, side="right") - 1
                    vals = {o: np.where(idx >= 0, v[np.clip(idx, 0, None)], NAN) if len(v) else np.full(len(main), NAN)
                            for o, v in vals.items()}
                for key, ktf, o in self._keys(name, spec):
                    if ktf == tf:
                        series[key] = vals[o]
                        if tf != self.tf or spec["symbol"]:
                            ctx[key] = (np.asarray(raw[o], dtype=np.float64), idx)
        lt = main.close_local(self.tz)
        env = Env(series, len(main), minute=lt.minute, weekday=lt.weekday, day=lt.day, point=self.point, pip=self.pip,
                  close=main.close, ts=close_t)
        env.ctx = ctx
        if self.py is not None:
            env.py = {n: (lambda e, fn=fn: condition_series(fn, e)) for n, fn in self.py.run().conditions.items()}
        for name, st in self.states:                                        # states, in order
            if "value" in st:
                env.series[name] = _full(env, st["value"])
            else:
                lo, sh = truth(_full(env, st["long"])), truth(_full(env, st["short"]))
                env.series[name] = np.where((lo == 1) & (sh != 1), 1.0, np.where((sh == 1) & (lo != 1), -1.0,
                                            np.where(np.isnan(lo) | np.isnan(sh), NAN, 0.0)))
        for side in self.sides.values():                                    # stage values, in order
            for st in side["stages"]:
                self._stage_values(env, st)
        return env

    def _other_index(self, src: BarSeries, main: BarSeries) -> np.ndarray:
        """Per main bar, another symbol's last bar closed by its close (-1: none). On the track's timeframe or a
        shorter one, a bar that closed before the main bar opened doesn't count: that market had no bar in it."""
        if not len(src):
            return np.full(len(main), -1, dtype=np.int64)
        idx = np.searchsorted(src.close_time, main.close_time, side="right") - 1
        if TF_MINUTES[src.tf] <= self.tf_min:
            idx = np.where((idx >= 0) & (src.close_time[np.clip(idx, 0, None)] > main.time), idx, -1)
        return idx

    def _stage_values(self, env: Env, st: dict) -> None:
        name = st["name"]
        if st["kind"] == "when":
            env.series[name] = truth(_full(env, st["node"]))
            return
        if st["kind"] in ("any", "all"):
            vals = [truth(_full(env, n)) for _, n in st["subs"]]
            if st["kind"] == "any":
                v = np.where(np.any([x == 1 for x in vals], axis=0), 1.0, np.where(np.any([np.isnan(x) for x in vals], axis=0), NAN, 0.0))
            else:
                v = np.where(np.any([x == 0 for x in vals], axis=0), 0.0, np.where(np.any([np.isnan(x) for x in vals], axis=0), NAN, 1.0))
            env.series[name] = v
            return
        pts = np.zeros(env.n)
        for it in st["items"]:
            pts = pts + self._points(env, it)
        env.series[name] = pts
        for g, thr in st["grades"].items():
            env.series[f"__grade:{name}:{g}"] = np.where(np.isnan(pts), NAN, (pts >= thr).astype(np.float64))
        ok = truth(_full(env, st["require"]))
        if st["reject"] is not None:
            rej = truth(_full(env, st["reject"]))
            ok = np.where(rej == 1, 0.0, np.where(np.isnan(rej), NAN, ok))
        env.series[f"__pass:{name}"] = ok

    def _points(self, env, it) -> np.ndarray:
        t = truth(_full(env, it["when"]))
        other = self._points(env, it["elif"]) if it["elif"] else np.full(env.n, it["else"])
        return np.where(t == 1, it["points"], np.where(t == 0, other, NAN))

    def _readiness(self, data) -> np.ndarray:
        ready = np.ones(len(self.main), dtype=bool)
        for tf, n in self.need_bars.items():
            src = data[tf]
            count = np.searchsorted(src.close_time, self.main.close_time, side="right")
            ready &= count >= n
        return ready

    # ---------------- entries ----------------
    def in_session(self, i: int) -> bool:
        if self.local.weekday[i] not in self.days:
            return False
        m = int(self.local.minute[i])
        for a, b in self.windows:
            if a <= b and (a <= m <= b or (m == 0 and b >= 1440)):     # a bar closing at 00:00 closes at 24:00
                return True
            if a > b and (m >= a or m <= b):                           # a window across midnight
                return True
        return False

    def may_enter(self, i: int) -> bool:
        """Can bar `i` give a decision at all (warm and in session)? When False, entry() returns []."""
        return bool(self._ready[i]) and self.in_session(i)

    def entry(self, i: int, state: dict | None = None) -> list[Decision]:
        st = {"position": 0, "trades_today": 0, **(state or {})}
        if not self._ready[i] or not self.in_session(i):
            return []
        out = []
        for side in SIDES:
            if side in self.sides:
                d = self._decide(side, self.sides[side], self.env, i, st, side)
                if d:
                    out.append(d)
            elif side == "short" and self.mirror:
                mst = {**st, "position": -st["position"]}
                d = self._decide("long", self.sides["long"], self.env_m, i, mst, "short")
                if d:
                    out.append(self._unmirror(d))
        if self.py is not None and self.doc.get("python") and self.py.run().on_bar:
            d = self._py_decision(i, st)
            if d:
                out.append(d)
        return out

    def _decide(self, logic_side: str, s: dict, env: Env, i: int, st: dict, side: str) -> Decision | None:
        armed = s["trigger"] if s["trigger"] is not None else None
        if armed is not None:
            if armed.at(env, i, st) != 1.0:
                return None
        else:
            first = s["stages"][0]
            if self._stage_pass(env, first, i) != 1.0:
                return None
        t = float(self.main.close_time[i])
        real = st if env is self.env else {**st, "position": -int(st.get("position") or 0)}
        dec = Decision(i, t, side, "rejected", context=self._context(self.env, i, real, side))
        for name, node in self.filters[logic_side]:
            if node.at(env, i, st) != 1.0:
                dec.code = name
                return dec
        for stg in s["stages"]:
            dec.stages[stg["name"]] = self._stage_info(env, stg, i)
            if self._stage_pass(env, stg, i) != 1.0:
                dec.code = stg["name"]
                return dec
        pos = int(st.get("position") or 0)
        if pos and self.one_position and not (self.allow_reverse and pos == -SIGN[logic_side]):
            dec.code = "ONE_POSITION"
            return dec
        if self.max_per_day is not None and int(st.get("trades_today") or 0) >= int(self.max_per_day):
            dec.code = "MAX_PER_DAY"
            return dec
        entry = float(self.main.close[i]) if env is self.env else float(env.series["close"][i])
        sl, tp, code = self._levels(env, i, st, logic_side, entry)
        if code:
            dec.code = code
            return dec
        reason = "trigger" if s["trigger"] is not None else "+".join(dec.stages)
        dec.outcome, dec.code = "signal", ""
        dec.signal = Signal(self.id, self.symbol, self.tf, side, t, entry, sl, tp, reason, dec.context)
        return dec

    def _stage_pass(self, env, stg, i) -> float:
        key = f"__pass:{stg['name']}" if stg["kind"] == "score" else stg["name"]
        return float(env.series[key][i])

    def _stage_info(self, env, stg, i):
        v = float(env.series[stg["name"]][i])
        if stg["kind"] == "score":
            grade = next((g for g, thr in stg["grades"].items() if v >= thr), None)
            return {"points": v, "grade": grade, "passed": self._stage_pass(env, stg, i) == 1.0}
        info = {"passed": v == 1.0}
        if stg["kind"] == "any":
            info["via"] = next((n for n, node in stg["subs"] if float(_full(env, node)[i]) == 1.0), None)
        return info

    def _context(self, env, i, st, side) -> dict:
        ctx = {k: _val(node.at(env, i, st)) for k, node in self.learn.items()}
        for k, (node, fside) in self.optional.items():
            if fside in (None, side):
                ctx[f"opt:{k}"] = _val(node.at(env, i, st))
        return ctx

    def _levels(self, env, i, st, side, entry) -> tuple[float, float | None, str]:
        sgn = SIGN[side]
        atr = float(env.series["atr"][i]) if "atr" in env.series else NAN
        sl = self._distance_level(self.sl, env, i, st, side, entry, atr, -sgn)
        if sl is None or math.isnan(sl) or sgn * (entry - sl) <= 0:
            return 0.0, None, "SL_INVALID"
        dist = abs(entry - sl)
        if self.sl.get("min_atr") is not None and not dist >= self.sl["min_atr"] * atr:
            return 0.0, None, "SL_INVALID"
        if self.sl.get("max_atr") is not None and not dist <= self.sl["max_atr"] * atr:
            return 0.0, None, "SL_INVALID"
        tp = None
        if self.tp is not None:
            tp = entry + sgn * self.tp["k"] * dist if self.tp["way"] == "r" else \
                self._distance_level(self.tp, env, i, st, side, entry, atr, sgn)
            if tp is None or math.isnan(tp) or sgn * (tp - entry) <= 0:
                return 0.0, None, "TP_INVALID"
        if self.digits is not None:
            sl = round_price(sl, self.digits, self.rounding.stop_loss, entry)
            tp = round_price(tp, self.digits, self.rounding.take_profit, entry) if tp is not None else None
        return sl, tp, ""

    def _distance_level(self, lv, env, i, st, side, entry, atr, direction) -> float | None:
        way = lv["way"]
        if way == "price":
            node = lv["price"].get(side) or lv["price"].get("both")
            return None if node is None else node.at(env, i, st)
        dist = {"atr": lambda k: k * atr, "pips": lambda k: k * self.pip, "pct": lambda k: k / 100 * entry}[way](lv["k"])
        return entry + direction * dist

    def _unmirror(self, d: Decision) -> Decision:
        r2 = 2 * self.ref
        if d.signal:
            s = d.signal
            s.entry, s.sl = r2 - s.entry, r2 - s.sl
            s.tp = r2 - s.tp if s.tp is not None else None
            if self.digits is not None:
                s.sl = round_price(s.sl, self.digits, self.rounding.stop_loss, s.entry)
                s.tp = round_price(s.tp, self.digits, self.rounding.take_profit, s.entry) if s.tp is not None else None
        return d

    def _py_decision(self, i, st) -> Decision | None:
        t = float(self.main.close_time[i])
        try:
            req = self.py.on_bar(BarCtx(self.env, i, st, self.symbol, self.tf, t))
        except Exception as e:                                                 # noqa: BLE001 - E-PY, keep running
            return Decision(i, t, "long", "rejected", f"E-PY: {type(e).__name__}: {e}")
        if not isinstance(req, Request):
            return None
        entry, sgn = float(self.main.close[i]), SIGN[req.side]
        dec = Decision(i, t, req.side, "rejected", context=self._context(self.env, i, st, req.side))
        if not (sgn * (entry - req.sl) > 0):
            dec.code = "SL_INVALID"
            return dec
        tp = req.tp if req.tp is not None else (entry + sgn * req.tp_r * abs(entry - req.sl) if req.tp_r else None)
        if tp is not None and not sgn * (tp - entry) > 0:
            dec.code = "TP_INVALID"
            return dec
        dec.outcome = "signal"
        dec.signal = Signal(self.id, self.symbol, self.tf, req.side, t, entry, req.sl, tp, "py.on_bar", dec.context)
        return dec

    # ---------------- open positions ----------------
    def manage(self, i: int, pos: Position) -> list[Action]:
        """What to do with an open position at the close of bar i. Stops and targets obey the invariants."""
        if self.mirror and pos.side == "short":                          # mirrored: manage it as the long it mirrors
            r2 = 2 * self.ref
            mp = Position("long", r2 - pos.entry, r2 - pos.sl, None if pos.tp is None else r2 - pos.tp,
                          r2 - pos.initial_sl, pos.open_i, pos.open_time, pos.trades_today, pos.be_done)
            acts = self._manage(i, mp, self.env_m)
            pos.be_done = mp.be_done
            out = []
            for a in acts:
                price = None if a.price is None else r2 - a.price
                if price is not None and self.digits is not None:
                    mode = self.rounding.stop_loss if a.kind == "set_sl" else self.rounding.take_profit
                    price = round_price(price, self.digits, mode, pos.entry)
                out.append(Action(a.kind, a.reason, price))
            return out
        return self._manage(i, pos, self.env)

    def _manage(self, i: int, pos: Position, env: Env) -> list[Action]:
        side, sgn = pos.side, SIGN[pos.side]
        price = float(env.series["close"][i])
        risk = abs(pos.entry - pos.initial_sl) or NAN
        open_r = sgn * (price - pos.entry) / risk
        st = {"position": sgn, "trades_today": pos.trades_today, "entry_price": pos.entry,
              "bars_in_trade": i - pos.open_i, "open_r": open_r}
        t = float(self.main.close_time[i])
        lt_m, lt_wd = int(self.local.minute[i]), int(self.local.weekday[i])
        # exits (a cutoff fires on the last bar that closes at or before it: the next close would be too late)
        if self.flatten_at is not None and lt_wd in self.days and lt_m + self.tf_min > self.flatten_at:
            return [Action("close", "FLATTEN")]
        if self.before_weekend and self._weekend_close(i):
            return [Action("close", "FLATTEN")]
        held_min = (t - pos.open_time) / 60
        for lim in (self.max_hold, self.time_exit):
            if lim is not None and held_min >= lim - 1e-9:
                return [Action("close", "TIME")]
        for lim in (self.max_hold_bars, self.time_exit_bars):
            if lim is not None and i - pos.open_i >= lim:
                return [Action("close", "TIME")]
        node = self.exit_when.get(side)
        if node is not None and node.at(env, i, st) == 1.0:
            return [Action("close", "SIGNAL")]
        # stop candidates (the most protective valid one wins)
        atr = float(env.series["atr"][i]) if "atr" in env.series else NAN
        cands: list[tuple[float, str]] = []
        if self.be and not pos.be_done and open_r >= _num(self.be.get("at_r", 1.0), self.params, "break_even.at_r"):
            cands.append((pos.entry + sgn * _num(self.be.get("lock_r", 0.0), self.params, "break_even.lock_r") * risk, "BE"))
        if self.trail and open_r >= _num(self.trail.get("activate_r", 0.0), self.params, "trailing.activate_r"):
            kind = self.trail.get("type", "atr")
            if kind == "atr":
                cands.append((price - sgn * _num(self.trail.get("mult", 2.0), self.params, "trailing.mult") * atr, "TRAIL"))
            elif kind == "price":
                cands.append((self.trail_node.at(env, i, st), "TRAIL"))
            elif kind == "percent":
                cands.append((price * (1 - sgn * _num(self.trail.get("value", 1.0), self.params, "trailing.value") / 100), "TRAIL"))
        if self.sl["update"] and self.sl["way"] == "price":
            node = self.sl["price"].get(side) or self.sl["price"].get("both")
            if node is not None:
                cands.append((node.at(env, i, st), "SL_UPDATE"))
        tp_cands: list[tuple[float, str, dict]] = []
        if self.tp and self.tp["update"] and self.tp["way"] == "price":
            node = self.tp["price"].get(side) or self.tp["price"].get("both")
            if node is not None:
                tp_cands.append((node.at(env, i, st), "TP_UPDATE", {}))
        for rule in self.manage_rules:
            if rule["when"].at(env, i, st) != 1.0:
                continue
            if "set_sl" in rule:
                cands.append((self._rule_level(rule["set_sl"], env, i, st, pos, price, risk, atr, -sgn), rule["name"]))
            if "set_tp" in rule:
                tp_cands.append((self._rule_level(rule["set_tp"], env, i, st, pos, price, risk, atr, sgn), rule["name"], rule))
        acts = []
        best = None
        for lvl, why in cands:
            if self.digits is not None and lvl == lvl:
                lvl = round_price(lvl, self.digits, self.rounding.stop_loss, pos.entry)
            if better_sl(side, pos.sl if best is None else best[0], lvl, price):
                best = (lvl, why)
        if best:
            acts.append(Action("set_sl", best[1], best[0]))
            if best[1] == "BE":
                pos.be_done = True
        for lvl, why, rule in tp_cands:
            if self.digits is not None and lvl == lvl:
                lvl = round_price(lvl, self.digits, self.rounding.take_profit, pos.entry)
            if tp_allowed(side, pos.entry, pos.tp, lvl, price, only=rule.get("only"),
                          allow_loss_side=rule.get("allow_loss_side", False), tol=self.rounding.rr_tolerance):
                acts.append(Action("set_tp", why, lvl))
                break
        return acts

    def _rule_level(self, spec, env, i, st, pos, price, risk, atr, direction) -> float:
        base = pos.entry if spec["from"] == "entry" else price
        if spec["way"] == "price":
            return spec["value"].at(env, i, st)
        if spec["way"] == "r":
            return pos.entry + SIGN[pos.side] * spec["value"] * risk if spec["from"] == "entry" else base + direction * spec["value"] * risk
        return base + direction * spec["value"] * atr

    def _weekend_close(self, i) -> bool:
        """Before the weekend: Friday at flatten.at, or without it at the symbol's cutoff in New York (16:45, 15 min
        before the FX week ends, or 15 min before an earlier measured close: symbols.weekend_cutoff), on the last
        bar that closes by then (an H1 track closes at 16:00 NY, not at 17:00 when the market is shut)."""
        if self.flatten_at is not None:
            return int(self.local.weekday[i]) == 4 and int(self.local.minute[i]) + self.tf_min > self.flatten_at
        ny = self.main.close_local("America/New_York")
        return int(ny.weekday[i]) == 4 and int(ny.minute[i]) + self.tf_min > self.weekend_ny

    # ---------------- convenience ----------------
    def scan(self, start: int = 0) -> list[Decision]:
        """Every entry decision over the prepared bars for a flat account, counting entries per local day
        (so max_per_day holds). Positions aren't simulated: that's the backtester's job."""
        out, day, today = [], None, 0
        for i in range(start, len(self.main)):
            if self.local.day[i] != day:
                day, today = self.local.day[i], 0
            ds = self.entry(i, {"position": 0, "trades_today": today})
            for d in ds:
                if d.outcome == "signal":
                    today += 1
            out.extend(ds)
        return out


def _full(env: Env, node: Node) -> np.ndarray:
    if not node.static:
        raise ExprError("state values (position, open_r ...) can't be used here")
    v = node.cached(env)
    return np.full(env.n, float(v)) if np.ndim(v) == 0 else np.asarray(v, dtype=np.float64)


def _val(v) -> float | None:
    v = float(v)
    return None if math.isnan(v) else v
