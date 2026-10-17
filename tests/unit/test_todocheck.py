"""`tradelab todo check`: TODO.md's shape (src/tradelab/todocheck.py, T-172)."""
from __future__ import annotations

from tradelab import doctor, todocheck

CLEAN = """# TradeLab: what's left

## Rules for this file
- rules

## Owner's findings

## For you

### Haiku 1

#### Do a thing (T-1)
Haiku.

### Sonnet 1 · WORKING
Status: building

#### Another (T-2)

## Later

## History
2026-10-17 · Newer (T-2) · DONE
2026-10-16 · Older (T-1) · DONE
"""


def test_a_clean_file_has_no_problem():
    assert todocheck.check(CLEAN) == []


def test_a_duplicated_section_is_named():
    problems = todocheck.check(CLEAN + "\n## Rules for this file\n- again\n")
    assert any("section `Rules for this file` twice" in p for p in problems)
    assert any("out of order" in p for p in problems)


def test_a_duplicated_task_id_is_named():
    problems = todocheck.check(CLEAN.replace("(T-2)\n\n## Later", "(T-1)\n\n## Later"))
    assert any("task id T-1 twice" in p for p in problems)


def test_a_broken_slot_heading_is_named():
    assert any("slot heading" in p for p in todocheck.check(CLEAN.replace("### Haiku 1", "### Haiku")))
    assert any("no Status" in p for p in todocheck.check(CLEAN.replace("Status: building\n", "")))


def test_a_long_heading_and_a_long_or_unsorted_history_are_named():
    assert any("over 120" in p for p in todocheck.check(CLEAN + "#### " + "x" * 130 + " (T-9)\n"))
    many = CLEAN + "".join(f"2026-10-01 · line {i}\n" for i in range(10))
    assert any("History has" in p for p in todocheck.check(many))
    swapped = CLEAN.replace("2026-10-17 · Newer", "2026-10-15 · Newer")
    assert any("not newest first" in p for p in todocheck.check(swapped))


def test_doctor_shows_the_shape_as_a_check():
    class Src(doctor.Source):
        def __init__(self, text):
            self.text = text

        def read(self, path):
            return self.text if path == "TODO.md" else None

    assert doctor.todo_shape(Src(CLEAN))[0].ok
    bad = doctor.todo_shape(Src(CLEAN + "\n## History\n"))[0]
    assert not bad.ok and "twice" in bad.evidence
    assert doctor.todo_shape(Src(None)) == []
