"""tradelab check (check.py): PLAN.md's limits, the 6-hour WORKING lock, the Day plan's built files."""
from tradelab import check

HEAD = "## Day plan · 2026-10-20 (Inventor) · budget 12 · Sent: 1 of 12\n"


def test_plan_over_200_lines_without_the_day_plan_fails():
    text = "# P\n" + "x\n" * 201 + HEAD + "y\n" * 50
    bad = check.plan_problems(text)
    assert any("without the Day plan" in b for b in bad)
    assert any("Day plan is" in b for b in bad)


def test_plan_within_limits_passes():
    assert check.plan_problems("# P\n" + HEAD + "### Bet 1 · a\n") == []


def test_a_handoff_over_three_lines_fails_and_three_passes():
    ok = "## For the Executor\n- a\n  b\n  c\n- d\n"
    long = "## For the Executor\n- a\n  b\n  c\n  d\n"
    assert check.plan_problems(ok) == []
    assert "4 lines" in check.plan_problems(long)[0]


def test_a_working_slot_over_six_hours_fails_on_a_fake_clock():
    text = "## Current\n### Sonnet 1 · WORKING\nStatus: x\n### Sonnet 2\n"
    assert check.stale_locks(text, lambda n: 0.0, now=7 * 3600)[0].startswith("line 2")
    assert check.stale_locks(text, lambda n: 0.0, now=5 * 3600) == []
    assert check.stale_locks(text, lambda n: None, now=99 * 3600) == []


def test_a_built_file_must_exist_in_place_or_in_an_archive(tmp_path):
    (tmp_path / "formations" / "archive").mkdir(parents=True)
    (tmp_path / "formations" / "archive" / "b.yaml").write_text("x")
    text = HEAD + "· 03:10 Executor: built formations/a.yaml and formations/b.yaml\n· 04:00 read formations/c.yaml\n"
    bad = check.missing_built(tmp_path, text)
    assert bad == ["the Day plan says `formations/a.yaml` was built, but it does not exist"]
