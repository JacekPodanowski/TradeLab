"""`tradelab todo check`: TODO.md's shape (T-172).

On 2026-10-16/17 TODO.md carried a second copy of its Rules, Owner's findings, For you and two slots, pasted into a slot
heading, and four routine runs edited it without noticing. This reads the file and lists each way it has lost its shape:
a `## ` section twice or out of the Rules' order, a `#### ` id twice, a slot heading that is not `### <Haiku|Sonnet|Opus> N`
(`· WORKING` only beside a `Status:` line), a heading over 120 characters, History over 10 lines or not newest first.
Exit 0 clean, 2 with each problem's line. `doctor.todo_shape` shows it as one line of `tradelab doctor`.
"""
from __future__ import annotations

import re
from pathlib import Path

SECTIONS = ["Rules for this file", "Owner's findings", "For you", "Current", "Later", "History"]   # the Rules' order
HEADING_MAX = 120
HISTORY_MAX = 10
SLOT = re.compile(r"^### (Haiku|Sonnet|Opus) \d+( · WORKING)?$")
TASK_ID = re.compile(r"\((T-\d+)\)")
DATE = re.compile(r"^(\d{4}-\d\d-\d\d) · ")


def check(text: str) -> list[str]:
    """Every problem in a TODO.md text, as `line N: what`."""
    problems: list[str] = []
    lines = text.splitlines()
    seen_sections: dict[str, int] = {}
    last_rank = -1
    ids: dict[str, int] = {}
    in_slot_working: tuple[int, bool] | None = None
    section = ""
    history: list[tuple[int, str]] = []
    for n, line in enumerate(lines, 1):
        if line.startswith("#") and len(line) > HEADING_MAX:
            problems.append(f"line {n}: heading over {HEADING_MAX} characters ({len(line)})")
        if in_slot_working and not in_slot_working[1]:
            if line.startswith("Status:"):
                in_slot_working = (in_slot_working[0], True)
            elif line.startswith("#"):
                problems.append(f"line {in_slot_working[0]}: slot is WORKING but has no Status: line")
                in_slot_working = None
        if line.startswith("## "):
            name = line[3:].strip()
            key = next((s for s in SECTIONS if name.startswith(s)), None)
            if key is None:
                problems.append(f"line {n}: unknown section `{name}`")
                section = name
                continue
            section = key
            if key in seen_sections:
                problems.append(f"line {n}: section `{key}` twice (first at line {seen_sections[key]})")
            seen_sections.setdefault(key, n)
            rank = SECTIONS.index(key)
            if rank < last_rank:
                problems.append(f"line {n}: section `{key}` out of order")
            last_rank = max(last_rank, rank)
        elif line.startswith("### ") and section in ("For you", "Current"):
            if re.match(r"^### (Haiku|Sonnet|Opus)\b", line):
                if not SLOT.match(line):
                    problems.append(f"line {n}: slot heading must be `### <Haiku|Sonnet|Opus> N` with an optional ` · WORKING`: {line[:60]}")
                elif line.endswith("WORKING"):
                    in_slot_working = (n, False)
        elif line.startswith("#### "):
            m = TASK_ID.search(line)
            if m:
                if m.group(1) in ids:
                    problems.append(f"line {n}: task id {m.group(1)} twice (first at line {ids[m.group(1)]})")
                ids.setdefault(m.group(1), n)
        elif section == "History" and line.strip() and not line.startswith("<!--"):
            history.append((n, line))
    if in_slot_working and not in_slot_working[1]:
        problems.append(f"line {in_slot_working[0]}: slot is WORKING but has no Status: line")
    for key in SECTIONS:
        if key != "Current" and key not in seen_sections:
            problems.append(f"section `{key}` missing")
    if len(history) > HISTORY_MAX:
        problems.append(f"line {history[HISTORY_MAX][0]}: History has {len(history)} lines (keep {HISTORY_MAX})")
    dates = [(n, m.group(1)) for n, ln in history if (m := DATE.match(ln))]
    for (_, a), (n, b) in zip(dates, dates[1:]):
        if b > a:
            problems.append(f"line {n}: History not newest first ({b} after {a})")
            break
    return problems


def main(root: Path) -> int:
    path = root / "TODO.md"
    if not path.exists():
        print("todo check: TODO.md not found")
        return 1
    problems = check(path.read_text(encoding="utf-8"))
    for p in problems:
        print(p)
    print(f"todo check: {'clean' if not problems else f'{len(problems)} problem(s)'}")
    return 2 if problems else 0
