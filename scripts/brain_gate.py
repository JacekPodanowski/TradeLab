"""The gate (docs/AI_TEAM.md, T-09): should this push wake the Manager?

Run by .github/workflows/brain-gate.yml on every push to main that touches results/BRIEF.md or the partner's
folder. Python only, the standard library only (the runner doesn't install TradeLab), 0 tokens. It wakes the
Manager only for a reason from control/agents.yaml → manager.wake_if:

    needs_action           the BRIEF says NEEDS_ACTION yes (its WHY lines carry the reasons: a confirmed formation,
                           a drawdown alert, a new invert candidate, ...); once per BRIEF
    partner_reply          a new NEW-TB-M<n>.md arrived in Z_Communication/trading_bot/
    research_queue_empty   the BRIEF's JOBS line shows nothing waiting and nothing running; once a day

and at most manager.max_runs_per_day − 1 times a UTC day (one run stays for the scheduled deep review). The state
(the day's count, the BRIEFs already woken for) lives in the workflow's cache between runs.

    python scripts/brain_gate.py --brief results/BRIEF.md --changed changed.txt --state .gate/state.json \
        --agents control/agents.yaml [--today 2026-10-01]
prints GitHub output lines: `wake=true|false` and `reasons=<one line>`.
"""
from __future__ import annotations

import argparse
import json
import re
from datetime import datetime, timezone
from pathlib import Path

REASONS = ("needs_action", "partner_reply", "research_queue_empty")


def agents_limits(text: str) -> tuple[int, set[str]]:
    """(max_runs_per_day, wake_if) from control/agents.yaml, read without a YAML library."""
    m = re.search(r"^\s*max_runs_per_day:\s*(\d+)", text, re.M)
    w = re.search(r"^\s*wake_if:\s*\[([^\]]*)\]", text, re.M)
    runs = int(m[1]) if m else 4
    wake = {x.strip() for x in w[1].split(",") if x.strip()} if w else set(REASONS)
    return runs, wake


def brief_info(text: str) -> dict:
    """{stamp, needs_action, why: [...], queue_empty} from results/BRIEF.md."""
    stamp = re.match(r"# BRIEF (\S+)", text)
    jobs = re.search(r"^JOBS\s+(.*)$", text, re.M)
    jl = jobs[1] if jobs else ""
    return {"stamp": stamp[1] if stamp else None,
            "needs_action": bool(re.search(r"^NEEDS_ACTION\s+yes", text, re.M)),
            "why": re.findall(r"^WHY \d+ (.*)$", text, re.M),
            "queue_empty": bool(jobs) and "waiting 0" in jl and "running -" in jl}


def partner_replies(changed: str) -> list[str]:
    """New partner messages in a `git diff --name-status` listing (added or renamed into place, never a rename
    of ours to -READ)."""
    out = []
    for ln in changed.splitlines():
        parts = ln.split("\t")
        if not parts or not parts[0] or parts[0][0] not in "AR":
            continue
        path = parts[-1]
        if re.fullmatch(r"Z_Communication/trading_bot/NEW-TB-M\d+\.md", path):
            out.append(path.rsplit("/", 1)[1][4:-3])
    return out


def decide(brief: dict | None, replies: list[str], state: dict, today: str, max_runs: int,
           wake_if: set[str]) -> tuple[bool, list[str], dict]:
    """(wake, reasons, new state)."""
    st = dict(state) if state.get("date") == today else {"date": today, "runs": 0, "queue_empty_woken": False}
    st.setdefault("briefs", list(state.get("briefs") or [])[-20:])
    reasons = []
    if brief and "needs_action" in wake_if and brief["needs_action"] and brief["stamp"] not in st["briefs"]:
        reasons.append("needs_action: " + ("; ".join(brief["why"][:4]) or "see BRIEF.md"))
    if replies and "partner_reply" in wake_if:
        reasons.append("partner_reply: " + ", ".join(replies))
    if brief and "research_queue_empty" in wake_if and brief["queue_empty"] and not st.get("queue_empty_woken"):
        reasons.append("research_queue_empty: nothing waiting or running (JOBS line)")
    if not reasons:
        return False, [], st
    if st["runs"] >= max(0, max_runs - 1):                      # one run a day stays for the deep review
        return False, [f"capped ({st['runs']} wake runs today): " + " | ".join(reasons)], st
    st["runs"] += 1
    if brief and brief["stamp"]:
        st["briefs"] = (st["briefs"] + [brief["stamp"]])[-20:]
    if any(r.startswith("research_queue_empty") for r in reasons):
        st["queue_empty_woken"] = True
    return True, reasons, st


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--brief", default="results/BRIEF.md")
    ap.add_argument("--changed", default=None)
    ap.add_argument("--state", default=".gate/state.json")
    ap.add_argument("--agents", default="control/agents.yaml")
    ap.add_argument("--today", default=None)
    a = ap.parse_args(argv)
    today = a.today or datetime.now(timezone.utc).strftime("%Y-%m-%d")
    bp, sp, cp = Path(a.brief), Path(a.state), Path(a.changed) if a.changed else None
    brief = brief_info(bp.read_text(encoding="utf-8")) if bp.exists() else None
    replies = partner_replies(cp.read_text(encoding="utf-8")) if cp and cp.exists() else []
    try:
        state = json.loads(sp.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        state = {}
    runs, wake_if = agents_limits(Path(a.agents).read_text(encoding="utf-8")) if Path(a.agents).exists() else (4, set(REASONS))
    wake, reasons, st = decide(brief, replies, state, today, runs, wake_if)
    sp.parent.mkdir(parents=True, exist_ok=True)
    sp.write_text(json.dumps(st), encoding="utf-8")
    print(f"wake={'true' if wake else 'false'}")
    print("reasons=" + (" | ".join(reasons) or "none").replace("\n", " ")[:900])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
