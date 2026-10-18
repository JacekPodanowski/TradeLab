"""HEALTH: when the Trader was evaluating the market, what happened while it wasn't, and its errors grouped.

Down time is the union of:
- GAP events (the loop didn't run: the PC slept), start -> end
- NOT_EVALUATED events with a range (bar closes the Trader missed), start -> end + 1 minute
- restarts: from the last row the Trader wrote before a TRADER_STARTED to that start (it was not running)

"Not evaluated" is not "rejected" (TODO.md, decided 2026-09-29): those minutes had no decisions at all.
The window ends at the Trader's last collected row, not at now: rows arrive every 4 hours, so the time
since the last pull isn't down time.
"""
from __future__ import annotations

from datetime import datetime, timedelta

from .clean import iso, ts

GAP_E_MIN_S = 30 * 60           # a gap this long wakes the Executor (docs/REPORTS.md NEEDS_ACTION)
RESTART_MIN_S = 120             # a stop shorter than this between two rows isn't a gap
ERROR_EVENTS = {"LOOP_ERROR", "TRACK_ERROR", "RECONCILE_ERROR", "STOPS_MISSING_CLOSED", "BUNDLE_REFUSED",
                "BROKER_ERROR", "BROKER_LOST", "BROKER_NOT_CONFIGURED", "LAB_HISTORY_GAP"}


def _merge(spans: list[tuple[datetime, datetime, str]]) -> list[list]:
    out: list[list] = []
    for a, b, why in sorted(spans):
        if out and a <= out[-1][1]:
            out[-1][1] = max(out[-1][1], b)
            out[-1][2].add(why)
        else:
            out.append([a, b, {why}])
    return out


def down_spans(events: list[dict], beats: list[datetime]) -> list[list]:
    """Merged [start, end, {why}] spans when the Trader wasn't evaluating. `beats` = times of every row it
    wrote (events and equity rows), to find where a stopped Trader went quiet."""
    spans = []
    beats = sorted(beats)
    for e in events:
        code = e.get("code")
        if code == "GAP" or (code == "NOT_EVALUATED" and e.get("start") and e.get("end")):
            a, b = ts(e.get("start")), ts(e.get("end"))
            if a and b and b > a:
                spans.append((a, b + (timedelta(minutes=1) if code == "NOT_EVALUATED" else timedelta()), code))
        elif code == "TRADER_STARTED":
            t = ts(e.get("time"))
            before = [x for x in beats if x < t]
            if before and (t - before[-1]).total_seconds() >= RESTART_MIN_S:
                spans.append((before[-1], t, "RESTART"))
    return _merge(spans)


def _clip(spans, a: datetime, b: datetime) -> list[list]:
    return [[max(x, a), min(y, b), w] for x, y, w in spans if y > a and x < b]


def health(events: list[dict], equity: list[dict], orders: list[dict], trades: list[dict], opens: list[dict],
           start: datetime, end: datetime | None = None) -> dict:
    """Health over [start, end]; `end` defaults to the last row the Trader wrote."""
    beats = [ts(r["time"]) for r in events + equity if r.get("time")]
    if not beats:
        return {"uptime_pct": None, "window_start": iso(start), "window_end": None, "gaps": [], "reconnects": None,
                "orders_ok": None, "orders_rejected": None, "errors": [], "gap_s": 0}
    end = end or max(beats)
    first = min(beats)
    a = max(start, first)
    spans = _clip(down_spans(events, beats), a, end)
    total = (end - a).total_seconds()
    down = sum((y - x).total_seconds() for x, y, _ in spans)
    in_win = [e for e in events if a <= ts(e["time"]) <= end]

    gaps = []
    for x, y, why in spans:
        hit = [o for o in opens if (ts(o.get("time")) or x) < y]
        hit = [o for o in hit if not any(t.get("id") == str(o.get("position_id")) and t["t_out"] <= x for t in trades)]
        off = [t for t in trades if t["offline"] and x <= t["t_out"] <= y + timedelta(minutes=5)]
        handled = (f"{len(off)} closed offline ({', '.join(sorted({t['exit'][8:] for t in off}))})" if off else "") \
            + (f"{', ' if off else ''}{len(hit) - len(off)} resumed" if len(hit) > len(off) else "")
        gaps.append({"start": iso(x), "duration_s": round((y - x).total_seconds()), "positions": len(hit),
                     "handled": handled or "none", "why": "+".join(sorted(why))})

    starts = [e for e in in_win if e.get("code") == "TRADER_STARTED"]
    connects = [e for e in in_win if e.get("code") == "BROKER_CONNECTED"]
    first_after_start = 0                        # the first connect after each start isn't a reconnect
    for s in starts:
        after = [c for c in connects if ts(c["time"]) >= ts(s["time"])]
        if after:
            first_after_start += 1
    o_win = [o for o in orders if a <= ts(o["time"]) <= end]
    return {"uptime_pct": 100.0 * (1 - down / total) if total > 0 else 100.0, "window_start": iso(a), "window_end": iso(end),
            "gaps": sorted(gaps, key=lambda g: g["start"], reverse=True), "gap_s": round(down),
            "reconnects": max(0, len(connects) - first_after_start),
            "orders_ok": sum(1 for o in o_win if o.get("ok")), "orders_rejected": sum(1 for o in o_win if not o.get("ok")),
            "errors": errors(in_win, o_win)}


def errors(events: list[dict], orders: list[dict]) -> list[dict]:
    """Grouped by code, with counts (docs/REPORTS.md rule 3): rejected orders as ORD_<broker code>, error events
    by their own code. Most frequent first."""
    groups: dict[str, dict] = {}

    def add(code: str, time: str, example: str):
        g = groups.setdefault(code, {"code": code, "count": 0, "first": time, "last": time, "example": example})
        g["count"] += 1
        g["first"], g["last"] = min(g["first"], time), max(g["last"], time)
        if example:
            g["example"] = example

    for e in events:
        if e.get("code") in ERROR_EVENTS:
            add(e["code"], iso(ts(e["time"])), " ".join(str(e.get("error") or e.get("key") or "").split())[:80])
    for o in orders:
        if not o.get("ok"):
            add(f"ORD_{o.get('code') or 'FAILED'}", iso(ts(o["time"])),
                f"{o.get('symbol') or ''} {' '.join(str(o.get('message') or '').split())}".strip()[:80])
    return sorted(groups.values(), key=lambda g: (-g["count"], g["code"]))
