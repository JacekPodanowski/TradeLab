"""The measured cost model (the Execution Lab, part 1: IDEAS.md D-03, T-157): what the demo's fills really cost,
beside config/costs.yaml.

From the journal, every fill the Trader made, one sample each:
- entry slippage (opens): a market order against the bar close's quote, the price the backtest fills at (A-25: its
  `slippage` against the fresh quote it took + the `drift` from the bar close's quote to that one, which the order
  row records; older rows, before the fresh quote, measured against the bar close's quote already), a stop or limit
  entry against its order price (`order_type`); + = worse for us
- the drift alone (kind `drift`): what the Trader's delay cost a market entry, shown beside it, never a proposal
- exit slippage (trades): a stop exit (SL, BE, TRAIL) against the stop it left on, a take-profit against its
  target; offline closes are left out (a gap while the Trader was away is not a fill)
- the spread (opens): the quote's ask - bid at the signal bar's close, the moment the Trader acted
- the swap (trades held over a rollover, A-02): what the broker charged (the trade row's `swap`, money) per unit and
  night in price units, as config/costs.yaml writes it (negative = paid): swap x |entry - initial stop| / (risk at
  the fill x nights), the nights counted as the backtester counts them (backtest/extra.py `nights`, the triple day
  three times); no contract size needed, the risk at the fill carries it. Per symbol x side, no hours

per symbol x order type x local hour (the symbol's `spread_by_hour` timezone in config/costs.yaml, the hours the
model prices): the count, the median and its 90% interval (distribution-free, from order statistics), against the
model's figure for the same order type and hour (backtest/fills.py: a stop pays `slippage`, a market order
`market_slip` x `slippage`, a limit or a take-profit nothing; the spread is `spread` x the hour's factor).

**A proposal, never the switch:** where >= MIN_FILLS fills of one symbol and type give an interval that excludes
the model, COSTS.md writes the suggested config/costs.yaml value. Changing config/costs.yaml stays a reviewed step
(the Executor's): it moves every backtest. Fewer fills are descriptive only. A fill better than a model of 0 (a
limit or target filled in our favour) is never credited: the suggestion stays 0.
"""
from __future__ import annotations

import csv
import io
import math
import statistics
from datetime import datetime

from ..backtest.extra import _hour, extra_for, nights, spread_factor
from ..execution.costs import load_costs
from ..symbols import trading_day
from .clean import _f, ts

MIN_FILLS = 30
LEVEL = 0.90
TYPES = ("market", "stop", "limit", "sl_exit", "tp_exit")
SWAPS = ("swap_long", "swap_short")
STOP_EXITS = ("SL", "BE", "TRAIL")
SIGN = {"long": 1, "short": -1, "buy": 1, "sell": -1}
TF_S = {"M1": 60, "M5": 300, "M15": 900, "M30": 1800, "H1": 3600, "H4": 14400, "D1": 86400}


def median_ci(xs: list[float], level: float = LEVEL) -> tuple[float | None, float | None]:
    """The distribution-free interval of the median: the order statistics x(k) and x(n-k+1) with the largest k
    whose binomial tail P(Bin(n, 1/2) < k) stays within (1 - level) / 2. (None, None) when n is too small."""
    n = len(xs)
    if n == 0:
        return None, None
    s = sorted(xs)
    tail, cum, k = (1 - level) / 2, 0.0, 0
    for i in range(n):
        cum += math.comb(n, i) / 2 ** n
        if cum > tail:
            break
        k = i + 1
    if k == 0:
        return None, None
    return s[k - 1], s[n - k]


def _sign(side) -> int:
    return SIGN.get(str(side or "").lower(), 0)


def drift_by_position(orders: list[dict]) -> dict[str, float]:
    """{position_id: drift} from the order rows that recorded it (execution/trading.py, a market order)."""
    out = {}
    for o in orders:
        d, pid = _f(o.get("drift")), o.get("position_id")
        if d is not None and pid:
            out[str(pid)] = d
    return out


def samples(opens: list[dict], trades: list[dict], drift: dict[str, float] | None = None) -> list[dict]:
    """One {kind, symbol, type, t, value} per measured fill (price units); slippage + = worse for us. `drift`
    ({position_id: drift}, drift_by_position) adds each market entry's delay to its slippage."""
    out, seen, drift = [], set(), drift or {}
    for o in opens:
        pid = str(o.get("position_id"))
        if pid in seen:
            continue
        seen.add(pid)
        sym = str(o.get("symbol") or "")
        bar = _f(o.get("open_bar"))
        t_quote = bar + TF_S.get(str(o.get("tf") or ""), 0) if bar is not None else None
        t_fill = ts(o.get("opened_at") or o.get("time"))
        t_fill = t_fill.timestamp() if t_fill else t_quote
        typ = str(o.get("order_type") or "market")
        slip = _f(o.get("slippage"))
        d = (_f(o.get("drift")) if o.get("drift") is not None else drift.get(pid)) if typ == "market" else None
        if sym and slip is not None and t_fill is not None and typ in TYPES:
            out.append({"kind": "slippage", "symbol": sym, "type": typ, "t": t_fill,
                        "value": slip + d if d is not None else slip})
        if sym and d is not None and t_fill is not None:
            out.append({"kind": "drift", "symbol": sym, "type": typ, "t": t_fill, "value": d})
        spread = _f(o.get("spread"))
        t_sp = t_quote if t_quote is not None else t_fill
        if sym and spread is not None and spread >= 0 and t_sp is not None:
            out.append({"kind": "spread", "symbol": sym, "type": "spread", "t": t_sp, "value": spread})
    seen = set()
    for r in trades:
        pid = str(r.get("position_id") or f"{r.get('node')}:{r.get('seq')}")
        if pid in seen:
            continue
        seen.add(pid)
        reason, sgn, px = str(r.get("exit_reason") or ""), _sign(r.get("side")), _f(r.get("exit"))
        t = ts(r.get("exit_time") or r.get("time"))
        if not sgn or px is None or t is None or reason.startswith("OFFLINE_"):
            continue
        if reason in STOP_EXITS and (lvl := _f(r.get("sl"))) is not None:
            typ = "sl_exit"
        elif reason == "TP" and (lvl := _f(r.get("tp"))) is not None:
            typ = "tp_exit"
        else:
            continue
        out.append({"kind": "slippage", "symbol": str(r.get("symbol") or ""), "type": typ, "t": t.timestamp(),
                    "value": sgn * (lvl - px)})
    return out


def swap_samples(trades: list[dict], model: "Model") -> list[dict]:
    """One {kind: swap, symbol, type: swap_long | swap_short, t, value, nights} per trade held over >= 1 rollover
    that recorded its `swap` (execution/trading.py, since 2026-10-25): the swap per unit and night in price units."""
    out, seen = [], set()
    for r in trades:
        pid = str(r.get("position_id") or f"{r.get('node')}:{r.get('seq')}")
        sym, side = str(r.get("symbol") or ""), str(r.get("side") or "").lower()
        sw, risk, entry, sl0 = _f(r.get("swap")), _f(r.get("risk_money")), _f(r.get("entry")), _f(r.get("initial_sl"))
        t0, t1 = ts(r.get("opened_at") or r.get("open_time")), ts(r.get("exit_time") or r.get("time"))
        if pid in seen or not sym or side not in ("long", "short") or None in (sw, risk, entry, sl0, t0, t1):
            continue
        seen.add(pid)
        dist = abs(entry - sl0)
        k = nights(t0.timestamp(), t1.timestamp(), trading_day(sym, model.root), model.extra(sym).triple)
        if not k or not risk or risk <= 0 or not dist:
            continue
        out.append({"kind": "swap", "symbol": sym, "type": f"swap_{side}", "t": t1.timestamp(),
                    "value": sw * dist / (risk * k), "nights": k})
    return out


class Model:
    """config/costs.yaml's figure for a sample: the order type's slippage, the spread at the sample's hour, the
    swap of its side."""

    def __init__(self, root):
        self.root, self.costs, self._extra = root, load_costs(root), {}

    def extra(self, sym: str):
        if sym not in self._extra:
            self._extra[sym] = extra_for(sym, self.root)
        return self._extra[sym]

    def hour(self, sym: str, t: float) -> int:
        return _hour(int(t) // 60 * 60, self.extra(sym).hour_tz)

    def value(self, s: dict) -> float | None:
        c = self.costs.get(s["symbol"])
        if c is None:
            return None
        if s["type"] in SWAPS:
            e = self.extra(s["symbol"])
            return e.swap_long if s["type"] == "swap_long" else e.swap_short
        return {"spread": c.spread * spread_factor(self.extra(s["symbol"]), s["t"]), "market": c.market_slip * c.slippage,
                "stop": c.slippage, "sl_exit": c.slippage, "limit": 0.0, "tp_exit": 0.0}[s["type"]]


def _row(kind, sym, typ, hour, vals: list[float], model: float | None) -> dict:
    med = statistics.median(vals)
    lo, hi = median_ci(vals)
    return {"kind": kind, "symbol": sym, "type": typ, "hour": hour, "n": len(vals), "median": med, "lo": lo, "hi": hi,
            "model": model, "x_model": med / model if model else None, "suggest": None}


def _suggest(r: dict, c) -> tuple[str, float] | None:
    """(config/costs.yaml key, value) when >= MIN_FILLS fills put the model outside the median's interval."""
    if c is None or r["n"] < MIN_FILLS:
        return None
    if r["type"] == "spread":                     # on the x-model scale: the hour factors stay as they are
        lo, hi = r.get("x_lo"), r.get("x_hi")
        return None if lo is None or lo <= 1.0 <= hi else ("spread", c.spread * r["x_model"])
    if r["lo"] is None or r["model"] is None or r["lo"] <= r["model"] <= r["hi"]:
        return None
    med = r["median"]
    if r["type"] in SWAPS:                        # a swap paid to us stays 0 (config/costs.yaml): never credited
        v = min(med, 0.0)
        return None if v == r["model"] else ("swap." + r["type"][5:], v)
    if r["type"] in ("limit", "tp_exit"):         # the model pays nothing here: never credit a better fill
        return ("slippage of limit fills (no key yet)", med) if med > 0 else None
    if r["type"] == "market":
        return ("slippage", med / c.market_slip) if c.market_slip else None
    return "slippage", max(med, 0.0)


def measure(opens: list[dict], trades: list[dict], root, orders: list[dict] = ()) -> list[dict]:
    """The table: per kind x symbol x type, one `hour: all` row (with its `suggest`; never for the drift) and one row
    per local hour; `orders` the order rows carrying a market entry's `drift` (A-25). A spread
    row also carries `x_model` as the median of measured / model at each fill's own hour, with its interval
    (`x_lo`, `x_hi`): the factor the good-hours `spread` would take."""
    model, groups = Model(root), {}
    for s in samples(opens, trades, drift_by_position(orders)) + swap_samples(trades, model):
        if not s["symbol"]:
            continue
        s["model"], s["hour"] = model.value(s), model.hour(s["symbol"], s["t"])
        groups.setdefault((s["kind"], s["symbol"], s["type"]), []).append(s)
    order = {t: i for i, t in enumerate(("spread",) + TYPES + SWAPS)}
    out = []
    for (kind, sym, typ), ss in sorted(groups.items(), key=lambda kv: (kv[0][1], order[kv[0][2]], kv[0][0] == "drift")):
        r = _group(kind, sym, typ, "all", ss)
        r["suggest"] = _suggest(r, model.costs.get(sym)) if kind != "drift" else None
        out.append(r)
        if kind == "swap":                        # charged at the rollover: no hours
            continue
        by_hour: dict[int, list] = {}
        for s in ss:
            by_hour.setdefault(s["hour"], []).append(s)
        out += [_group(kind, sym, typ, h, by_hour[h]) for h in sorted(by_hour)]
    return out


def _group(kind, sym, typ, hour, ss: list[dict]) -> dict:
    models = [s["model"] for s in ss if s["model"] is not None]
    r = _row(kind, sym, typ, hour, [s["value"] for s in ss], statistics.median(models) if models else None)
    ratios = [s["value"] / s["model"] for s in ss if s["model"]]
    if kind == "spread" and ratios:
        r["x_model"] = statistics.median(ratios)
        r["x_lo"], r["x_hi"] = median_ci(ratios)
    return r


# ---------------- results/COSTS.md, results/data/costs_measured.csv ----------------
def _g(x) -> str:
    return "-" if x is None else f"{x:.4g}"


def _x(x) -> str:
    return "-" if x is None else f"{x:.2f}x"


def _ci(r: dict) -> str:
    return "-" if r["lo"] is None else f"[{_g(r['lo'])}, {_g(r['hi'])}]"


def _note(r: dict) -> str:
    if r["suggest"]:
        key, v = r["suggest"]
        return f"**{key} {v:.4g}**"
    return "descriptive (n < 30)" if r["n"] < MIN_FILLS else "the model holds"


NAMES = {"market": "market entry", "stop": "stop entry", "limit": "limit entry", "sl_exit": "stop exit",
         "tp_exit": "take-profit", "swap_long": "swap, long", "swap_short": "swap, short"}


def report(rows: list[dict], now: datetime) -> str:
    from .reports import table
    alls = [r for r in rows if r["hour"] == "all"]
    slip = [r for r in alls if r["kind"] == "slippage"]
    spread = [r for r in alls if r["kind"] == "spread"]
    drift = [r for r in alls if r["kind"] == "drift"]
    swap = [r for r in alls if r["kind"] == "swap"]
    hours = [r for r in rows if r["hour"] != "all" and r["kind"] == "spread" and r["n"] >= 5]
    props = [r for r in alls if r["suggest"]]
    lines = [f"# COSTS {now:%Y-%m-%dT%H:%MZ} (measured on the demo against config/costs.yaml)", "",
             "Every fill the Trader made: price units, the median and its 90% interval (order statistics); slippage "
             "+ = worse for us. The model's figure is backtest/fills.py's for the same order type and hour. A "
             f"proposal needs ≥ {MIN_FILLS} fills and an interval that excludes the model; **changing "
             "config/costs.yaml is the Executor's reviewed step** (it moves every backtest; say why in its comment). "
             "analyzer/costs.py; docs/REPORTS.md → COSTS.", ""]
    lines += ["## Proposals"] + ([f"- {r['symbol']} {NAMES.get(r['type'], r['type'])}: {r['suggest'][0]} "
                                   f"{r['suggest'][1]:.4g} (measured {_g(r['median'])} on {r['n']}, "
                                   f"{_x(r['x_model'])} the model)" + (" · **cheaper than the model: it lowers every "
                                   "backtest's costs**" if (r["x_model"] or 1.0) < 1.0 else "") for r in props]
                                 or ["- none"])
    lines += ["", "## Slippage by order type (a market entry against the bar close's quote: the Trader's slippage + its "
              "delay's drift, A-25)"]
    lines += table(["symbol", "type", "N", "median", "90% CI", "model", "x model", "proposal"],
                   [[r["symbol"], NAMES.get(r["type"], r["type"]), r["n"], _g(r["median"]), _ci(r), _g(r["model"]),
                     _x(r["x_model"]), _note(r)] for r in slip], 40, "data/costs_measured.csv") if slip else ["-"]
    lines += ["", "## The Trader's delay (market entries: the drift from the bar close's quote to the one it ordered "
              "on; in the slippage above, never a proposal)"]
    lines += table(["symbol", "N", "median", "90% CI", "share of the slippage"],
                   [[r["symbol"], r["n"], _g(r["median"]), _ci(r), _share(r, slip)] for r in drift], 40,
                   "data/costs_measured.csv") if drift else ["- none recorded yet"]
    lines += ["", "## Spread (at the signal bar's close; x model = measured / the model at each fill's hour)"]
    lines += table(["symbol", "N", "median", "90% CI", "model", "x model", "x 90% CI", "proposal"],
                   [[r["symbol"], r["n"], _g(r["median"]), _ci(r), _g(r["model"]), _x(r["x_model"]),
                     "-" if r.get("x_lo") is None else f"[{r['x_lo']:.2f}, {r['x_hi']:.2f}]", _note(r)]
                    for r in spread], 40, "data/costs_measured.csv") if spread else ["-"]
    lines += ["", "## Swaps (each trade held over a rollover: the swap charged per unit and night, price units, negative "
              "= paid, as config/costs.yaml; A-02)"]
    lines += table(["symbol", "side", "N trades", "median", "90% CI", "model", "x model", "proposal"],
                   [[r["symbol"], r["type"][5:], r["n"], _g(r["median"]), _ci(r), _g(r["model"]), _x(r["x_model"]),
                     _note(r)] for r in swap], 40, "data/costs_measured.csv") if swap else ["- none recorded yet"]
    lines += ["", "## Spread by local hour (the hours of config/costs.yaml's spread_by_hour; N ≥ 5)"]
    lines += table(["symbol", "hour", "N", "median", "model", "x model"],
                   [[r["symbol"], f"{r['hour']:02d}", r["n"], _g(r["median"]), _g(r["model"]), _x(r["x_model"])]
                    for r in hours], 60, "data/costs_measured.csv") if hours else ["-"]
    return "\n".join(lines) + "\n"


def _share(d: dict, slip: list[dict]) -> str:
    """The drift's median as a share of the same symbol's market-entry median (slippage + drift)."""
    m = next((r for r in slip if r["symbol"] == d["symbol"] and r["type"] == "market"), None)
    return "-" if m is None or not m["median"] or m["median"] <= 0 else f"{d['median'] / m['median']:.0%}"


def csv_text(rows: list[dict]) -> str:
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(["kind", "symbol", "type", "hour", "n", "median", "ci90_lo", "ci90_hi", "model", "x_model", "x_ci90_lo",
                "x_ci90_hi", "suggest_key", "suggest_value"])
    num = lambda x: "" if x is None else round(x, 6)
    for r in rows:
        key, v = r["suggest"] or ("", None)
        w.writerow([r["kind"], r["symbol"], r["type"], r["hour"], r["n"], num(r["median"]), num(r["lo"]), num(r["hi"]),
                    num(r["model"]), num(r["x_model"]), num(r.get("x_lo")), num(r.get("x_hi")), key, num(v)])
    return buf.getvalue()
