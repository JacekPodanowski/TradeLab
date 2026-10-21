"""planstatus: the Day plan parsed, each named file's state, the Sent count against git (T-181)."""
import subprocess

import pytest

from tradelab import planstatus as ps

PLAN = """# PLAN
## Day plan

generic header, ignored

## Day plan · 2026-10-20 (Inventor) · budget 5 · Sent: 1 of 5
### Bet 1 · A strategy
- build now: strategies/fam/v2.tsf.yaml = parent + a gate
### Bet 2 · A job
- build now: control/jobs/jobx.yaml, then formations/missing.yaml
### Bet 3 · A formation
- build now: formations/form1.yaml
## For the Inventor
- strategies/other/v9.tsf.yaml is not in the plan
"""

CSV = """variant,symbol,tf,period,start,end,n,e,sd,ci_lo,ci_hi,pf,dd,skipped,verdict,data_warning,score,sd_day,tracks,wins,be_wr
fam@v2,ALL,ALL,3Y,a,b,120,0.2,1,0,1,1,1,,,,3.1,1,1,1,1
fam@v2,ALL,ALL,5Y,a,b,200,0.15,1,0,1,1,1,,,,2.9,1,1,1,1
fam@v2,ALL,H4,10Y,a,b,5,0.5,1,0,1,1,1,,,,9,1,1,1,1
"""


@pytest.fixture
def repo(tmp_path):
    (tmp_path / "PLAN.md").write_text(PLAN, encoding="utf-8")
    for rel, body in {
        "results/data/backtests.csv": CSV,
        "strategies/fam/v2.tsf.yaml": "x: 1\n",
        "control/jobs/jobx.yaml": "job: filter\n",
        "formations/form1.yaml": "id: form1\nstatus: confirmed\n",
        "results/formations/form1.md": "# form1\n",
    }.items():
        f = tmp_path / rel
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(body, encoding="utf-8")
    return tmp_path


def test_parse_reads_the_header_and_each_bets_paths():
    plan = ps.parse(PLAN)
    assert (plan.date, plan.budget, plan.sent) == ("2026-10-20", 5, 1)
    assert [b.paths for b in plan.bets] == [["strategies/fam/v2.tsf.yaml"],
                                            ["control/jobs/jobx.yaml", "formations/missing.yaml"],
                                            ["formations/form1.yaml"]]


def test_parse_refuses_a_plan_without_a_dated_day_plan():
    with pytest.raises(ValueError):
        ps.parse("## Day plan\nnothing\n")


def test_a_strategy_is_answered_by_its_all_rows_only(repo):
    built, answered, nums = ps.status(repo, "strategies/fam/v2.tsf.yaml", ps._cells(repo))
    assert built and answered
    assert "3Y n 120 +0.200R score 3.10" in nums and "10Y" not in nums


def test_a_job_waits_until_its_answer_exists_and_a_missing_file_is_not_built(repo):
    cells = ps._cells(repo)
    assert ps.status(repo, "control/jobs/jobx.yaml", cells) == (True, False, "")
    (repo / "results/jobs").mkdir(parents=True)
    (repo / "results/jobs/jobx.md").write_text("# JOB\nQ: Does it pay?\n", encoding="utf-8")
    assert ps.status(repo, "control/jobs/jobx.yaml", cells) == (True, True, "Does it pay?")
    assert ps.status(repo, "formations/missing.yaml", cells)[:2] == (False, False)


def test_a_formation_is_answered_with_a_verdict_and_its_page(repo):
    assert ps.status(repo, "formations/form1.yaml", {}) == (True, True, "confirmed")


def _git(repo, *a):
    subprocess.run(["git", *a], cwd=repo, check=True, capture_output=True)


def test_sent_is_checked_against_the_files_git_added(repo, capsys):
    _git(repo, "init", "-q")
    _git(repo, "-c", "user.email=a@b", "-c", "user.name=t", "add", "-A")
    _git(repo, "-c", "user.email=a@b", "-c", "user.name=t", "commit", "-qm", "x")
    text, warns = ps.render(repo, ps.parse(PLAN.replace("2026-10-20", "2020-01-01")))
    assert "NOT built" in text and "waiting" in text
    assert any("3 named file(s)" in w and "says 1" in w for w in warns)


def test_main_exits_2_when_the_plan_does_not_parse(tmp_path, capsys):
    (tmp_path / "PLAN.md").write_text("# nothing\n", encoding="utf-8")
    assert ps.main(tmp_path) == 2
    assert ps.main(tmp_path / "none") == 2


def test_a_strategy_the_lab_archived_still_counts_as_built(repo):
    (repo / "strategies/fam/v2.tsf.yaml").rename(repo / "strategies/fam/moved")
    arch = repo / "strategies/archive/fam"
    arch.mkdir(parents=True)
    (arch / "v2.tsf.yaml").write_text("x: 1\n", encoding="utf-8")
    built, _, _ = ps.status(repo, "strategies/fam/v2.tsf.yaml", ps._cells(repo))
    assert built
    assert ps.archived_path("strategies/fam/v2.tsf.yaml") == "strategies/archive/fam/v2.tsf.yaml"
    assert ps.archived_path("control/jobs/jobx.yaml") is None
