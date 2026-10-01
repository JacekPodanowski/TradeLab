"""The evolver's events (data/evolver/events.jsonl) → the BRIEF's EVOLVER line, SUMMARY's EVOLUTION 7d table
and the NEEDS_ACTION reasons (docs/REPORTS.md): a new version, a promotion, a retirement or a family at its cap.
"""
from __future__ import annotations

import json
from datetime import datetime, timedelta
from pathlib import Path

from .clean import ts

ACT = {"NEW": "new ◆", "PROMOTE": "promote ★", "RETIRE": "retire ✕", "NEEDS_REVIEW": "cap"}
WHY = ("NEW", "PROMOTE", "RETIRE", "NEEDS_REVIEW")


def load(data: Path, now: datetime) -> dict:
    """{events: the last 30 days, state: the search in progress (or None)}."""
    out = []
    try:
        lines = (Path(data) / "evolver" / "events.jsonl").read_text(encoding="utf-8").splitlines()
    except OSError:
        lines = []
    for line in lines:
        try:
            e = json.loads(line)
            e["t"] = ts(e["at"])
        except (ValueError, KeyError, TypeError):
            continue
        if e["t"] and e["t"] >= now - timedelta(days=30):
            out.append(e)
    try:
        state = json.loads((Path(data) / "evolver" / "state.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        state = {}
    return {"events": out, "search": state.get("search")}


def _in(evo: dict | None, a: datetime, b: datetime) -> list[dict]:
    return [e for e in (evo or {}).get("events") or [] if a < e["t"] <= b]


def brief_line(evo: dict | None, a: datetime, b: datetime) -> str:
    """EVOLVER new london_breakout@v3 (rr 2.0→1.5) | promote - | retire - | refused 2 | searching ema_pullback@v1 (oos)"""
    if evo is None:
        return "EVOLVER -"
    win = _in(evo, a, b)
    parts = []
    for kind, word in (("NEW", "new"), ("PROMOTE", "promote"), ("RETIRE", "retire")):
        es = [e for e in win if e["event"] == kind]
        parts.append(f"{word} " + (", ".join(e.get("variant", "?") + (f" ({e['change']})" if e.get("change") else "")
                                             for e in es[:3]) or "-"))
    parts.append(f"refused {sum(1 for e in win if e['event'] == 'REFUSED')}")
    caps = [e["family"] for e in win if e["event"] == "NEEDS_REVIEW"]
    if caps:
        parts.append("cap " + ", ".join(caps[:3]))
    s = evo.get("search")
    parts.append(f"searching {s['parent']}{' on ' + s['specialize'] if s.get('specialize') else ''} ({s['stage']})"
                 if s else "idle")
    return "EVOLVER " + " | ".join(parts)


def why_lines(evo: dict | None, a: datetime, b: datetime) -> list[str]:
    out = []
    for e in _in(evo, a, b):
        if e["event"] in WHY:
            out.append(f"evolver {e['event']} {e.get('variant') or e['family']}: {e.get('change') or e.get('why') or ''}"
                       f" → SUMMARY.md#evolution-7d")
    return out


def summary_lines(evo: dict | None, now: datetime) -> list[str]:
    """The EVOLUTION 7d table: what the evolver did, and why it refused (one line per search)."""
    rows = [e for e in _in(evo, now - timedelta(days=7), now) if e["event"] in ACT or e["event"] == "REFUSED"]
    if not rows:
        return ["- (no evolver events in 7 days)"]
    out = ["|when |event    |variant|change|why|"]
    for e in rows[-15:]:
        out.append(f"|{e['t']:%m-%d}|{ACT.get(e['event'], 'refused')}|{e.get('variant') or e['family']}|"
                   f"{e.get('change') or '-'}|{(e.get('why') or '').replace('|', '/')[:120]}|")
    if len(rows) > 15:
        out.append(f"(+{len(rows) - 15} more → data/evolver/events.jsonl)")
    return out
