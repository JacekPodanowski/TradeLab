"""CLEAN (docs/REPORTS.md "From journal to reports"): the Trader's trade rows -> one flat record per real trade.

- dedupe: one trade per broker position (a takeover can make both Traders record it)
- drop what isn't a strategy's trade: no `strategy@vN` (manual or foreign positions) and rows without any R
- R: pnl / the money risked at the FILLED lots (the Trader computes it after lot rounding), so rounding that
  changed the risk is already in; a row without it falls back to the price R (`r_src` says which)
- mark offline closes (exit reason OFFLINE_*) and outliers (a loss beyond 1.5R: a gap through the stop)
- costs in R: the recorded spread, slippage and commission over the stop distance
"""
from __future__ import annotations

import math
import re
from datetime import datetime, timezone

TF_MINUTES = {"M1": 1, "M5": 5, "M15": 15, "M30": 30, "H1": 60, "H4": 240, "D1": 1440}
VARIANT = re.compile(r"^(?P<family>[a-z0-9_]+)@v(?P<version>\d+)$")
OUTLIER_LOSS_R = -1.5


def ts(s) -> datetime | None:
    if s is None or s == "":
        return None
    if isinstance(s, (int, float)):
        return datetime.fromtimestamp(float(s), timezone.utc)
    t = datetime.fromisoformat(str(s).replace("Z", "+00:00"))
    return t if t.tzinfo else t.replace(tzinfo=timezone.utc)


def iso(t: datetime | None) -> str | None:
    return None if t is None else t.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _f(x) -> float | None:
    try:
        v = float(x)
    except (TypeError, ValueError):
        return None
    return v if math.isfinite(v) else None


def clean_trades(rows: list[dict]) -> tuple[list[dict], dict]:
    """(clean trades by exit time, {reason: count} of what was dropped)."""
    dropped = {"duplicate": 0, "manual": 0, "no_r": 0}
    seen, out = set(), []
    for row in sorted(rows, key=lambda r: (str(r.get("exit_time") or r.get("time")), r.get("seq") or 0)):
        pid = str(row.get("position_id") or f"{row.get('node')}:{row.get('seq')}")
        if pid in seen:
            dropped["duplicate"] += 1
            continue
        seen.add(pid)
        m = VARIANT.match(str(row.get("strategy") or ""))
        if not m:
            dropped["manual"] += 1
            continue
        r, src = _f(row.get("r")), "pnl"
        if r is None:
            r, src = _f(row.get("price_r")), "price"
        if r is None:
            dropped["no_r"] += 1
            continue
        t_out = ts(row.get("exit_time") or row.get("time"))
        t_in = ts(row.get("open_time")) or t_out
        entry, sl0 = _f(row.get("entry")), _f(row.get("initial_sl"))
        dist = abs(entry - sl0) if entry is not None and sl0 is not None and entry != sl0 else None
        risk = _f(row.get("risk_money"))
        spread_r = _f(row.get("spread_entry")) / dist if dist and _f(row.get("spread_entry")) is not None else None
        slip_r = _f(row.get("slippage")) / dist if dist and _f(row.get("slippage")) is not None else None
        comm = _f(row.get("commission"))
        comm_r = abs(comm) / risk if comm is not None and risk else None
        parts = [x for x in (spread_r, slip_r, comm_r) if x is not None]
        tf = str(row.get("tf") or "")
        held = (t_out - t_in).total_seconds() / 60 / TF_MINUTES.get(tf, 1) if t_in and t_out else 0
        exit_reason = str(row.get("exit_reason") or "?")
        ctx = row.get("context")
        out.append({
            "id": pid, "node": row.get("node"), "variant": m.group(0), "family": m["family"], "version": int(m["version"]),
            "key": row.get("key"), "symbol": str(row.get("symbol") or ""), "tf": tf, "side": str(row.get("side") or ""),
            "t_in": t_in, "t_out": t_out, "day": t_out.date().isoformat(), "px_in": entry, "px_out": _f(row.get("exit")),
            "sl0": sl0, "tp0": _f(row.get("initial_tp")), "risk": risk, "pnl": _f(row.get("pnl")), "r": r, "r_src": src,
            "price_r": _f(row.get("price_r")), "exit": exit_reason, "offline": exit_reason.startswith("OFFLINE_"),
            "outlier": r < OUTLIER_LOSS_R, "spread": _f(row.get("spread_entry")), "slippage": _f(row.get("slippage")),
            "spread_r": spread_r, "slip_r": slip_r, "comm_r": comm_r, "cost_r": sum(parts) if parts else None,
            "bars": max(1, round(held)), "context": ctx if isinstance(ctx, dict) else {},
            "static_bracket_r": _f(row.get("static_bracket_r")), "no_manage_r": _f(row.get("no_manage_r"))})
    out.sort(key=lambda t: (t["t_out"], t["id"]))
    return out, dropped


def open_positions(opens: list[dict], trades: list[dict]) -> list[dict]:
    """Opens that have no closed trade yet (the Lab's view as of the last pull)."""
    closed = {str(t.get("position_id")) for t in trades}
    out, seen = [], set()
    for o in opens:
        pid = str(o.get("position_id"))
        if pid in closed or pid in seen:
            continue
        seen.add(pid)
        out.append({"id": pid, "variant": o.get("strategy"), "key": o.get("key"), "symbol": o.get("symbol"), "tf": o.get("tf"),
                    "side": o.get("side"), "opened_at": iso(ts(o.get("opened_at") or o.get("time"))),
                    "entry": _f(o.get("entry")), "sl": _f(o.get("sl") or o.get("initial_sl")),
                    "risk": _f(o.get("risk_money"))})
    return out
