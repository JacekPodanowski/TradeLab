"""Build the web panel's sample data (src/tradelab/dashboard/fixtures/*.json).

The numbers come from the approved design (docs/design/panel-reference.html): its seeded
random generator is ported here exactly, so the panel with DASHBOARD_FIXTURES=1 shows the same
curves, leaderboard and heatmap as the reference. Re-run after changing this file:

    python scripts/build_panel_fixtures.py
"""
import json
import math
from datetime import datetime, timedelta, timezone
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "src/tradelab/dashboard/fixtures"
RISK, START = 100, 1_000_000
NOW = datetime(2026, 9, 28, 18, 42, tzinfo=timezone.utc)


# ---------- the reference's JS helpers, ported bit-for-bit ----------
def rng(seed):
    s = seed & 0xFFFFFFFF

    def nxt():
        nonlocal s
        s = (s * 1664525 + 1013904223) & 0xFFFFFFFF
        return s / 4294967296

    return nxt


def gauss(r):
    a = r()
    b = r()
    return math.sqrt(-2 * math.log(a + 1e-9)) * math.cos(2 * math.pi * b)


def fnv(text):
    h = 2166136261
    for ch in text:
        h = ((h ^ ord(ch)) * 16777619) & 0xFFFFFFFF
    return h


def js_round(x):
    return math.floor(x + 0.5)


def r2(x):
    return round(x + 0.0, 2)


def iso(dt):
    return dt.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


# ---------- days: 120 weekdays ending 28 Sep 2026 ----------
def build_days():
    r = rng(7)
    d = datetime(2026, 9, 28, tzinfo=timezone.utc)
    out = []
    while len(out) < 120:
        if d.weekday() < 5:
            out.append(d)
        d -= timedelta(days=1)
    out.reverse()
    days, cum = [], 0.0
    for i, dt in enumerate(out):
        v = 1.1 + 6 * gauss(r) + (-4 if 70 < i < 82 else 0)
        cum += v
        days.append({"d": dt, "r": v, "cum": cum})
    return days


VARIANTS = [
    dict(fam="index_orb", v=2, scope="general", st="champion", n=64, wr=31, e=.31, lo=.05, hi=.58, pf=1.6, dd=-6.1, e30=.42),
    dict(fam="london_breakout_au", v=1, scope="adjusted", st="champion", n=38, wr=47, e=.24, lo=-.02, hi=.51, pf=1.5, dd=-4.2, e30=.29),
    dict(fam="london_breakout", v=3, scope="general", st="challenger", n=33, wr=52, e=.19, lo=-.07, hi=.44, pf=1.4, dd=-4.0, e30=.19),
    dict(fam="intraday_momentum", v=1, scope="general", st="champion", n=41, wr=54, e=.14, lo=-.06, hi=.33, pf=1.3, dd=-3.8, e30=.10),
    dict(fam="london_breakout", v=2, scope="general", st="champion", n=71, wr=45, e=.09, lo=-.08, hi=.26, pf=1.2, dd=-7.3, e30=.05),
    dict(fam="squeeze_breakout", v=1, scope="general", st="champion", n=52, wr=41, e=.07, lo=-.14, hi=.28, pf=1.1, dd=-8.0, e30=.12),
    dict(fam="supertrend_adx", v=1, scope="general", st="champion", n=47, wr=38, e=.05, lo=-.19, hi=.29, pf=1.1, dd=-9.4, e30=.02),
    dict(fam="donchian_trend", v=1, scope="general", st="champion", n=29, wr=36, e=.03, lo=-.27, hi=.33, pf=1.0, dd=-6.6, e30=.03),
    dict(fam="ema_pullback", v=1, scope="general", st="champion", n=66, wr=44, e=-.02, lo=-.19, hi=.15, pf=1.0, dd=-9.9, e30=-.30, flag="W-DECAY"),
    dict(fam="pdh_pdl_sweep", v=1, scope="general", st="champion", n=58, wr=40, e=-.04, lo=-.22, hi=.14, pf=.9, dd=-8.8, e30=-.06),
    dict(fam="vwap_reversion", v=1, scope="general", st="champion", n=49, wr=57, e=-.06, lo=-.21, hi=.09, pf=.9, dd=-7.1, e30=-.11),
    dict(fam="rsi2_reversion", v=1, scope="general", st="champion", n=71, wr=63, e=-.09, lo=-.25, hi=-.02, pf=.9, dd=-9.2, e30=-.21, flag="RETIRE?"),
]

GOLD = {"group": "au", "name": "gold", "symbols": ["XAUUSD"]}

FAMILIES = [
    dict(id="index_orb", tfs=["M5"], syms=["NAS100", "US30"], vers=[("v1", "retired"), ("v2", "champion")], d="NY 5-min opening range, first candle direction, 10R or close."),
    dict(id="london_breakout", tfs=["M5", "M15"], syms=["EURUSD", "GBPUSD", "XAUUSD"], vers=[("v1", "retired"), ("v2", "champion"), ("v3", "challenger")], d="Asian range breakout at the London open."),
    dict(id="london_breakout_au", tfs=["M5", "M15"], adj=GOLD, base="london_breakout@v1", syms=["XAUUSD"], vers=[("v1", "champion")], d="Same idea re-tuned for gold: wider range limits, entries until the NY open."),
    dict(id="intraday_momentum", tfs=["M5", "M15", "M30"], syms=["NAS100", "US30"], vers=[("v1", "champion")], d="First half hour predicts the last half hour."),
    dict(id="vwap_reversion", tfs=["M5", "M15"], syms=["NAS100", "US30", "XAUUSD"], vers=[("v1", "champion")], d="Fade ±2σ VWAP extensions in ranging markets."),
    dict(id="rsi2_reversion", tfs=["M15", "M30", "H1"], syms=["EURUSD", "GBPUSD", "USDJPY", "AUDUSD"], vers=[("v1", "champion")], d="RSI(2) pullbacks with the H1 trend."),
    dict(id="ema_pullback", tfs=["M15", "M30", "H1"], syms=["XAUUSD", "NAS100", "BTCUSD", "EURUSD"], vers=[("v1", "champion")], d="Pullback to EMA20 inside an EMA stack."),
    dict(id="donchian_trend", tfs=["M30", "H1"], syms=["BTCUSD", "ETHUSD", "XAUUSD"], vers=[("v1", "champion")], d="20-bar breakout with chandelier trail."),
    dict(id="squeeze_breakout", tfs=["M15", "M30", "H1"], syms=["XAUUSD", "GBPUSD", "NAS100", "BTCUSD"], vers=[("v1", "champion")], d="Bollinger-in-Keltner squeeze, then expansion."),
    dict(id="pdh_pdl_sweep", tfs=["M5", "M15"], syms=["EURUSD", "GBPUSD", "XAUUSD", "US30"], vers=[("v1", "champion")], d="Previous-day high/low sweep reversal."),
    dict(id="supertrend_adx", tfs=["M15", "M30", "H1"], syms=["BTCUSD", "ETHUSD", "NAS100", "XAUUSD"], vers=[("v1", "champion")], d="Supertrend flip confirmed by ADX."),
]
FAM = {f["id"]: f for f in FAMILIES}
SYMS = ["EURUSD", "GBPUSD", "USDJPY", "AUDUSD", "XAUUSD", "US30", "NAS100", "BTCUSD", "ETHUSD"]
FIXED = {"index_orb|NAS100": (.38, 36), "index_orb|US30": (.22, 28), "london_breakout|XAUUSD": (.11, 31), "london_breakout|EURUSD": (.21, 34),
         "london_breakout|GBPUSD": (-.05, 36), "london_breakout_au|XAUUSD": (.24, 38), "rsi2_reversion|USDJPY": (-.24, 31),
         "ema_pullback|BTCUSD": (.26, 30), "vwap_reversion|XAUUSD": (-.27, 32)}


def build_variants():
    for v in VARIANTS:
        r, c, spark = rng(fnv(f"{v['fam']}{v['v']}")), 0.0, []
        for _ in range(30):
            c += v["e"] + 1.1 * gauss(r)
            spark.append(r2(c))
        v["spark"] = spark
        f, r = FAM[v["fam"]], rng(fnv(f"{v['fam']}tf{v['v']}"))
        tfs = []
        for i, tf in enumerate(f["tfs"]):
            e = r2(v["e"] + (.06 if i == 0 else -.05 * i) + .12 * gauss(r))
            n = max(4, js_round(v["n"] / len(f["tfs"]) + 6 * gauss(r)))
            tfs.append({"tf": tf, "e": e, "n": n})
        v["tf"] = tfs


def build_fit():
    for f in FAMILIES:
        f["fit"], r = {}, rng(fnv(f["id"]))
        for s in f["syms"]:
            k = f"{f['id']}|{s}"
            if k in FIXED:
                e, n = FIXED[k]
            else:
                e = r2(0.3 * gauss(r) * .6)
                n = 8 + math.floor(r() * 22)
            verdict = "FAV" if n >= 30 and e > .2 else "AVOID" if n >= 30 and e < -.2 else "OPEN"
            # split the cell across the family's timeframes (not in the reference; deterministic)
            rt = rng(fnv(k + "bytf"))
            w = [max(.2, 1 + .3 * gauss(rt)) for _ in f["tfs"]]
            shares = [math.floor(n * x / sum(w)) for x in w]
            shares[-1] += n - sum(shares)
            by_tf = {tf: {"e": r2(e + .08 * gauss(rt)), "n": s} for tf, s in zip(f["tfs"], shares)}
            f["fit"][s] = {"e": e, "n": n, "verdict": verdict, "by_tf": by_tf}


def variant_id(v):
    return f"{v['fam']}@v{v['v']}"


# ---------- endpoint payloads ----------
def status():
    return {
        "state": "running", "mode": "demo", "heartbeat_age_s": 8, "review_open": 3,
        "components": [
            {"name": "Broker", "state": "ok", "detail": "IC Markets demo · 42 ms"},
            {"name": "Trader", "state": "ok", "detail": "22 variants · 84 tracks live"},
            {"name": "Journal DB", "state": "ok", "detail": "ok"},
            {"name": "Analyzer", "state": "ok", "detail": "next run 22:15 UTC"},
            {"name": "AI agent", "state": "ok", "detail": "reviewed 16:00 · next 20:00"},
            {"name": "Git publish", "state": "ok", "detail": "yesterday 22:45 · a1b3c9e"},
            {"name": "Last sleep gap", "state": "warn", "detail": "7h 55m · 26 Sep"},
            {"name": "Kill switch", "state": "ok", "detail": "armed · DD 1.8% / 30%"},
        ],
    }


def overview(days):
    last, wk = days[-1], sum(d["r"] for d in days[-5:])
    return {
        "mode": "demo", "risk_per_trade": RISK,
        "equity": round(START + last["cum"] * RISK, 2), "start_equity": START, "cum_r": r2(last["cum"]),
        "today_r": r2(last["r"]), "today_trades": 14, "r_5d": r2(wk),
        "e_all": r2(last["cum"] / 612), "trades_all": 612, "win_rate": 46,
        "open_risk_pct": 0.06, "open_risk_usd": 600, "open_positions": 6,
        "updated_at": iso(NOW),
    }


def equity(days):
    return [{"date": d["d"].strftime("%Y-%m-%d"), "day_r": r2(d["r"]), "cum_r": r2(d["cum"]),
             "equity": round(START + d["cum"] * RISK, 2)} for d in days]


def daily(days):
    return [{"date": d["d"].strftime("%Y-%m-%d"), "r": r2(d["r"]), "pnl": round(d["r"] * RISK, 2)} for d in days]


def leaderboard():
    return [{
        "variant": variant_id(v), "family": v["fam"], "version": v["v"], "scope": v["scope"],
        "adjusted_for": FAM[v["fam"]].get("adj"), "status": v["st"], "n": v["n"], "win_rate": v["wr"],
        "e": v["e"], "ci_lo": v["lo"], "ci_hi": v["hi"], "pf": v["pf"], "max_dd_r": v["dd"], "e30": v["e30"],
        "spark": v["spark"], "timeframes": v["tf"], "flag": v.get("flag"),
    } for v in VARIANTS]


def fit():
    return {"symbols": SYMS, "rows": [{"family": f["id"], "scope": "adjusted" if f.get("adj") else "general",
                                       "cells": f["fit"]} for f in FAMILIES]}


def flags():
    return [
        {"code": "RETIRE?", "item": "rsi2_reversion@v1", "detail": "Upper CI −0.02R after 71 trades. It will be retired automatically.", "severity": "warn"},
        {"code": "W-SLIP", "item": "XAUUSD", "detail": "Average slippage 0.08R, 3× the 30-day baseline.", "severity": "warn"},
        {"code": "W-DECAY", "item": "ema_pullback@v1", "detail": "Last-30 expectancy −0.30R is below the all-time CI low of −0.19R.", "severity": "warn"},
    ]


def positions():
    rows = [("index_orb@v2", "NAS100", "M5", "long", "2026-09-28T14:35:00Z", .84),
            ("london_breakout_au@v1", "XAUUSD", "M15", "long", "2026-09-28T08:10:00Z", 1.21),
            ("squeeze_breakout@v1", "BTCUSD", "M30", "short", "2026-09-28T11:45:00Z", -.32),
            ("supertrend_adx@v1", "ETHUSD", "H1", "long", "2026-09-27T21:00:00Z", .47),
            ("ema_pullback@v1", "EURUSD", "M15", "short", "2026-09-28T13:15:00Z", -.18),
            ("vwap_reversion@v1", "US30", "M5", "long", "2026-09-28T15:05:00Z", .12)]
    return [{"variant": a, "symbol": b, "timeframe": c, "side": d, "opened_at": e, "open_r": f} for a, b, c, d, e, f in rows]


def families():
    out = []
    for f in FAMILIES:
        tfs = []
        for tf in f["tfs"]:
            es = [x["e"] for v in VARIANTS if v["fam"] == f["id"] for x in v["tf"] if x["tf"] == tf]
            tfs.append({"tf": tf, "e": r2(sum(es) / len(es)) if es else 0.0})
        out.append({
            "id": f["id"], "scope": "adjusted" if f.get("adj") else "general", "adjusted_for": f.get("adj"),
            "base": f.get("base"), "description": f["d"], "versions": [{"v": v, "status": s} for v, s in f["vers"]],
            "timeframes": tfs, "symbols": [{"symbol": s, "verdict": c["verdict"], "e": c["e"], "n": c["n"]} for s, c in f["fit"].items()],
            "cap_used": len(f["vers"]), "cap_max": 10,
        })
    return out


CONTEXT_SESSIONS = {"index_orb": "NY open", "intraday_momentum": "NY", "vwap_reversion": "NY", "london_breakout": "London open",
                    "london_breakout_au": "London", "pdh_pdl_sweep": "London", "rsi2_reversion": "any",
                    "ema_pullback": "any", "donchian_trend": "any", "squeeze_breakout": "any", "supertrend_adx": "any"}


def trades():
    r, reasons, out = rng(99), ["TP", "SL", "TRAIL", "SIGNAL", "FLATTEN", "BE", "TIME"], []
    t = datetime(2026, 9, 28, 18, 30, tzinfo=timezone.utc)
    for i in range(160):
        v = VARIANTS[math.floor(r() * len(VARIANTS))]
        f = FAM[v["fam"]]
        res = r2(v["e"] + 1.2 * gauss(r))
        reason = "TP" if res > 1.4 else "SL" if res < -0.9 else reasons[2 + math.floor(r() * 5)]
        t -= timedelta(minutes=20 + r() * 140)
        sym = f["syms"][math.floor(r() * len(f["syms"]))]
        side = "long" if r() > .5 else "short"
        bars = 3 + math.floor(r() * 40)
        # extras the reference doesn't have, from their own generator so the sequence above is unchanged
        rx = rng(fnv(f"trade{i}"))
        tf = f["tfs"][math.floor(rx() * len(f["tfs"]))]
        context = {"session": CONTEXT_SESSIONS[v["fam"]], "atr_h1_r": r2(0.8 + 0.5 * rx()), "adx_h1": round(14 + 22 * rx(), 1),
                   "spread_atr": round(0.03 + 0.12 * rx(), 3), "slippage_r": round(0.03 * rx(), 3),
                   "trend_h1": "up" if rx() > .5 else "down"}
        out.append({"id": f"T{26092800 - i}", "closed_at": iso(t.replace(second=0, microsecond=0)), "variant": variant_id(v),
                    "symbol": sym, "timeframe": tf, "side": side, "r": max(-1.05, res), "exit_reason": reason,
                    "bars": bars, "context": context})
    return out


def agent():
    note = """**Seen.** Good day overall (+9.6R). Breakouts carried it and mean reversion lost again. The NY open strategies stay the most reliable edge so far.

**Decided.**

- Pinned `index_orb@v2` in `control/portfolio.yaml`.
- Pruned `london_breakout@v1`, which is superseded by v2/v3 and frees a slot.
- Queued `orb-rr-sweep` (rr 2/3/5/10 × range 5/15 min, 2025-01 → 2026-09).

**Watch tomorrow.** rsi2_reversion retirement, and slippage on XAUUSD (3× baseline since Thursday).
"""
    return {
        "note": {"date": "2026-09-27", "path": "research/journal/2026-09-27.md", "markdown": note},
        "last_night": {"at": "2026-09-28T00:00:00Z", "bullets": [
            "Pinned `index_orb@v2`. E is +0.31R after 64 trades and the whole CI is above zero.",
            "`london_breakout_au@v1` leads the general version on XAUUSD, +0.24R vs +0.11R. Handover expected after 2 more trades.",
            "Queued job `orb-rr-sweep`: is 10R still the best target on NAS100 after costs?",
            "Watching `rsi2_reversion@v1`. The upper CI is −0.02R, so the evolver will retire it soon.",
        ]},
        "reviews": [
            {"time": "2026-09-28T16:00:00Z", "kind": "quick", "outcome": "No action · +2.4R over 9 trades"},
            {"time": "2026-09-28T12:00:00Z", "kind": "quick", "outcome": "Action · job orb-rr-sweep finished. Recorded verdict: 5R beats 10R on US30 (+0.07R)"},
            {"time": "2026-09-28T08:00:00Z", "kind": "quick", "outcome": "No action · +1.1R over 6 trades"},
            {"time": "2026-09-28T04:00:00Z", "kind": "quick", "outcome": "No action · +0.3R over 2 trades"},
            {"time": "2026-09-28T00:00:00Z", "kind": "deep", "outcome": "Pinned index_orb@v2, pruned london_breakout@v1, queued 1 job"},
        ],
        "experiments": [
            {"status": "open", "id": "orb-rr-sweep", "text": "Is 10R still the best target on NAS100 after costs?"},
            {"status": "open", "id": "au-handover", "text": "Does the adjusted gold breakout keep its lead over the general one?"},
            {"status": "done", "id": "vwap-adx-filter", "text": "An ADX < 18 filter did not help (ΔE +0.01R, n = 44). Rejected."},
            {"status": "done", "id": "squeeze-len", "text": "Squeezes of 6+ bars beat shorter ones (+0.19R). Queued for the evolver."},
        ],
        "evolution": [
            {"date": "2026-09-27", "event": "Promoted index_orb@v2", "detail": "beat v1 with P(better) = 0.86 after 30 trades"},
            {"date": "2026-09-25", "event": "New challenger london_breakout@v3", "detail": "rr 2.0 → 1.5 · adx_min filter on · findings F-0412, F-0419"},
            {"date": "2026-09-24", "event": "Dropped USDJPY from rsi2_reversion", "detail": "symbol verdict AVOID after 31 trades"},
        ],
    }


def health():
    return {
        "window_days": 7, "uptime_pct": 99.1, "reconnects": 5, "reconnects_manual": 0,
        "orders_ok": 425, "orders_rejected": 6,
        "last_publish": {"at": "2026-09-27T22:45:00Z", "commit": "a1b3c9e"},
        "gaps": [
            {"start": "2026-09-26T23:10:00Z", "duration_s": 28500, "positions": 3, "handled": "1 closed offline (SL), 2 resumed"},
            {"start": "2026-09-24T12:02:00Z", "duration_s": 9660, "positions": 1, "handled": "flatten overdue → closed on wake"},
            {"start": "2026-09-22T03:15:00Z", "duration_s": 3840, "positions": 0, "handled": "none"},
        ],
        "errors": [
            {"code": "ORD_10016", "count": 4, "last": "2026-09-27T07:00:00Z", "example": "invalid stops XAUUSD (SL inside stop level)"},
            {"code": "BROKER_TMO", "count": 2, "last": "2026-09-26T23:10:00Z", "example": "WebSocket timeout right after resume"},
        ],
    }


def review():
    return [
        {"id": "rsi2-family", "title": "rsi2_reversion: every variant is below zero",
         "reason": "v1 has E −0.09R after 71 trades. The agent recommends pausing the family.",
         "recommended": "prune", "decision": None, "target": {"family": "rsi2_reversion", "version": None}},
        {"id": "london-v1", "title": "london_breakout: v1 superseded",
         "reason": "v2 and v3 both beat v1. Pruning frees a slot (3/10 used).",
         "recommended": "prune", "decision": None, "target": {"family": "london_breakout", "version": 1}},
        {"id": "orb-v2-pin", "title": "index_orb@v2: consistent edge",
         "reason": "E +0.31R, CI above zero. Pin to protect it from automatic replacement.",
         "recommended": "pin", "decision": None, "target": {"family": "index_orb", "version": 2}},
    ]


def main():
    days = build_days()
    build_variants()
    build_fit()
    payloads = {
        "status": status(), "overview": overview(days), "equity": equity(days), "daily": daily(days),
        "leaderboard": leaderboard(), "fit": fit(), "flags": flags(), "positions": positions(),
        "families": families(), "trades": trades(), "agent": agent(), "health": health(), "review": review(),
    }
    OUT.mkdir(parents=True, exist_ok=True)
    for name, data in payloads.items():
        (OUT / f"{name}.json").write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"wrote {len(payloads)} fixtures to {OUT}")


if __name__ == "__main__":
    main()
