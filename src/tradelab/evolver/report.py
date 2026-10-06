"""results/EVOLVER.md (T-43): what the evolver did, for cloud sessions, which have no data/.

The research worker writes it after each evolver step (and when the evolver starts or stops waiting), from
data/evolver/: per family its last search (state.json `done`), the search in progress, the last events, and the
out-of-sample folds and first candidates of the latest search in registry.jsonl. Only aggregates and R: no
trades, no account data. Written only when its content changed, so the hourly publish commits it only then.
"""
from __future__ import annotations

import logging
from datetime import datetime, timezone
from pathlib import Path

from .store import Store
from .variants import label

log = logging.getLogger("tradelab.evolver")
UTC = timezone.utc
EVENTS = 30
CANDIDATES = 8


def _n(x, d: int = 3) -> str:
    return "?" if x is None else f"{x:+.{d}f}" if isinstance(x, float) else str(x)


def _p(x) -> str:
    return "?" if x is None else f"{x:.2g}"


def _changes(row: dict) -> str:
    try:
        return label(row.get("changes") or []) or "parent"
    except (KeyError, TypeError, AttributeError):
        return "?"


def evolver_md(data: Path, waiting: str | None = None, now: datetime | None = None) -> str:
    now = now or datetime.now(UTC)
    store = Store(data)
    st = store.state()
    events = store.events()
    reg = store.registry()
    lines = [f"# EVOLVER · {now:%Y-%m-%d}", "",
             "Written by the research worker after each evolver step (T-43), from data/evolver/ (docs/EVOLUTION.md).",
             "R per trade; d = the variant minus its parent on the same trades.", ""]
    lines.append(f"- **waits:** {waiting}" if waiting else "- **waits:** no")
    s = st.get("search")
    if s:
        lines.append(f"- **searching:** {s.get('id')} {s.get('parent')}"
                     + (f" on {s['specialize']}" if s.get("specialize") else "")
                     + f", stage {s.get('stage')}, since {str(s.get('started_at'))[:16]}, {s.get('units', 0)} backtests"
                     f" ({s.get('reused', 0)} from backfill cells), {len(s.get('todo') or [])} queued")
    else:
        lines.append("- **searching:** nothing")

    done = st.get("done") or {}
    lines += ["", "## Last search per family", ""]
    if done:
        lines += ["| family | key | at | outcome | hours | backtests | from cells | why |", "|---|---|---|---|---|---|---|---|"]
        for fam, d in sorted(done.items()):
            hours = f"{(d.get('duration_s') or 0) / 3600:.2f}"
            why = str(d.get("why") or "").replace("|", "/")
            lines.append(f"| {fam} | {str(d.get('key')).replace('|', ' · ')} | {str(d.get('at'))[:16]} | {d.get('outcome')} | {hours} | "
                         f"{d.get('backtests', 0)} | {d.get('from_cells', 0)} | {why} |")
    else:
        lines.append("none yet")

    lines += ["", f"## Last {EVENTS} events", ""]
    for e in events[-EVENTS:]:
        extra = " ".join(f"{k}={e[k]}" for k in ("variant", "search", "symbol", "change", "origin") if e.get(k))
        lines.append(f"- {str(e.get('at'))[:16]} {e.get('event')} {e.get('family')} {extra}: "
                     f"{str(e.get('why') or '')[:300]}")
    if not events:
        lines.append("none yet")

    last = next((r.get("search") for r in reversed(reg) if r.get("search")), None)
    oos_id = next((r.get("search") for r in reversed(reg) if r.get("role") == "oos_fold"), None)
    lines += ["", "## Out of sample" + (f" (the last search that got there: {oos_id})" if oos_id else ""), ""]
    if oos_id:
        lines += ["| fold | changes | n | E | d | se | p | ok | why |", "|---|---|---|---|---|---|---|---|---|"]
        for r in reg:
            if r.get("search") == oos_id and r.get("role") in ("oos_fold", "oos"):
                fold = r.get("fold") or "pooled"
                ok = r.get("ok") if r.get("role") == "oos_fold" else "".join("+" if x else "-" for x in r.get("folds") or [])
                why = str(r.get("why") or "").replace("|", "/")
                lines.append(f"| {fold} | {_changes(r)} | {r.get('n')} | {_n(r.get('e'))} | {_n(r.get('d'))} | "
                             f"{_p(r.get('se'))} | {_p(r.get('p'))} | {ok} | {why} |")
    else:
        lines.append("no search has reached out of sample yet")

    plats = [r for r in reg if r.get("role") == "plateau"][-CANDIDATES:]
    lines += ["", "## Finalists: plateau or spike (tools audit A-27)", "",
              "score = the mean E of the finalist's grid neighbours / its own E (>= 0.7 = a plateau, kept); "
              "ranks = Spearman of IS vs OOS E over the parent, the finalist and its neighbours (>= 0.5: the ranking holds).", ""]
    if plats:
        oos_by = {r.get("search"): r for r in reg if r.get("role") == "oos"}
        lines += ["| search | changes | E | neighbours E | score | kept | ranks |", "|---|---|---|---|---|---|---|"]
        for r in plats:
            sc = r.get("score")
            nb = ", ".join(_n(e) for e in r.get("neighbours_e") or [])
            rk = (oos_by.get(r.get("search")) or {}).get("spearman")
            lines.append(f"| {r.get('search')} | {_changes(r)} | {_n(r.get('e'))} | {nb or '?'} | "
                         f"{'?' if sc is None else f'{sc:.2f}'} | {'yes' if r.get('ok') else 'no'} | {_n(rk, 2)} |")
    else:
        lines.append("no finalist with a tuned value yet")

    cps = [r for r in reg if r.get("role") == "cpcv"][-CANDIDATES:]
    lines += ["", "## CPCV: does the selection hold on purged paths? (tools audit A-28)", "",
              "The search's choice redone on every split of the window into N groups with K test groups (purged, "
              "embargoed); paths = C(N-1, K-1) out-of-sample paths; kept when the pick beats the parent on enough of them.", ""]
    if cps:
        lines += ["| search | finalist | paths beating the parent | mean d | picks | kept |", "|---|---|---|---|---|---|"]
        for r in cps:
            picks = ", ".join(f"{k} {v}" for k, v in sorted((r.get("picks") or {}).items(), key=lambda kv: -kv[1]))
            lines.append(f"| {r.get('search')} | {_changes(r)} | {r.get('beat')} of {r.get('paths')} | "
                         f"{_n(r.get('d'))} | {picks} | {'yes' if r.get('ok') else 'no'} |")
    else:
        lines.append("no search has reached CPCV yet")

    lines += ["", f"## Candidates of the latest search{f' ({last})' if last else ''}", ""]
    rows = [r for r in reg if last and r.get("search") == last]
    if rows:
        roles: dict[str, int] = {}
        for r in rows:
            roles[r.get("role") or "?"] = roles.get(r.get("role") or "?", 0) + 1
        lines.append("registry rows: " + ", ".join(f"{k} {v}" for k, v in roles.items()) + "; the first in order:")
        for r in rows[:CANDIDATES]:
            n = f"n {r['n']}, " if r.get("n") is not None else ""
            lines.append(f"- {r.get('id')} {r.get('role')} {_changes(r)}: {n}d {_n(r.get('d'))}, p {_p(r.get('p'))}")
    else:
        lines.append("none yet")
    lines.append("")
    return "\n".join(lines)


def write(root: Path, data: Path, waiting: str | None = None) -> bool:
    """Write results/EVOLVER.md when its content changed. Returns True when written."""
    p = Path(root) / "results" / "EVOLVER.md"
    try:
        text = evolver_md(data, waiting)
        if p.exists() and p.read_text(encoding="utf-8") == text:
            return False
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text, encoding="utf-8", newline="\n")
        return True
    except OSError as e:
        log.warning("results/EVOLVER.md: %s", e)
        return False
