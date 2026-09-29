"""The optional `python:` block (STRATEGY_FORMAT.md §3.14): custom indicators, conditions and an on_bar hook.

The code is trusted and reviewed before use; it only computes values and returns signals. The
validator compiles it but runs it only with --run-python, so a file in strategies/_inbox/ is never
executed by `tradelab validate`.
"""
from __future__ import annotations

import time
from dataclasses import dataclass

import numpy as np

SLOW_S = 1.0


class PyError(ValueError):
    pass


class PyBlock:
    def __init__(self, code: str, name: str = "<strategy>"):
        try:
            compiled = compile(code, f"{name}:python", "exec")
        except SyntaxError as e:
            raise PyError(f"line {e.lineno}: {e.msg}") from None
        self.indicators: dict[str, tuple] = {}
        self.conditions: dict = {}
        self.code = compiled
        self.on_bar = None
        self._ran = False

    @staticmethod
    def names(code: str) -> tuple[dict[str, list[str]], set[str], bool]:
        """({indicator: outputs}, conditions, has on_bar) without running anything: read from the syntax tree."""
        import ast
        try:
            tree = ast.parse(code)
        except SyntaxError:
            return {}, set(), False
        ind, cond, hook = {}, set(), False
        for n in tree.body:
            if isinstance(n, ast.FunctionDef):
                for d in n.decorator_list:
                    f = d.func if isinstance(d, ast.Call) else d
                    if isinstance(f, ast.Name) and f.id == "indicator":
                        outs = ["value"]
                        for kw in (d.keywords if isinstance(d, ast.Call) else []):
                            if kw.arg == "outputs":
                                try:
                                    outs = [str(x) for x in ast.literal_eval(kw.value)]
                                except ValueError:
                                    pass
                        ind[n.name] = outs
                    if isinstance(f, ast.Name) and f.id == "condition":
                        cond.add(n.name)
                hook = hook or n.name == "on_bar"
        return ind, cond, hook

    def run(self) -> "PyBlock":
        """Execute the block once, collecting what it defines."""
        if self._ran:
            return self
        ns: dict = {"__name__": "tsf_python", "np": np}

        def indicator(outputs=("value",)):
            def deco(fn):
                self.indicators[fn.__name__] = (fn, list(outputs))
                return fn
            return deco

        def condition(fn):
            self.conditions[fn.__name__] = fn
            return fn
        ns["indicator"], ns["condition"] = indicator, condition
        exec(self.code, ns)                                   # noqa: S102 - reviewed strategy code, see module doc
        self.on_bar = ns.get("on_bar")
        self._ran = True
        return self

    def indicator(self, name: str, series, args: dict) -> dict[str, np.ndarray]:
        fn, outputs = self.run().indicators[name]
        t0 = time.monotonic()
        res = fn(series, **args)
        if time.monotonic() - t0 > SLOW_S:
            import logging
            logging.getLogger(__name__).warning("W-SLOWPY: py.%s took %.1fs", name, time.monotonic() - t0)
        if isinstance(res, dict):
            vals = {k: res[k] for k in outputs}
        elif len(outputs) == 1:
            vals = {outputs[0]: res}
        else:
            vals = dict(zip(outputs, res))
        out = {}
        for k, v in vals.items():
            a = np.asarray(v, dtype=np.float64)
            if a.shape != (len(series),):
                raise PyError(f"py.{name} output {k!r} has {a.shape}, expected ({len(series)},)")
            out[k] = a
        return out


class At(float):
    """A value at one bar that also reads its history: ctx["atr"][20] is atr 20 bars ago."""

    def __new__(cls, arr, i):
        v = float(arr[i]) if 0 <= i < len(arr) else float("nan")
        obj = super().__new__(cls, v)
        obj._arr, obj._i = arr, i
        return obj

    def __getitem__(self, k: int) -> float:
        j = self._i - int(k)
        return float(self._arr[j]) if 0 <= j < len(self._arr) else float("nan")


@dataclass
class Request:
    side: str
    sl: float
    tp: float | None = None
    tp_r: float | None = None


class BarCtx:
    """What python conditions and on_bar see at one bar: read-only values, the time, the track state."""

    def __init__(self, env, i: int, state: dict | None = None, symbol: str = "", tf: str = "", time=None):
        self._env, self.i = env, i
        st = state or {}
        self.position = int(st.get("position", 0) or 0)
        self.trades_today = int(st.get("trades_today", 0) or 0)
        self.symbol, self.tf, self.time = symbol, tf, time

    def __getitem__(self, key: str) -> At:
        return At(self._env.get(key), self.i)

    def open_long(self, sl: float, tp: float | None = None, tp_r: float | None = None) -> Request:
        return Request("long", float(sl), tp, tp_r)

    def open_short(self, sl: float, tp: float | None = None, tp_r: float | None = None) -> Request:
        return Request("short", float(sl), tp, tp_r)


def condition_series(fn, env) -> np.ndarray:
    """A @condition evaluated on every bar (1.0 / 0.0; an exception at a bar gives NaN there)."""
    out = np.full(env.n, np.nan)
    for i in range(env.n):
        try:
            out[i] = 1.0 if fn(BarCtx(env, i)) else 0.0
        except Exception:                                     # noqa: BLE001 - E-PY: skip the bar, keep running
            out[i] = np.nan
    return out
