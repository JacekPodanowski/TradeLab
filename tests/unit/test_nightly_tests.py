"""The nightly full test run (research/nightly_tests.py, T-156): always a fake pytest result, never a nested run."""
from __future__ import annotations

import subprocess
from datetime import datetime, timezone

from tradelab.research import nightly_tests as nt

UTC = timezone.utc
NOW = datetime(2026, 10, 17, 3, 5, tzinfo=UTC)

RED = """FAILED tests/unit/test_a.py::test_x - assert 1 == 2
ERROR tests/unit/test_b.py::test_y
2 failed, 5 passed, 1 skipped in 12.3s
"""
GREEN = "7 passed in 3.2s\n"


def git_repo(tmp_path):
    def git(*a):
        subprocess.run(["git", "-C", str(tmp_path), "-c", "user.name=Ann", "-c", "user.email=a@x", *a], check=True,
                       capture_output=True)
    git("init", "-q")
    (tmp_path / "tests/unit").mkdir(parents=True)
    (tmp_path / "tests/unit/test_a.py").write_text("x = 1\n")
    git("add", ".")
    git("commit", "-q", "-m", "add a")


def test_parse_counts_and_red():
    counts, red = nt.parse(RED)
    assert counts == {"failed": 2, "passed": 5, "skipped": 1}
    assert red == [("tests/unit/test_a.py::test_x", "assert 1 == 2"), ("tests/unit/test_b.py::test_y", "")]


def test_red_run_names_the_author_of_the_file(tmp_path):
    git_repo(tmp_path)
    assert nt.run(tmp_path, NOW, runner=lambda root: (1, RED)) == "red"
    md = (tmp_path / "results/TESTS.md").read_text(encoding="utf-8")
    assert "**Status:** red" in md and "Written 2026-10-17 03:05 UTC" in md
    assert "| `tests/unit/test_a.py::test_x` | assert 1 == 2 | " in md and " add a |" in md
    assert "unknown" in md                                     # test_b.py has no commit


def test_green_run_and_a_cut_run(tmp_path):
    assert nt.run(tmp_path, NOW, runner=lambda root: (0, GREEN)) == "green"
    assert "7 passed, 0 failed" in (tmp_path / "results/TESTS.md").read_text(encoding="utf-8")
    assert nt.run(tmp_path, NOW, runner=lambda root: (None, "")) == "incomplete"
    assert nt.run(tmp_path, NOW, runner=lambda root: (2, "collection error\n")) == "incomplete"


def test_due_once_a_day_after_three(tmp_path):
    assert not nt.due(tmp_path, datetime(2026, 10, 17, 2, 59, tzinfo=UTC))
    assert nt.due(tmp_path, NOW)                               # no report yet
    nt.run(tmp_path, NOW, runner=lambda root: (0, GREEN))
    assert not nt.due(tmp_path, datetime(2026, 10, 17, 20, 0, tzinfo=UTC))
    assert nt.due(tmp_path, datetime(2026, 10, 18, 3, 0, tzinfo=UTC))
