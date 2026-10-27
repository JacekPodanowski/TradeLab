"""The TSF expression compiler (STRATEGY_FORMAT.md §3.6).

An expression is parsed with Python's `ast` and only an allow-list of nodes, names and functions is
accepted; anything else is E_EXPR at load time. It compiles to a tree that evaluates

- over whole series at once (numpy float64 arrays) when it depends only on bars and indicators, and
- at one bar with the position's state (`position`, `open_r` ...) when it uses state values; the
  state-free parts are still computed once over the series and cached.

Values are float64 only. Conditions are 1.0 (true), 0.0 (false) or NaN (unknown: not enough history,
missing data). Logic is three-valued, so `not unknown` stays unknown, and only 1.0 opens or closes
anything. Division by zero gives NaN.

Extra syntax on top of Python expressions:
  $name        a params value
  name@H4      the indicator `name` computed on H4 (declared with `tf:` or `tfs:`)
  close@XAGUSD another symbol's open / high / low / close / volume on the track's timeframe: its bar that
               closed by this bar's close, unknown when it had none inside this bar (that market shut, or no
               data yet); `close@XAGUSD[1]` is its bar before. An indicator on another symbol: `symbol:` in
               its spec (strategy/engine.py)
  long / short / none   +1 / -1 / 0, for comparing states (`bias == long`)

The event calendar (config/events/, tradelab/events.py): `minutes_to(FOMC)`, `minutes_since(CPI)` and
`event(US_HOLIDAY)` read it at each bar's close; unknown wherever the calendar holds no such event that year.
"""
from __future__ import annotations

import ast
import re
from dataclasses import dataclass, field
from typing import Callable

import logging

import numpy as np

from .series import DAYS, parse_hm

log = logging.getLogger(__name__)

NAN = np.nan
TFS = ("M1", "M5", "M15", "M30", "H1", "H4", "D1")
AT_TF = re.compile(r"\b([A-Za-z_]\w*)(\.[A-Za-z_]\w*)?@(" + "|".join(TFS) + r")\b")
SYMBOL_FIELDS = ("open", "high", "low", "close", "volume")
AT_SYM = re.compile(r"\b(" + "|".join(SYMBOL_FIELDS) + r")@(?!(?:" + "|".join(TFS) + r")\b)([A-Z][A-Z0-9]{2,11})\b")
PARAM = re.compile(r"\$([A-Za-z_]\w*)")
STATE_ENTRY = ("position", "trades_today")
STATE_CLOSE = ("entry_price", "bars_in_trade", "open_r")
CONSTS = {"true": 1.0, "false": 0.0, "True": 1.0, "False": 0.0, "long": 1.0, "short": -1.0, "none": 0.0}
FUNCS = ("cross_above", "cross_below", "highest", "lowest", "rising", "falling", "bars_since", "between",
         "abs", "min", "max", "round", "time_in", "time_is", "weekday_in", "pips", "points", "pct",
         "day_of_month", "month_of_year", "trading_days_to_month_end", "nth_weekday", "hour_of_day", "day_of_week",
         "mean", "stdev", "zscore", "event", "minutes_to", "minutes_since")
EVENT_FUNCS = ("event", "minutes_to", "minutes_since")


class ExprError(ValueError):
    """An expression that doesn't compile (E_EXPR)."""


def symbol_refs(obj, skip=("python",)) -> set[str]:
    """The other symbols a document's expressions read with `close@XAGUSD` (every string, the python block aside)."""
    out: set[str] = set()
    if isinstance(obj, str):
        out |= {m.group(2) for m in AT_SYM.finditer(obj)}
    elif isinstance(obj, dict):
        for k, v in obj.items():
            if k not in skip:
                out |= symbol_refs(v, skip)
    elif isinstance(obj, (list, tuple)):
        for v in obj:
            out |= symbol_refs(v, skip)
    return out


@dataclass
class Scope:
    """What names an expression may use."""
    series: set[str] = field(default_factory=set)           # keys the environment provides: close, atr, asia.high, rsi@H4 ...
    multi: dict[str, list[str]] = field(default_factory=dict)  # indicator -> outputs, for helpful errors
    params: dict = field(default_factory=dict)
    state: set[str] = field(default_factory=lambda: set(STATE_ENTRY))
    consts: dict[str, float] = field(default_factory=dict)  # grade thresholds etc.
    bool_names: dict[str, str] = field(default_factory=dict)  # bare name in a boolean place -> key of a 1/0 series
    py_conditions: set[str] = field(default_factory=set)
    context: set[str] = field(default_factory=set)           # keys from another timeframe than the track's (ema@H4, atr_d)

    def with_(self, **kw) -> "Scope":
        s = Scope(set(self.series), dict(self.multi), dict(self.params), set(self.state), dict(self.consts),
                  dict(self.bool_names), set(self.py_conditions), set(self.context))
        for k, v in kw.items():
            setattr(s, k, v)
        return s


class Env:
    """The values one track evaluates against: series by key, plus helpers for time and symbol units."""

    def __init__(self, series: dict[str, np.ndarray], n: int, minute=None, weekday=None, point: float = 0.00001,
                 pip: float | None = None, close=None, py: dict[str, Callable] | None = None, day=None, ts=None,
                 calendar=None):
        self.series, self.n = series, n
        self.minute, self.weekday = minute, weekday
        self.day = day                                            # local date of the bar close, days since 1970-01-01
        self.ts = ts                                              # the bar close, epoch seconds UTC (the event calendar)
        self.calendar = calendar                                  # events.Calendar; None: config/events/ on first use
        self.point, self.pip = point, pip if pip is not None else point * 10
        self.close = close if close is not None else series.get("close")
        self.py = py or {}
        self.cache: dict[int, tuple] = {}                        # id(node) -> (node, values): holding the node keeps its id
        self.ctx: dict[str, tuple[np.ndarray, np.ndarray]] = {}   # context key -> (its own bars' values, main -> its bar)

    def tf_shift(self, key: str, k: int, aligned) -> np.ndarray:
        """`key[k]` for a context-timeframe value: k bars back on ITS timeframe, then aligned to the track."""
        if key not in self.ctx:                                   # e.g. an example env: plain values only
            return shift(_as_series(self, aligned), k)
        raw, idx = self.ctx[key]
        j = idx - k
        return np.where(j >= 0, raw[np.clip(j, 0, None)], NAN) if len(raw) else np.full(self.n, NAN)

    def get(self, key: str) -> np.ndarray:
        try:
            return self.series[key]
        except KeyError:
            raise ExprError(f"no values for {key!r} in this track") from None


# ---------------- three-valued helpers (float64 in, float64 out) ----------------
def truth(x) -> np.ndarray:
    """1.0 where x is a non-zero number, 0.0 where zero, NaN where unknown."""
    x = np.asarray(x, dtype=np.float64)
    return np.where(np.isnan(x), NAN, (x != 0).astype(np.float64))


def is_true(x) -> np.ndarray:
    """A plain bool array: only 1.0 counts."""
    return np.asarray(x, dtype=np.float64) == 1.0


def _and(a, b):
    a, b = truth(a), truth(b)
    return np.where((a == 0) | (b == 0), 0.0, np.where(np.isnan(a) | np.isnan(b), NAN, 1.0))


def _or(a, b):
    a, b = truth(a), truth(b)
    return np.where((a == 1) | (b == 1), 1.0, np.where(np.isnan(a) | np.isnan(b), NAN, 0.0))


def _not(a):
    a = truth(a)
    return np.where(np.isnan(a), NAN, 1.0 - a)


def _cmp(op, a, b):
    a, b = np.asarray(a, dtype=np.float64), np.asarray(b, dtype=np.float64)
    with np.errstate(invalid="ignore"):
        r = op(a, b).astype(np.float64)
    return np.where(np.isnan(a) | np.isnan(b), NAN, r)


def _div(a, b):
    a, b = np.asarray(a, dtype=np.float64), np.asarray(b, dtype=np.float64)
    with np.errstate(divide="ignore", invalid="ignore"):
        r = a / b
    return np.where(b == 0, NAN, r)


def shift(x, k: int) -> np.ndarray:
    x = np.asarray(x, dtype=np.float64)
    if x.ndim == 0 or k == 0:
        return x
    out = np.full(len(x), NAN)
    if k < len(x):
        out[k:] = x[:-k]
    return out


CMP = {ast.Lt: np.less, ast.LtE: np.less_equal, ast.Gt: np.greater, ast.GtE: np.greater_equal,
       ast.Eq: np.equal, ast.NotEq: np.not_equal}
BIN = {ast.Add: np.add, ast.Sub: np.subtract, ast.Mult: np.multiply}


# ---------------- compiled nodes ----------------
class Node:
    static = True
    names: frozenset = frozenset()          # series keys used (for requirements and examples)

    def series(self, env: Env):
        raise NotImplementedError

    def at(self, env: Env, i: int, st: dict) -> float:
        v = self.cached(env)
        return float(v) if np.ndim(v) == 0 else float(v[i])

    def cached(self, env: Env):
        k = id(self)
        hit = env.cache.get(k)
        if hit is None or hit[0] is not self:                     # a freed node's id can be reused (tools audit A-23)
            hit = env.cache[k] = (self, self.series(env))
        return hit[1]


class Const(Node):
    def __init__(self, v):
        self.v = v

    def series(self, env):
        return np.float64(self.v) if not isinstance(self.v, str) else self.v

    def at(self, env, i, st):
        return self.v


class Ref(Node):
    def __init__(self, key):
        self.key, self.names = key, frozenset([key])

    def series(self, env):
        return env.get(self.key)


class State(Node):
    static = False

    def __init__(self, key):
        self.key = key

    def at(self, env, i, st):
        v = st.get(self.key)
        return NAN if v is None else float(v)


class Op(Node):
    """Any combination of children; `vec` works on arrays and on 0-d values alike."""

    def __init__(self, vec, *kids):
        self.vec, self.kids = vec, kids
        self.static = all(k.static for k in kids)
        self.names = frozenset().union(*(k.names for k in kids)) if kids else frozenset()

    def series(self, env):
        return self.vec(*(k.cached(env) for k in self.kids))

    def at(self, env, i, st):
        if self.static:
            return Node.at(self, env, i, st)
        return float(self.vec(*(np.float64(k.at(env, i, st)) for k in self.kids)))


class SeriesFn(Node):
    """A function that needs history (lookback, crosses, highest ...): its arguments must be state-free."""

    def __init__(self, vec, *kids, what="this"):
        if not all(k.static for k in kids):
            raise ExprError(f"{what} needs a series; state values like open_r have no history")
        self.vec, self.kids = vec, kids
        self.names = frozenset().union(*(k.names for k in kids))

    def series(self, env):
        return self.vec(env, *(k.cached(env) for k in self.kids))


# ---------------- functions ----------------
def _as_series(env, x):
    x = np.asarray(x, dtype=np.float64)
    return np.full(env.n, float(x)) if x.ndim == 0 else x


def f_cross_above(env, a, b):
    a, b = _as_series(env, a), _as_series(env, b)
    return _and(_cmp(np.greater, a, b), _cmp(np.less_equal, shift(a, 1), shift(b, 1)))


def f_cross_below(env, a, b):
    a, b = _as_series(env, a), _as_series(env, b)
    return _and(_cmp(np.less, a, b), _cmp(np.greater_equal, shift(a, 1), shift(b, 1)))


def _rolling(env, x, n, fn):
    from .indicators import _window
    x = _as_series(env, x)
    return _window(x, n, fn)


def f_zscore(env, x, n):
    """(x - its mean) / its SD over the last n bars, as the zscore indicator (0 where the SD is 0)."""
    from .indicators import sma_, stdev_
    x = _as_series(env, x)
    m, sd = sma_(x, n), stdev_(x, n)
    with np.errstate(divide="ignore", invalid="ignore"):
        z = np.where(sd > 0, (x - m) / sd, 0.0)
    return np.where(np.isnan(sd) | np.isnan(x), NAN, z)


def f_rising(env, x, n):
    d = np.diff(_as_series(env, x), prepend=NAN)
    return _rolling(env, _cmp(np.greater, d, 0.0), n, np.min)


def f_falling(env, x, n):
    d = np.diff(_as_series(env, x), prepend=NAN)
    return _rolling(env, _cmp(np.less, d, 0.0), n, np.min)


def f_bars_since(env, c):
    c = _as_series(env, c)
    out = np.full(len(c), NAN)
    last = None
    for i, v in enumerate(c):
        if v == 1.0:
            last = i
        if last is not None:
            out[i] = i - last
    return out


def f_time_in(env, a: str, b: str):
    lo, hi = parse_hm(a), parse_hm(b)
    m = env.minute
    r = (m >= lo) & (m <= hi) if lo <= hi else (m >= lo) | (m <= hi)       # a window across midnight wraps
    return r.astype(np.float64)


def f_time_is(env, a: str):
    return (env.minute == parse_hm(a)).astype(np.float64)


DAY, MONTH = np.timedelta64(1, "D"), np.timedelta64(1, "M")


def _dates(env):
    return None if env.day is None else np.asarray(env.day, dtype=np.int64).astype("datetime64[D]")


def f_day_of_month(env):
    """1..31 of the bar close's local date (unknown without a date)."""
    d = _dates(env)
    if d is None:
        return np.full(env.n, NAN)
    return ((d - d.astype("datetime64[M]")).astype(np.int64) + 1).astype(np.float64)


def f_month_of_year(env):
    """1..12 of the bar close's local date (unknown without a date)."""
    d = _dates(env)
    if d is None:
        return np.full(env.n, NAN)
    return ((d.astype("datetime64[M]").astype(np.int64) % 12) + 1).astype(np.float64)


def f_trading_days_to_month_end(env):
    """Weekdays left in the month after this one: 0 on the month's last weekday (holidays aren't known)."""
    d = _dates(env)
    if d is None:
        return np.full(env.n, NAN)
    nxt = (d.astype("datetime64[M]") + MONTH).astype("datetime64[D]")          # the 1st of the next month
    return np.busday_count(d + DAY, nxt).astype(np.float64)


def f_nth_weekday(env, n: int, wd: int):
    """True on the n-th `wd` of the month (n = 1..5), or its last one (n = -1): e.g. the third Friday."""
    d = _dates(env)
    if d is None:
        return np.full(env.n, NAN)
    dom = (d - d.astype("datetime64[M]")).astype(np.int64) + 1
    if n > 0:
        hit = (dom - 1) // 7 + 1 == n
    else:
        days = ((d.astype("datetime64[M]") + MONTH).astype("datetime64[D]") - d.astype("datetime64[M]").astype("datetime64[D]")).astype(np.int64)
        hit = dom + 7 > days
    return ((np.asarray(env.weekday) == wd) & hit).astype(np.float64)


def f_hour_of_day(env):
    """0..24 (exclusive): the bar close's local time of day in hours, e.g. 14.5 for 14:30 (unknown without a time)."""
    if env.minute is None:
        return np.full(env.n, NAN)
    return np.asarray(env.minute, dtype=np.float64) / 60.0


def f_day_of_week(env):
    """0 (Monday) .. 6 (Sunday): the bar close's local weekday (unknown without one)."""
    if env.weekday is None:
        return np.full(env.n, NAN)
    wd = np.asarray(env.weekday, dtype=np.float64)
    return np.where(wd < 0, NAN, wd)


def _calendar(env):
    """The event calendar, loaded once per environment (events.load_calendar is itself cached by file time). A file
    that doesn't load leaves the calendar empty, so every event reads unknown, never false (tradelab events check)."""
    if env.calendar is None:
        from ..events import Calendar, load_calendar
        try:
            env.calendar = load_calendar()
        except (OSError, ValueError) as e:
            log.warning("the event calendar doesn't load (%s): every event is unknown", e)
            env.calendar = Calendar([])
    return env.calendar


def f_event(env, fn: str, kind: str):
    """event(K) / minutes_to(K) / minutes_since(K) at each bar close; unknown without bar times or calendar."""
    if env.ts is None:
        return np.full(env.n, NAN)
    cal = _calendar(env)
    if fn == "event":
        return cal.on_day_series(env.ts, kind)
    return cal.minutes_to_series(env.ts, kind) if fn == "minutes_to" else cal.minutes_since_series(env.ts, kind)


def f_weekday_in(env, *days: str):
    want = [DAYS.index(d) for d in days]
    return np.isin(env.weekday, want).astype(np.float64)


class Compiler:
    def __init__(self, scope: Scope):
        self.scope = scope

    # public
    def compile(self, text) -> Node:
        """An expression string, a number, or a condition tree: {all: [...]}, {any: [...]}, {not: ...}."""
        if isinstance(text, dict):
            if len(text) != 1 or next(iter(text)) not in ("all", "any", "not"):
                raise ExprError(f"a condition tree has exactly one of all: / any: / not:, got {sorted(text)}")
            (k, v), = text.items()
            if k == "not":
                return Op(_not, self.compile(v))
            if not isinstance(v, list) or not v:
                raise ExprError(f"{k}: needs a list of conditions")
            out = self.compile(v[0])
            for item in v[1:]:
                out = Op(_and if k == "all" else _or, out, self.compile(item))
            return out
        if isinstance(text, list):
            return self.compile({"all": text})
        if isinstance(text, bool):
            return Const(1.0 if text else 0.0)
        if isinstance(text, (int, float)):
            return Const(float(text))
        if not isinstance(text, str) or not text.strip():
            raise ExprError(f"expected an expression, got {text!r}")
        src = PARAM.sub(lambda m: f"__p_{m.group(1)}", text.strip())
        src = AT_SYM.sub(lambda m: f"{m.group(1)}__sym__{m.group(2)}", src)
        src = AT_TF.sub(lambda m: f"{m.group(1)}__at__{m.group(3)}{m.group(2) or ''}", src)
        try:
            tree = ast.parse(src, mode="eval")
        except SyntaxError as e:
            raise ExprError(f"doesn't parse: {e.msg} in {text!r}") from None
        return self.node(tree.body, boolean=True)

    # nodes
    def node(self, n, boolean=False) -> Node:
        if isinstance(n, ast.BoolOp):
            kids = [self.node(v, boolean=True) for v in n.values]
            op = _and if isinstance(n.op, ast.And) else _or
            out = kids[0]
            for k in kids[1:]:
                out = Op(op, out, k)
            return out
        if isinstance(n, ast.UnaryOp):
            if isinstance(n.op, ast.Not):
                return Op(_not, self.node(n.operand, boolean=True))
            if isinstance(n.op, ast.USub):
                return Op(np.negative, self.node(n.operand))
            if isinstance(n.op, ast.UAdd):
                return self.node(n.operand)
        if isinstance(n, ast.BinOp):
            a, b = self.node(n.left), self.node(n.right)
            if isinstance(n.op, ast.Div):
                return Op(_div, a, b)
            if type(n.op) in BIN:
                return Op(BIN[type(n.op)], a, b)
            raise ExprError(f"operator {type(n.op).__name__} isn't allowed (use + - * /)")
        if isinstance(n, ast.Compare):
            left, out = self.node(n.left), None
            for op, right in zip(n.ops, n.comparators):
                if type(op) not in CMP:
                    raise ExprError(f"comparison {type(op).__name__} isn't allowed")
                r = self.node(right)
                c = Op(lambda a, b, f=CMP[type(op)]: _cmp(f, a, b), left, r)
                out, left = (c if out is None else Op(_and, out, c)), r
            return out
        if isinstance(n, ast.Constant):
            if isinstance(n.value, bool):
                return Const(1.0 if n.value else 0.0)
            if isinstance(n.value, (int, float)):
                return Const(float(n.value))
            if isinstance(n.value, str):
                raise ExprError(f'text {n.value!r} is only allowed as a time, e.g. time_in("07:00", "10:00")')
            raise ExprError(f"constant {n.value!r} isn't allowed")
        if isinstance(n, ast.Name):
            return self.name(n.id, boolean)
        if isinstance(n, ast.Attribute):
            if not isinstance(n.value, ast.Name) or n.attr.startswith("_"):
                raise ExprError("only indicator outputs can be read with a dot, e.g. asia.high")
            return self.name(f"{n.value.id}.{n.attr}", boolean)
        if isinstance(n, ast.Subscript):
            k = n.slice
            if not (isinstance(k, ast.Constant) and isinstance(k.value, int) and not isinstance(k.value, bool) and k.value >= 0):
                if isinstance(k, ast.Name) and k.id.startswith("__p_"):
                    v = self.param(k.id[4:])
                    if isinstance(v, (int, float)) and float(v) == int(v) and v >= 0:
                        return self.lookback(self.node(n.value), int(v))
                raise ExprError("lookback must be a whole number >= 0, e.g. close[1]")
            return self.lookback(self.node(n.value), k.value)
        if isinstance(n, ast.Call):
            return self.call(n)
        raise ExprError(f"{type(n).__name__} isn't allowed in an expression")

    def lookback(self, node: Node, k: int) -> Node:
        if isinstance(node, Ref) and node.key in self.scope.context:        # ema@H4[1] = the H4 bar before
            return SeriesFn(lambda env, x, key=node.key: env.tf_shift(key, k, x), node, what="x[n]")
        if node.names & self.scope.context:
            raise ExprError("a lookback over another timeframe's value goes on the value itself, "
                            "e.g. ema@H4[1] - close[1], not (ema@H4 - close)[1]")
        return SeriesFn(lambda env, x: shift(_as_series(env, x), k), node, what="x[n]")

    def event_kind(self, a, fn: str) -> str:
        """The event kind named in event(FOMC) / minutes_to("CPI") / minutes_since($kind)."""
        from ..events import KINDS
        if isinstance(a, ast.Name) and a.id.startswith("__p_"):
            k = self.param(a.id[4:])
        elif isinstance(a, ast.Name):
            k = a.id
        elif isinstance(a, ast.Constant) and isinstance(a.value, str):
            k = a.value
        else:
            k = None
        if not isinstance(k, str) or k not in KINDS:
            raise ExprError(f"{fn}(): name an event kind, e.g. {fn}(FOMC) (known: {', '.join(sorted(KINDS))})")
        return k

    def param(self, name):
        if name not in self.scope.params:
            raise ExprError(f"unknown parameter ${name}")
        v = self.scope.params[name]
        if isinstance(v, bool):
            return 1.0 if v else 0.0
        return v

    def name(self, ident: str, boolean: bool) -> Node:
        if ident.startswith("__p_"):
            v = self.param(ident[4:])
            if isinstance(v, str):
                raise ExprError(f"parameter ${ident[4:]} is text; text is only allowed as a time argument")
            if not isinstance(v, (int, float)):
                raise ExprError(f"parameter ${ident[4:]} must be a number or true/false")
            return Const(float(v))
        base, _, rest = ident.partition(".")
        if "__at__" in base:
            ind, tf = base.split("__at__")
            key = f"{ind}.{rest}@{tf}" if rest else f"{ind}@{tf}"
            shown = f"{ind}{'.' + rest if rest else ''}@{tf}"
        elif "__sym__" in base:
            fld, sym = base.split("__sym__")
            key = shown = f"{fld}@{sym}"
        else:
            key = shown = ident
        if boolean and key in self.scope.bool_names:
            return Ref(self.scope.bool_names[key])
        if key in self.scope.consts:
            return Const(float(self.scope.consts[key]))
        if key in CONSTS:
            return Const(CONSTS[key])
        if key in self.scope.state:
            return State(key)
        if key in STATE_ENTRY + STATE_CLOSE:
            raise ExprError(f"{key} can only be used in close rules" if key in STATE_CLOSE else f"{key} isn't available here")
        if key in self.scope.series:
            return Ref(key)
        plain = key.split("@")[0]
        if plain in self.scope.multi:
            outs = ", ".join(f"{plain}.{o}" for o in self.scope.multi[plain])
            raise ExprError(f"{shown} has several outputs, pick one: {outs}")
        if "__sym__" in base:
            raise ExprError(f"{shown}: no bars of {shown.split('@')[1]} in this track")
        if "@" in key:
            raise ExprError(f"{shown}: the indicator isn't computed on that timeframe (add it to `tf:`/`tfs:`)")
        raise ExprError(f"unknown name {shown!r}")

    def call(self, n: ast.Call) -> Node:
        if n.keywords:
            raise ExprError("functions take positional arguments only")
        f = n.func
        if isinstance(f, ast.Attribute) and isinstance(f.value, ast.Name) and f.value.id == "py":
            if f.attr not in self.scope.py_conditions:
                raise ExprError(f"py.{f.attr}() isn't a @condition in the python block")
            if n.args:
                raise ExprError(f"py.{f.attr}() takes no arguments")
            return SeriesFn(lambda env, name=f.attr: env.py[name](env))
        if not isinstance(f, ast.Name) or f.id not in FUNCS:
            name = f.id if isinstance(f, ast.Name) else ast.unparse(f)
            raise ExprError(f"unknown function {name}() (allowed: {', '.join(FUNCS)}, py.<name>)")
        name, args = f.id, n.args

        def need(k):
            if len(args) != k:
                raise ExprError(f"{name}() takes {k} argument{'s' if k > 1 else ''}")

        def whole(a) -> int:
            node = self.node(a)
            if not isinstance(node, Const) or isinstance(node.v, str) or float(node.v) != int(node.v) or node.v < 1:
                raise ExprError(f"{name}(): the length must be a whole number >= 1 (or a $param)")
            return int(node.v)

        def text(a) -> str:
            if isinstance(a, ast.Constant) and isinstance(a.value, str):
                v = a.value
            elif isinstance(a, ast.Name) and a.id.startswith("__p_") and isinstance(self.param(a.id[4:]), str):
                v = self.param(a.id[4:])
            else:
                raise ExprError(f'{name}(): expected a time like "09:30" (or a text $param)')
            try:
                parse_hm(v)
            except ValueError as e:
                raise ExprError(f"{name}(): {e}") from None
            return v

        if name in ("cross_above", "cross_below"):
            need(2)
            fn = f_cross_above if name == "cross_above" else f_cross_below
            return SeriesFn(fn, self.node(args[0]), self.node(args[1]), what=f"{name}()")
        if name in ("highest", "lowest"):
            need(2)
            k = whole(args[1])
            fn = np.max if name == "highest" else np.min
            return SeriesFn(lambda env, x: _rolling(env, x, k, fn), self.node(args[0]), what=f"{name}()")
        if name in ("mean", "stdev", "zscore"):
            need(2)
            k = whole(args[1])
            if name == "zscore":
                return SeriesFn(lambda env, x: f_zscore(env, x, k), self.node(args[0]), what="zscore()")
            fn = np.mean if name == "mean" else np.std
            return SeriesFn(lambda env, x: _rolling(env, x, k, fn), self.node(args[0]), what=f"{name}()")
        if name in ("rising", "falling"):
            need(2)
            k = whole(args[1])
            fn = f_rising if name == "rising" else f_falling
            return SeriesFn(lambda env, x: fn(env, x, k), self.node(args[0]), what=f"{name}()")
        if name == "bars_since":
            need(1)
            return SeriesFn(f_bars_since, self.node(args[0], boolean=True), what="bars_since()")
        if name == "between":
            need(3)
            x, lo, hi = (self.node(a) for a in args)
            return Op(lambda x, lo, hi: _and(_cmp(np.greater_equal, x, lo), _cmp(np.less_equal, x, hi)), x, lo, hi)
        if name == "abs":
            need(1)
            return Op(np.abs, self.node(args[0]))
        if name in ("min", "max"):
            if len(args) < 2:
                raise ExprError(f"{name}() takes two or more arguments")
            fn = np.minimum if name == "min" else np.maximum        # NaN in -> NaN out
            out = self.node(args[0])
            for a in args[1:]:
                out = Op(fn, out, self.node(a))
            return out
        if name == "round":
            if len(args) not in (1, 2):
                raise ExprError("round() takes 1 or 2 arguments")
            d = whole(args[1]) if len(args) == 2 else 0
            return Op(lambda x: np.round(x, d), self.node(args[0]))
        if name == "time_in":
            need(2)
            a, b = text(args[0]), text(args[1])
            return SeriesFn(lambda env: f_time_in(env, a, b))
        if name == "time_is":
            need(1)
            a = text(args[0])
            return SeriesFn(lambda env: f_time_is(env, a))
        if name == "weekday_in":
            days = []
            for a in args:
                d = a.id if isinstance(a, ast.Name) else a.value if isinstance(a, ast.Constant) else None
                if not isinstance(d, str) or d.lower() not in DAYS:
                    raise ExprError("weekday_in() takes day names: mon tue wed thu fri sat sun")
                days.append(d.lower())
            if not days:
                raise ExprError("weekday_in() needs at least one day")
            return SeriesFn(lambda env: f_weekday_in(env, *days))
        if name in ("day_of_month", "month_of_year", "trading_days_to_month_end", "hour_of_day", "day_of_week"):
            need(0)
            fn = {"day_of_month": f_day_of_month, "month_of_year": f_month_of_year,
                  "trading_days_to_month_end": f_trading_days_to_month_end, "hour_of_day": f_hour_of_day,
                  "day_of_week": f_day_of_week}[name]
            return SeriesFn(lambda env: fn(env))
        if name == "nth_weekday":
            need(2)
            a0 = args[0]
            neg = isinstance(a0, ast.UnaryOp) and isinstance(a0.op, ast.USub)
            k = self.node(a0.operand if neg else a0)
            if isinstance(k, Const) and not isinstance(k.v, str) and neg:
                k = Const(-float(k.v))
            if not isinstance(k, Const) or isinstance(k.v, str) or float(k.v) not in (1, 2, 3, 4, 5, -1):
                raise ExprError("nth_weekday(n, day): n is 1..5, or -1 for the last one, e.g. nth_weekday(3, fri)")
            a = args[1]
            day = a.id if isinstance(a, ast.Name) else a.value if isinstance(a, ast.Constant) else None
            if not isinstance(day, str) or day.lower() not in DAYS:
                raise ExprError("nth_weekday(n, day): day is mon tue wed thu fri sat sun")
            nn, wd = int(k.v), DAYS.index(day.lower())
            return SeriesFn(lambda env: f_nth_weekday(env, nn, wd))
        if name in EVENT_FUNCS:
            need(1)
            kind = self.event_kind(args[0], name)
            return SeriesFn(lambda env: f_event(env, name, kind))
        if name in ("pips", "points", "pct"):
            need(1)
            x = self.node(args[0])
            if name == "pct":
                return SeriesFn(lambda env, v: np.asarray(v) / 100.0 * env.close, x, what="pct()")
            unit = "pip" if name == "pips" else "point"
            return SeriesFn(lambda env, v: np.asarray(v) * getattr(env, unit), x, what=f"{name}()")
        raise ExprError(f"unknown function {name}()")          # pragma: no cover


def compile_expr(text, scope: Scope) -> Node:
    return Compiler(scope).compile(text)


def check(text, scope: Scope) -> str | None:
    """None when `text` compiles in `scope`, else the error message."""
    try:
        compile_expr(text, scope)
        return None
    except ExprError as e:
        return str(e)


def evaluate(node: Node, env: Env) -> np.ndarray:
    """A state-free expression over the whole series (a full-length float64 array)."""
    if not node.static:
        raise ExprError("this expression uses state values; evaluate it bar by bar with .at()")
    return _as_series(env, node.cached(env))
