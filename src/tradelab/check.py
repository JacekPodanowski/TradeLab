"""`tradelab check`: the one check every routine runs before its commit (T-182).

Five checks, each a pass / fail line: TODO.md's shape (`todocheck`), PLAN.md's limits (200 lines without the Day plan, the Day
plan at most 45, a handoff at most 3 lines), no TODO.md slot `· WORKING` for more than 6 hours (git blame of its heading),
every file a Day plan log line says was `built` still exists (archived files count), and the event calendar's errors
(`eventscheck`, only when config/events/ is there: a wrong event time is a wrong test). Exit 0 all pass, 2 any fail.
`plan_problems`, `stale_locks` and `missing_built` are pure (the clock and the blame are passed in); `main` prints.
"""
from __future__ import annotations

import re
import subprocess
import time
from pathlib import Path
from typing import Callable

from . import eventscheck, planstatus, todocheck

PLAN_MAX = 200
DAY_PLAN_MAX = 45
HANDOFF_MAX = 3
LOCK_HOURS = 6
HANDOFF_SECTIONS = ("For the Inventor", "For the Executor", "For the Developer")


def plan_problems(text: str) -> list[str]:
    """PLAN.md's limits: lines outside the Day plan, the Day plan's own lines, each handoff's length."""
    lines = text.splitlines()
    outside = day = 0
    in_day = False
    section, bullet_start, bullet_len = "", 0, 0
    problems: list[str] = []

    def close() -> None:
        if bullet_start and bullet_len > HANDOFF_MAX:
            problems.append(f"line {bullet_start}: handoff in `{section}` is {bullet_len} lines (max {HANDOFF_MAX})")

    for n, ln in enumerate(lines, 1):
        if ln.startswith("## "):
            close()
            bullet_start = bullet_len = 0
            section = ln[3:].strip()
            in_day = section.startswith("Day plan")
        if in_day:
            day += 1
        else:
            outside += 1
        if section in HANDOFF_SECTIONS:
            if ln.startswith("- "):
                close()
                bullet_start, bullet_len = n, 1
            elif bullet_start and ln.strip() and not ln.startswith("#"):
                bullet_len += 1
            elif not ln.strip():
                close()
                bullet_start = bullet_len = 0
    close()
    if outside > PLAN_MAX:
        problems.insert(0, f"PLAN.md is {outside} lines without the Day plan (max {PLAN_MAX})")
    # the plan's own section: the dated one; the short instruction block above it is not counted
    dated = sum(1 for _ in _dated_day_plan(lines))
    if dated > DAY_PLAN_MAX:
        problems.insert(0, f"the Day plan is {dated} lines (max {DAY_PLAN_MAX})")
    return problems


def _dated_day_plan(lines: list[str]):
    on = False
    for ln in lines:
        if ln.startswith("## "):
            on = bool(planstatus.HEADER.match(ln))
        if on:
            yield ln


def _blame_time(root: Path, n: int) -> float | None:
    """Commit time (epoch seconds) of TODO.md line n, from git blame; None when git can't say."""
    try:
        out = subprocess.run(["git", "blame", "-L", f"{n},{n}", "--porcelain", "TODO.md"], cwd=root, capture_output=True,
                             text=True, check=True, timeout=60).stdout
    except (OSError, subprocess.SubprocessError):
        return None
    m = re.search(r"^committer-time (\d+)$", out, re.M)
    return float(m.group(1)) if m else None


def stale_locks(text: str, blame: Callable[[int], float | None], now: float, hours: float = LOCK_HOURS) -> list[str]:
    """Each `### <Model> N · WORKING` heading whose line was last committed over `hours` ago."""
    out = []
    for n, ln in enumerate(text.splitlines(), 1):
        if ln.startswith("### ") and ln.rstrip().endswith("· WORKING"):
            t = blame(n)
            if t is not None and now - t > hours * 3600:
                out.append(f"line {n}: `{ln[4:].strip()}` has been WORKING for {(now - t) / 3600:.0f} h (max {hours:g})")
    return out


def missing_built(root: Path, text: str) -> list[str]:
    """Files a Day plan log line (`· hh:mm Executor: built …`) names that exist neither in place nor in an archive/ beside it."""
    problems: list[str] = []
    for ln in _dated_day_plan(text.splitlines()):
        if not (ln.startswith("·") and re.search(r"\bbuilt\b", ln)):
            continue
        for path in planstatus.PATH.findall(ln):
            p = Path(path)
            if not any((root / c).exists() for c in (p, p.parent / "archive" / p.name, p.parent / "archive" / p.parent.name / p.name,
                                                      p.parent / "discovered" / p.name)):
                problems.append(f"the Day plan says `{path}` was built, but it does not exist")
    return problems


def event_problems(root: Path) -> list[str]:
    """The event calendar's errors (config/events/, docs/EVENTS.md); nothing to say where there is no calendar."""
    from . import events
    return eventscheck.check(root=root)[0] if events.known_years(root) else []


def main(root: Path, now: float | None = None) -> int:
    results: list[tuple[str, list[str]]] = []
    todo, plan = root / "TODO.md", root / "PLAN.md"
    todo_text = todo.read_text(encoding="utf-8") if todo.exists() else None
    plan_text = plan.read_text(encoding="utf-8") if plan.exists() else None
    results.append(("TODO.md shape", todocheck.check(todo_text) if todo_text is not None else ["TODO.md not found"]))
    results.append(("PLAN.md limits", plan_problems(plan_text) if plan_text is not None else ["PLAN.md not found"]))
    results.append(("no stale WORKING slot", stale_locks(todo_text, lambda n: _blame_time(root, n), now or time.time())
                    if todo_text else []))
    results.append(("the Day plan's built files exist", missing_built(root, plan_text) if plan_text else []))
    results.append(("the event calendar", event_problems(root)))
    for name, bad in results:
        print(f"{'pass' if not bad else 'FAIL'}  {name}")
        for b in bad:
            print(f"      {b}")
    return 2 if any(b for _, b in results) else 0
