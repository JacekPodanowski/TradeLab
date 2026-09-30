"""Research jobs and the Lab's bar data in the reports (T-07): the BRIEF's JOBS line, WHY lines, and HEALTH's
BAR DATA section.

    j = status(root, data, a, b)       # jobs answered / refused in the window, running, waiting, bar freshness
    brief_line(j)                      # "JOBS    done ... | refused ... | waiting 1 | running backfill | ..."
    j["why"]                           # WHY lines: a job answered or refused, a symbol's bars stale
    health_lines(j["bars"])            # HEALTH.md ## BAR DATA
"""
from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path

UTC = timezone.utc


def _json(p: Path) -> dict:
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}


def _in(t: str | None, a: datetime, b: datetime) -> bool:
    if not t:
        return False
    x = datetime.fromisoformat(t)
    x = x if x.tzinfo else x.replace(tzinfo=UTC)
    return a < x <= b


def status(root: Path, data: Path, a: datetime, b: datetime) -> dict:
    from ..research import jobs as research_jobs
    from ..research import topup
    root, data = Path(root), Path(data)
    st = research_jobs.load_state(data)
    done = sorted(k for k, v in st.items() if v.get("state") == "done" and _in(v.get("finished_at"), a, b))
    refused = sorted(k for k, v in st.items() if v.get("state") == "refused" and _in(v.get("finished_at"), a, b))
    try:
        waiting = len(research_jobs.pending(root, data))
    except OSError:
        waiting = 0
    ws = _json(data / "research" / "status.json")
    running = (ws.get("current_job") or {}).get("kind") or ("job" if ws.get("current_job") else None)
    cells = (_json(data / "research" / "backfill" / "state.json").get("cells") or {}).values()
    n = sum(1 for c in cells if c.get("state") == "done" and _in(c.get("finished_at"), a, b))
    try:
        bars = topup.freshness(root, data, b)
    except OSError:
        bars = {}
    tu = topup.read_state(data)
    why = [f"job done {j} → jobs/{j}.md" for j in done]
    why += [f"job refused {j}: {(st[j].get('reason') or '')[:80]} → jobs/{j}.md" for j in refused]
    stale = sorted(s for s, f in bars.items() if f["stale"])
    if stale:
        why.append(f"bar cache stale: {', '.join(stale)} (over 2 h behind on a trading day) → HEALTH.md#bar-data")
    return {"done": done, "refused": refused, "waiting": waiting, "running": running, "cells_done": n,
            "variants": research_jobs.variants_tried(data), "bars": bars, "topup": tu, "why": why}


def brief_line(j: dict) -> str:
    return (f"JOBS    done {', '.join(j['done'][:3]) or '-'}"
            + (f" | refused {', '.join(j.get('refused')[:3])}" if j.get("refused") else "")
            + f" | waiting {j.get('waiting', 0)} | running {j['running'] or '-'}"
            + f" | backfill cells done {j['cells_done']}"
            + (f" | sweep variants tried {j['variants']}" if j.get("variants") else ""))


def _lag(s: float | None) -> str:
    if s is None:
        return "-"
    return f"{s / 3600:.1f}h" if s >= 5400 else f"{s / 60:.0f}m"


def health_lines(bars: dict | None, tu: dict | None = None) -> list[str]:
    """## BAR DATA: how far the Lab's M1 cache reaches, per symbol, and the stale ones."""
    lines = ["", "## BAR DATA (the Lab's M1 cache; topped up hourly; stale = over 2 h behind on a trading day)"]
    if not bars:
        return lines + ["- no bar cache found (scripts/history_download.py fills it)"]
    tu = tu or {}
    if tu.get("last_run"):
        errs = [s for s, r in (tu.get("symbols") or {}).items() if r.get("error")]
        lines.append(f"last top-up {tu['last_run'][:16].replace('T', ' ')} UTC (through the Trader)"
                     + (f" | failed: {', '.join(errs)}" if errs else ""))
    else:
        lines.append("last top-up: never (the research worker runs it every hour)")
    lines.append(" | ".join(f"{s} {_lag(f['lag_s'])}" + (" STALE" if f["stale"] else "") for s, f in bars.items()))
    stale = [s for s, f in bars.items() if f["stale"]]
    lines.append(f"stale: {', '.join(stale)}" if stale else "stale: none")
    return lines
