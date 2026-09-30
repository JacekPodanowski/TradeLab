"""The panel's tables: data/analyzer/<endpoint>.json in exactly the shapes of docs/API.md (the fixtures' shapes),
so the dashboard serves files and never needs the database. Written by every analyzer run.
"""
from __future__ import annotations

import json
import os
from pathlib import Path

from .clean import iso
from .metrics import Model, version_status
from .stats import rnd, verdict

TRADES_KEEP = 5000               # the newest trades the panel can list and open (all of them are in trades.csv)


def leaderboard(m: Model) -> list[dict]:
    out = []
    for v, s in m.variants.items():
        out.append({"variant": v, "family": s["family"], "version": s["version"], "scope": s["scope"],
                    "adjusted_for": s["adjusted_for"], "status": s["status"], "n": s["n"], "win_rate": rnd(s["win_rate"], 0),
                    "e": rnd(s["e"]), "ci_lo": rnd(s["ci_lo"]), "ci_hi": rnd(s["ci_hi"]), "pf": rnd(s["pf"], 2),
                    "max_dd_r": rnd(s["max_dd_r"]), "e30": rnd(s["e30"]), "spark": s["spark"],
                    "timeframes": [{"tf": tf, "e": rnd(x["e"]), "n": x["n"]} for tf, x in sorted(s["by_tf"].items())],
                    "flag": next((f["code"] for f in m.flags if f["item"] == v), None)})
    return sorted(out, key=lambda v: v["e"], reverse=True)


def families(m: Model) -> list[dict]:
    """Every family in the library, traded or not: its versions, timeframes and symbols from the files, with the
    live numbers where there are trades."""
    out = []
    for fam, meta in sorted(m.library.items()):
        s = m.families.get(fam) or {}
        by_tf, by_sym = s.get("by_tf") or {}, s.get("by_symbol") or {}
        tfs = sorted({tf for v in meta["versions"].values() for tf in v["timeframes"]} | set(by_tf),
                     key=lambda x: ("MHD".index(x[0]), int(x[1:])) if x[:1] in "MHD" and x[1:].isdigit() else (9, 0))
        syms = sorted({sym for v in meta["versions"].values() for sym in v["symbols"]} | set(by_sym))
        prune = {str(x) for x in (m.portfolio.get(fam) or {}).get("prune") or []}
        out.append({"id": fam, "scope": meta.get("scope", "general"), "adjusted_for": meta.get("adjusted_for"),
                    "base": meta.get("base"), "description": meta.get("description") or "",
                    "versions": [{"v": f"v{v}", "status": version_status(fam, v, m.library, m.portfolio)}
                                 for v in sorted(meta["versions"])],
                    "timeframes": [{"tf": tf, "e": rnd(by_tf[tf]["e"]) if tf in by_tf else None} for tf in tfs],
                    "symbols": [{"symbol": sym, "verdict": verdict(by_sym[sym]) if sym in by_sym else "OPEN",
                                 "e": rnd(by_sym[sym]["e"]) if sym in by_sym else None,
                                 "n": by_sym[sym]["n"] if sym in by_sym else 0} for sym in syms],
                    "cap_used": sum(1 for v in meta["versions"] if f"v{v}" not in prune), "cap_max": m.cap_max})
    return out


def trades(m: Model) -> list[dict]:
    out = []
    for t in m.trades[-TRADES_KEEP:]:
        out.append({"id": t["id"], "closed_at": iso(t["t_out"]), "variant": t["variant"], "symbol": t["symbol"],
                    "timeframe": t["tf"], "side": "long" if t["side"] in ("long", "buy") else "short", "r": rnd(t["r"]),
                    "exit_reason": t["exit"], "bars": t["bars"], "context": t["context"],
                    # for the detail drawer (bars come from the Lab's bar cache when it's opened)
                    "opened_at": iso(t["t_in"]), "entry_price": t["px_in"], "exit_price": t["px_out"], "sl": t["sl0"],
                    "tp": t["tp0"]})
    return out


def positions(m: Model) -> list[dict]:
    return [{"id": p["id"], "variant": p["variant"], "symbol": p["symbol"], "timeframe": p["tf"],
             "side": "long" if p["side"] in ("long", "buy") else "short", "opened_at": p["opened_at"], "open_r": None,
             "entry": p["entry"], "sl": p["sl"], "risk": p["risk"]} for p in m.open]


def health(m: Model) -> dict:
    h = m.health
    return {"window_days": 7, "uptime_pct": rnd(h.get("uptime_pct"), 1), "reconnects": h.get("reconnects"),
            "reconnects_manual": None, "orders_ok": h.get("orders_ok"), "orders_rejected": h.get("orders_rejected"),
            "last_publish": None, "gaps": [{k: g[k] for k in ("start", "duration_s", "positions", "handled")} for g in h.get("gaps") or []],
            "errors": [{k: e[k] for k in ("code", "count", "last", "example")} for e in h.get("errors") or []]}


def overview(m: Model) -> dict:
    o = {k: v for k, v in m.overview.items() if k != "stats"}
    for k in ("cum_r", "today_r", "r_5d", "e_all"):
        o[k] = rnd(o[k])
    for k in ("equity", "start_equity", "open_risk_usd"):
        o[k] = rnd(o[k])
    o["win_rate"] = rnd(o["win_rate"], 0)
    o["open_risk_pct"] = rnd(o["open_risk_pct"], 3)
    return o


def write(m: Model, out: Path, run: dict) -> None:
    out.mkdir(parents=True, exist_ok=True)
    docs = {"overview": overview(m), "equity": m.equity_curve, "daily": m.daily, "leaderboard": leaderboard(m), "fit": m.fit,
            "flags": [{k: f[k] for k in ("code", "item", "detail", "severity")} for f in m.flags],
            "positions": positions(m), "families": families(m), "trades": trades(m), "health": health(m),
            "review": m.review, "run": run}
    for name, doc in docs.items():
        tmp = out / f".{name}.json.tmp"
        tmp.write_text(json.dumps(doc, separators=(",", ":"), default=str), encoding="utf-8")
        os.replace(tmp, out / f"{name}.json")
