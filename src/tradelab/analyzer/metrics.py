"""METRICS: the clean trades -> numbers per variant, track (variant x symbol x timeframe), family, symbol and
day, plus the account view, the fit table, costs and the backfill cells. One `Model` feeds every report and
the panel, so SUMMARY.md and the charts always agree (docs/REPORTS.md).
"""
from __future__ import annotations

import statistics
from collections import defaultdict
from dataclasses import dataclass, field
from datetime import datetime, timedelta

from .clean import iso, ts
from ..evolver.score import cell_series, combine, day_of, stats as score_stats
from .stats import MIN_TRADES, Z, summarize, verdict


def group_stats(trades: list[dict], key) -> dict:
    """{key(t): summarize(...)} with the trades kept in time order and clustered by exit day."""
    groups: dict = defaultdict(list)
    for t in trades:
        groups[key(t)].append(t)
    return {k: {**summarize([t["r"] for t in ts_], [t["day"] for t in ts_]), "trades": ts_} for k, ts_ in groups.items()}


def _cost(ts_: list[dict]) -> float | None:
    got = [t["cost_r"] for t in ts_ if t["cost_r"] is not None]
    return sum(got) / len(got) if got else None


def _sd(xs: list[float]) -> float | None:
    n = len(xs)
    if n < 2:
        return None
    m = sum(xs) / n
    return (sum((x - m) ** 2 for x in xs) / (n - 1)) ** 0.5


def shadow_stats(ts_: list[dict]) -> dict:
    """What management added: mean R of the real trades against their shadow outcomes (same trades only), and the
    SD of each: management changes the spread too, and the trades needed to pin E down grow with SD² (the partner's
    TB-1 #14), so each mode's SD is measured, never borrowed."""
    got = [t for t in ts_ if t["static_bracket_r"] is not None and t["no_manage_r"] is not None]
    if not got:
        return {"n": 0, "e": None, "static": None, "no_manage": None, "sd": None, "sd_static": None,
                "sd_no_manage": None}
    n = len(got)
    real, static, nm = ([t[k] for t in got] for k in ("r", "static_bracket_r", "no_manage_r"))
    return {"n": n, "e": sum(real) / n, "static": sum(static) / n, "no_manage": sum(nm) / n,
            "sd": _sd(real), "sd_static": _sd(static), "sd_no_manage": _sd(nm)}


def spark(ts_: list[dict], n: int = 30) -> list[float]:
    cum, out = 0.0, []
    for t in ts_:
        cum += t["r"]
        out.append(round(cum, 2))
    return out[-n:]


@dataclass
class Model:
    now: datetime
    mode: str
    trades: list[dict]
    dropped: dict
    open: list[dict]
    variants: dict = field(default_factory=dict)       # variant -> stats + meta
    tracks: dict = field(default_factory=dict)         # (variant, symbol, tf) -> stats
    families: dict = field(default_factory=dict)       # family -> stats + library meta
    fit: dict = field(default_factory=dict)
    daily: list[dict] = field(default_factory=list)
    equity_curve: list[dict] = field(default_factory=list)
    overview: dict = field(default_factory=dict)
    costs: list[dict] = field(default_factory=list)
    backtests: list[dict] = field(default_factory=list)
    backtest_versions: list[dict] = field(default_factory=list)   # one row per version x period, all tracks (T-119)
    health: dict = field(default_factory=dict)
    flags: list[dict] = field(default_factory=list)
    review: list[dict] = field(default_factory=list)
    library: dict = field(default_factory=dict)
    portfolio: dict = field(default_factory=dict)
    cap_max: int = 10
    hash_changed: list[dict] = field(default_factory=list)
    registry: list[dict] = field(default_factory=list)


def version_status(family: str, version: int, library: dict, portfolio: dict) -> str:
    """champion / challenger / retired from control/portfolio.yaml: pruned or retired (or the family disabled) =
    retired; the pinned active version, else `champion:` (the evolver's promotion), else the oldest active one,
    is the champion; the other active versions are challengers."""
    entry = portfolio.get(family) or {}
    prune = {str(x) for x in entry.get("prune") or []}
    if entry.get("enabled") is False or f"v{version}" in prune:
        return "retired"
    active = [v for v in sorted((library.get(family) or {}).get("versions") or {}) if f"v{v}" not in prune]
    if version not in active:
        return "retired"
    pinned = [v for v in active if f"v{v}" in {str(x) for x in entry.get("pin") or []}]
    champ = str(entry.get("champion") or "")                    # NOTE T-06: the evolver's promotion (evolver/portfolio.py)
    chosen = [int(champ[1:])] if champ[1:].isdigit() and int(champ[1:]) in active else []
    return "champion" if version == (pinned or chosen or active)[0] else "challenger"


def daily_rows(trades: list[dict], equity_rows: list[dict]) -> tuple[list[dict], list[dict]]:
    """(daily [{date, r, pnl}], equity curve [{date, day_r, cum_r, equity}]) over the days with closed trades.
    `equity` is the account's last recorded equity on or before that day's end (None before the first row)."""
    days: dict[str, list[dict]] = defaultdict(list)
    for t in trades:
        days[t["day"]].append(t)
    eq = sorted(((ts(r["time"]), r.get("equity") if r.get("equity") is not None else r.get("balance")) for r in equity_rows
                 if r.get("time")), key=lambda x: x[0])
    daily, curve, cum, k, last_eq = [], [], 0.0, 0, None
    for d in sorted(days):
        r = sum(t["r"] for t in days[d])
        pnl = sum(t["pnl"] or 0.0 for t in days[d])
        cum += r
        end = ts(d + "T23:59:59Z")
        while k < len(eq) and eq[k][0] <= end:
            last_eq = eq[k][1]
            k += 1
        daily.append({"date": d, "r": round(r, 2), "pnl": round(pnl, 2)})
        curve.append({"date": d, "day_r": round(r, 2), "cum_r": round(cum, 2), "equity": None if last_eq is None else round(last_eq, 2)})
    return daily, curve


def costs_table(trades: list[dict], model: dict[str, dict], since: datetime) -> list[dict]:
    """Per symbol: the recorded spread and slippage (median, price units) against config/costs.yaml."""
    by: dict[str, list[dict]] = defaultdict(list)
    for t in trades:
        by[t["symbol"]].append(t)
    out = []
    for sym in sorted(by):
        ts_ = by[sym]
        recent = [t for t in ts_ if t["t_out"] >= since]
        sp = [t["spread"] for t in ts_ if t["spread"] is not None]
        sl = [t["slippage"] for t in recent if t["slippage"] is not None]
        m = model.get(sym) or {}
        out.append({"symbol": sym, "n": len(ts_), "spread": statistics.median(sp) if sp else None,
                    "spread_model": m.get("spread"), "slip_n": len(sl), "slip": sum(sl) / len(sl) if sl else None,
                    "slip_model": m.get("slippage"), "cost_r": _cost(ts_)})
    return out


def backtest_rows(cells: list[dict]) -> list[dict]:
    """Part 2's cells with the same metrics as live trades. Their trades carry no dates, so each trade is its
    own cluster (an iid interval: narrower than a day-clustered one would be)."""
    out = []
    for c in cells:
        rs = [float(x) for x in c.get("trades_r") or []]
        if rs:
            s = summarize(rs)
        else:
            n = int(c.get("trades") or 0)
            s = summarize([])
            if n:
                e = float(c.get("r") or 0) / n
                se = float(c["sd_r"]) / n ** 0.5 if c.get("sd_r") is not None and n > 1 else None
                h = Z * se if se is not None else None
                s.update(n=n, e=e, se=se, ci_lo=None if h is None else e - h, ci_hi=None if h is None else e + h,
                         pf=c.get("pf"), max_dd_r=c.get("max_dd_r") or 0.0, total_r=float(c.get("r") or 0),
                         conclusive=n >= MIN_TRADES)
        sw = {k: c[k] for k in ("score", "sd_day") if c.get(k) is not None} or score_stats(cell_series(c))
        out.append({**{k: c.get(k) for k in ("variant", "family", "version", "symbol", "tf", "period", "start", "end",
                                             "exits", "skipped", "data_warning")}, **s,
                    "score": sw.get("score"), "sd_day": sw.get("sd_day"), "tracks": 1})
    return out


def backtest_versions(cells: list[dict]) -> list[dict]:
    """One row per version x period over all its done tracks (symbol and tf `ALL`, T-119): the trades of every
    track in exit order, clustered by exit day, and the swing score of their summed daily R (evolver/score.py).
    `tracks` = how many tracks it holds; the score is left empty when a track has no trade log."""
    groups: dict[tuple, list[dict]] = defaultdict(list)
    for c in cells:
        groups[(c["variant"], c["period"])].append(c)
    out = []
    for (variant, period), cs in sorted(groups.items()):
        trades, series, seen, dup = [], [], set(), 0
        for c in cs:
            f = c.get("trade_fields") or ["open", "exit", "side", "r"]
            ie, ir = f.index("exit"), f.index("r")
            io, isd = (f.index("open") if "open" in f else None), (f.index("side") if "side" in f else None)
            for t in c.get("trade_log") or []:
                # The same trade on two tracks (a fixed-time rule on M1 and M5) counts once (RULES_LOG 6).
                key = (c.get("symbol"), t[io], t[isd]) if io is not None and isd is not None else None
                if key is not None and key in seen:
                    dup += 1
                    continue
                if key is not None:
                    seen.add(key)
                trades.append((t[ie], float(t[ir])))
            series.append(cell_series(c))
        trades.sort()
        n = sum(int(c.get("trades") or 0) for c in cs) - dup
        if len(trades) == n:
            s = summarize([r for _, r in trades], [day_of(x) for x, _ in trades])
        else:                                           # an old cell without its trade log
            s = summarize([float(x) for c in cs for x in c.get("trades_r") or []])
        sw = score_stats(combine(series)) if not dup and all(x is not None for x in series) else {}
        c0 = cs[0]
        warn = sorted({c["data_warning"] for c in cs if c.get("data_warning")})
        out.append({"variant": variant, "family": c0.get("family"), "version": c0.get("version"), "symbol": "ALL",
                    "tf": "ALL", "period": period, "start": min(c.get("start") or "" for c in cs) or None,
                    "end": max(c.get("end") or "" for c in cs) or None, "exits": None,
                    "skipped": sum(int(c["skipped"]) for c in cs if isinstance(c.get("skipped"), (int, float))),
                    "data_warning": "; ".join(warn) or None, **s,
                    "score": sw.get("score"), "sd_day": sw.get("sd_day"), "tracks": len(cs)})
    return out


def build(trades: list[dict], dropped: dict, open_: list[dict], equity_rows: list[dict], library: dict, portfolio: dict,
          model_costs: dict, cells: list[dict], now: datetime, mode: str = "demo", cap_max: int = 10,
          risk_per_trade: float | None = None, bt: tuple[list[dict], list[dict]] | None = None) -> Model:
    """`bt` = (backtest rows, version rows) already worked out version by version (the analyzer's run, T-162);
    without it they come from `cells`."""
    m = Model(now=now, mode=mode, trades=trades, dropped=dropped, open=open_, library=library, portfolio=portfolio,
              cap_max=cap_max)
    m.variants = group_stats(trades, lambda t: t["variant"])
    for v, s in m.variants.items():
        t0 = s["trades"][0]
        fam = library.get(t0["family"]) or {}
        s.update(variant=v, family=t0["family"], version=t0["version"], scope=fam.get("scope", "general"),
                 adjusted_for=fam.get("adjusted_for"), status=version_status(t0["family"], t0["version"], library, portfolio),
                 cost_r=_cost(s["trades"]), spark=spark(s["trades"]), shadow=shadow_stats(s["trades"]),
                 by_tf=group_stats(s["trades"], lambda t: t["tf"]), by_symbol=group_stats(s["trades"], lambda t: t["symbol"]))
    m.tracks = group_stats(trades, lambda t: (t["variant"], t["symbol"], t["tf"]))
    m.families = group_stats(trades, lambda t: t["family"])
    for f, s in m.families.items():
        s["by_symbol"] = group_stats(s["trades"], lambda t: t["symbol"])
        s["by_tf"] = group_stats(s["trades"], lambda t: t["tf"])
        for sym, ss in s["by_symbol"].items():
            ss["by_tf"] = group_stats(ss["trades"], lambda t: t["tf"])
    m.daily, m.equity_curve = daily_rows(trades, equity_rows)
    m.costs = costs_table(trades, model_costs, now - timedelta(days=30))
    m.backtests, m.backtest_versions = bt if bt is not None else (backtest_rows(cells), backtest_versions(cells))

    eq = [r for r in equity_rows if (r.get("equity") if r.get("equity") is not None else r.get("balance")) is not None]
    equity = start = None
    if eq:
        equity = eq[-1].get("equity") if eq[-1].get("equity") is not None else eq[-1].get("balance")
        start = eq[0].get("equity") if eq[0].get("equity") is not None else eq[0].get("balance")
    today = now.date().isoformat()
    five = (now - timedelta(days=4)).date().isoformat()
    all_ = summarize([t["r"] for t in trades], [t["day"] for t in trades])
    open_risk = sum(p["risk"] or 0.0 for p in open_)
    m.overview = {
        "mode": mode, "risk_per_trade": risk_per_trade, "equity": equity, "start_equity": start,
        "cum_r": all_["total_r"] if trades else None,
        "today_r": sum(t["r"] for t in trades if t["day"] == today) if trades else None,
        "today_trades": sum(1 for t in trades if t["day"] == today) if trades else None,
        "r_5d": sum(t["r"] for t in trades if t["day"] >= five) if trades else None,
        "e_all": all_["e"], "trades_all": all_["n"] if trades else None, "win_rate": all_["win_rate"],
        "open_risk_usd": open_risk if eq or open_ else None,
        "open_risk_pct": 100.0 * open_risk / equity if equity else None,
        "open_positions": len(open_) if eq or open_ else None, "updated_at": iso(now), "stats": all_}
    m.fit = fit_table(m, library)
    return m


def fit_table(m: Model, library: dict) -> dict:
    """{symbols, rows: [{family, scope, cells: {SYMBOL: {e, n, verdict, by_tf}}}]}: every family that traded."""
    symbols = sorted({t["symbol"] for t in m.trades})
    rows = []
    for fam in sorted(m.families):
        s = m.families[fam]
        cells = {sym: {"e": round(ss["e"], 2), "n": ss["n"], "verdict": verdict(ss),
                       "by_tf": {tf: {"e": round(x["e"], 2), "n": x["n"]} for tf, x in sorted(ss["by_tf"].items())}}
                 for sym, ss in s["by_symbol"].items()}
        rows.append({"family": fam, "scope": (library.get(fam) or {}).get("scope", "general"), "cells": cells})
    return {"symbols": symbols, "rows": rows}
