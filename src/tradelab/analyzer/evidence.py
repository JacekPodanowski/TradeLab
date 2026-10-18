"""The evidence system in the reports (docs/EVIDENCE.md §6, docs/REPORTS.md): the BRIEF's EVIDENCE line, SUMMARY's
EVIDENCE section, and a WHY line when the calibrator moved a value (the Executor checks it and may revert it).

    EVIDENCE finding α 0.10 (auto) | eta 3 | forward good 2 bad 1 | last move 10-12 α 0.10→0.12 (loosen …)
"""
from __future__ import annotations

import json
from datetime import datetime
from pathlib import Path


def _lines(p: Path) -> list[dict]:
    try:
        return [json.loads(x) for x in p.read_text(encoding="utf-8").splitlines() if x.strip()]
    except (OSError, ValueError):
        return []


def load(root: Path, data: Path) -> dict:
    """{params: [(key, value, auto, tuned, min, max)], forward: {good, bad}, moves: [...], held: [...]}"""
    from ..evidence import Ledger, config
    try:
        cfg = config(root, data)
    except Exception as e:                               # a bad control/evidence.yaml shows in the report
        return {"error": str(e)}
    fw = Ledger(data).forwards()
    st = {}
    try:
        st = json.loads((Path(data) / "evidence" / "calibrate.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        pass
    return {"params": [(p.key, p.value, p.auto, p.tuned, p.min, p.max) for p in cfg.params()],
            "forward": {"good": sum(1 for f in fw if f.get("outcome") == "good"),
                        "bad": sum(1 for f in fw if f.get("outcome") == "bad")},
            "moves": _lines(Path(data) / "evidence" / "events.jsonl"),
            "held": [m for m in st.get("last") or [] if "hold" in m], "last_run": st.get("last_run")}


def _short(key: str) -> str:
    return {"decide.evolver_finding.online_fdr.alpha": "finding α", "screen.evolver.halving.eta": "eta"}.get(key, key)


def brief_line(ev: dict | None) -> str:
    if not ev:
        return "EVIDENCE -"
    if ev.get("error"):
        return f"EVIDENCE control/evidence.yaml refused: {ev['error'][:120]}"
    auto = [f"{_short(k)} {v:g}" + (" (tuned)" if tuned else "") for k, v, a, tuned, *_ in ev["params"] if a]
    last = ev["moves"][-1] if ev["moves"] else None
    return ("EVIDENCE " + (" | ".join(auto) or "no auto values") + f" | forward good {ev['forward']['good']} "
            f"bad {ev['forward']['bad']} | last move " + (f"{last['at'][5:10]} {_short(last['key'])} {last['from']}→"
                                                          f"{last['to']} ({last['why'][:60]})" if last else "-"))


def why_lines(ev: dict | None, a: datetime, b: datetime) -> list[str]:
    """A calibrator move in the window wakes the Executor: it checks the move and may revert it."""
    out = []
    for m in (ev or {}).get("moves") or []:
        if a.isoformat() < (m.get("at") or "") <= b.isoformat():
            out.append(f"evidence tuned {m['key']} {m['from']}→{m['to']}: {m['why']} → docs/EVIDENCE.md#6")
    return out


def summary_lines(ev: dict | None) -> list[str]:
    if not ev or ev.get("error"):
        return [f"- control/evidence.yaml refused: {(ev or {}).get('error', 'not loaded')}"]
    rows = [f"| {k} | {v:g} | {'auto' if a else '-'}{' (tuned)' if t else ''} | "
            f"{'-' if lo is None else f'{lo:g}'} .. {'-' if hi is None else f'{hi:g}'} |"
            for k, v, a, t, lo, hi in ev["params"]]
    out = [f"forward outcomes (tier-2 winners on the demo): good {ev['forward']['good']}, bad {ev['forward']['bad']}; "
           f"calibrator last run {(ev.get('last_run') or '-')[:16]}", "",
           "| value | now | tunes | owner's bounds |", "|---|---|---|---|", *rows]
    if ev["moves"]:
        out += ["", "Moves:"] + [f"- {m['at'][:10]} {m['key']} {m['from']}→{m['to']}: {m['why']}" for m in ev["moves"][-5:]]
    if ev["held"]:
        out += ["", "Held last run:"] + [f"- {m['key']}: {m['hold']}" for m in ev["held"]]
    return out
