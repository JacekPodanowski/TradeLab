"""results/SINCE.md (src/tradelab/research/since.py): what changed since the Executor's and the Inventor's last run."""
import subprocess
from datetime import datetime, timezone
from pathlib import Path

from tradelab.research import since

CELL = "{t:+.1f}R {n}tr ({m:+.2f}R/tr ±0.10)"


def _table(rows: dict[str, tuple[float, float]]) -> str:
    head = "| strategy | 1Y | 3Y | 5Y | 10Y |\n|---|---|---|---|---|\n"
    body = ""
    for v, (m, t) in rows.items():
        cell = CELL.format(t=t, n=300, m=m)
        body += f"| {v} | {cell} | {cell} | {cell} | {cell} |\n"
    return head + body + "\n## Costs\n"


INDEX = ("| formation | status | events | excess | 90% CI | q | backtest E | why |\n|---|---|---|---|---|---|---|---|\n"
         "| [aaa](aaa.md) | {s} | 120 | +0.05 R | [0, 1] | 0.4 | -0.01R | {w} |\n")
EVOLVER = ("| family | key | at | outcome | hours | backtests | from cells | why |\n|---|---|---|---|---|---|---|---|\n"
           "| fam | fam@v1 | {at} | {o} | 0.1 | 5 | 0 | {w} |\n")


def _git(root, *a):
    subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@t", *a], cwd=root, check=True, capture_output=True)


def _w(root, rel, text):
    p = Path(root) / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, encoding="utf-8", newline="\n")


def _repo(tmp_path):
    _git(tmp_path, "init", "-q", "-b", "main")
    _w(tmp_path, "results/BACKFILL.md", _table({"old@v1": (0.05, 20.0)}))
    _w(tmp_path, "results/formations/INDEX.md", INDEX.format(s="untested", w="waiting"))
    _w(tmp_path, "results/EVOLVER.md", EVOLVER.format(at="2026-10-01T10:00", o="refused", w="no finding"))
    _w(tmp_path, "control/portfolio.yaml", "families:\n  old: {enabled: true}\n")
    _w(tmp_path, "strategies/archive/ARCHIVE.md", "- 2026-10-01 · **gone** · lost\n")
    _w(tmp_path, "research/inbox/free/x.md", "# x\n")
    _git(tmp_path, "add", "-A")
    _git(tmp_path, "commit", "-q", "-m", "manager: first run")
    return tmp_path


def test_baseline_is_the_agents_own_commit(tmp_path):
    root = _repo(tmp_path)
    _w(root, "a.txt", "1")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "Inventor: an owner session, not the routine")
    assert since.find_baseline(root, "Executor", "manager:").sha
    assert since.find_baseline(root, "Inventor", "inventor:").sha is None      # no routine commit, PLAN.md absent


def test_baseline_falls_back_to_plans_last_runs(tmp_path):
    root = _repo(tmp_path)
    _w(root, "PLAN.md", "## Last runs\n\n- Inventor · 2099-01-01 06:00 UTC · Lab online · x\n")
    assert since.find_baseline(root, "Inventor", "inventor:").sha     # the newest commit before that time


def test_what_changed_since_the_last_run(tmp_path):
    root = _repo(tmp_path)
    _w(root, "results/BACKFILL.md", _table({"old@v1": (0.05, 20.0), "new@v2": (0.12, 60.0)}))
    _w(root, "results/formations/INDEX.md", INDEX.format(s="rejected", w="no edge: excess +0.05 R"))
    _w(root, "results/EVOLVER.md", EVOLVER.format(at="2026-10-09T10:00", o="refused", w="no finding"))
    _w(root, "results/jobs/auto-placebo-new-v2.md", "# answer\n")
    _w(root, "control/portfolio.yaml", "families:\n  old: {enabled: true, pin: [v2], prune: [v1]}\n")
    _w(root, "strategies/archive/ARCHIVE.md", "- 2026-10-01 · **gone** · lost\n- 2026-10-09 · **fresh** · no edge\n")
    text = since.since_md(root, datetime(2026, 10, 9, tzinfo=timezone.utc))
    man = text.split("## Executor")[1].split("## Inventor")[0]
    assert "new@v2 (new): 3Y +0.12R/tr ±0.10 on 300" in man
    assert "old@v1" not in man                                    # unchanged rows are not news
    assert "untested → rejected" in man and "aaa" in man
    assert "auto-placebo-new-v2" in man and "1 new" in man
    assert "evolver: 1 search" in man and "1 refused" in man
    assert "old: pin ['v2'], prune ['v1']" in man
    assert "fresh" in man and "gone" not in man
    assert "not built yet" in man and "T-64" not in man and "T-72" not in man       # the formation recipe (T-72) exists now
    assert "strategies from formations" in man.split("nothing new")[1]


def test_nothing_new_is_one_line(tmp_path):
    root = _repo(tmp_path)
    man = since.since_md(root).split("## Executor")[1].split("## Inventor")[0]
    assert "nothing new: backfill, formation verdicts, job answers, evolver searches" in man
    assert man.count("\n") < 14


def test_inbox_cards_and_the_line_budget(tmp_path):
    root = _repo(tmp_path)
    inbox = root / "research" / "inbox" / "free"
    (inbox / "x.md").write_text("## 1 · STRATEGY · A\n## 2 · FORMATION · B\n## 3 · RULE · C\n", encoding="utf-8")
    (inbox / "brokers.md").write_text("## 1 · LEAD · Broker costs compared\n## 2 · NOT-TO-TRADE · y\n", encoding="utf-8")
    cards = since.inbox(root, 10)
    assert "- x: testable 3 (1 strategy, 1 formation, 1 rule)" in cards
    assert "- brokers: nothing testable → read for: brokers / costs" in cards
    for i in range(120):
        (inbox / f"f{i:03d}.md").write_text("## 1 · RULE · r\n", encoding="utf-8")
    text = since.since_md(root)
    assert len(text.splitlines()) <= since.MAX_LINES
    assert "more files" in text


def test_cards_count_imported_files_once_the_intake_log_exists(tmp_path):
    root = _repo(tmp_path)
    (root / "research" / "inbox" / "free" / "x.md").write_text("## 1 · STRATEGY · A\n", encoding="utf-8")
    _w(root, "research/intake.jsonl", '{"name": "a", "state": "imported", "source": "x#1"}\n'
                                      '{"name": "b", "state": "refused", "why": "python block", "source": "z#1"}\n')
    assert "files imported 1" in since.card(root, root / "research" / "inbox" / "free" / "x.md")
    man = since.since_md(root).split("## Executor")[1].split("## Inventor")[0]
    assert "b: refused (python block)" in man
    assert "imports" not in man.split("nothing new")[-1] or "T-64" not in man


def test_harvested_drafts_survive_by_their_backfill_or_verdict(tmp_path):
    root = _repo(tmp_path)
    _w(root, "results/BACKFILL.md", _table({"h_win@v1": (0.1, 30.0), "h_lose@v1": (-0.1, -30.0)}))
    for fam in ("h_win", "h_lose"):
        _w(root, f"strategies/{fam}/v1.tsf.yaml", "tsf: '1.2'\n")
    _w(root, "formations/h_form.yaml", "id: h_form\nstatus: confirmed\n")
    _w(root, "research/intake.jsonl", "".join(
        f'{{"name": "{n}", "kind": "{k}", "state": "imported", "source": "x#1"}}\n'
        for n, k in (("h_win", "strategy"), ("h_lose", "strategy"), ("h_form", "formation"))))
    assert since.harvested_survivors(root) == ["h_win", "formation h_form"]
    assert "harvested drafts that survived (review" in since.since_md(root)


def test_write_only_when_changed(tmp_path):
    root = _repo(tmp_path)
    now = datetime(2026, 10, 9, tzinfo=timezone.utc)
    assert since.write_since_md(root, now) is True
    assert since.write_since_md(root, now) is False
    assert (root / "results" / "SINCE.md").read_text(encoding="utf-8").startswith("# SINCE · 2026-10-09")


def test_no_git_history_still_writes_a_page(tmp_path):
    (tmp_path / "results").mkdir()
    text = since.since_md(tmp_path)
    assert "no earlier run found" in text and "## Inbox" in text


def test_looks_broken_reads_the_archive_report_once_it_exists(tmp_path):
    root = _repo(tmp_path)
    assert "not built yet" in since.looks_broken(root)
    _w(root, "results/ARCHIVE.md", "# Archive\n\n## Looks broken, not failed (never archived)\n- strategy **zero_cells**: 0 trades in 12 cells\n"
                                   "\n## The rule says archive, but left\n- nothing\n")
    out = since.looks_broken(root)
    assert "1 → results/ARCHIVE.md" in out and "strategy zero_cells: 0 trades" in out
    _w(root, "results/ARCHIVE.md", "## Looks broken, not failed\n- nothing\n\n## Next\n- x\n")
    assert since.looks_broken(root).endswith("none")


def _bt(rows):
    head = "variant,symbol,tf,period,start,end,n,e,sd,ci_lo,ci_hi,pf,dd,skipped,verdict,data_warning,score,sd_day,tracks\n"
    return head + "".join(f"{v},ALL,,{p},,,{n},{e},,,,,,,,,,,\n" for v, p, n, e in rows)


def _strat(root, fam, n, parent):
    _w(root, f"strategies/{fam}/v{n}.tsf.yaml", f"meta:\n  id: {fam}\n  version: {n}\n  lineage: {{parent: {parent}}}\n")


def test_no_bite_flags_a_version_with_its_parents_trades(tmp_path):
    for n, parent in ((1, "null"), (2, "fam@v1"), (3, "fam@v1")):
        _strat(tmp_path, "fam", n, parent)
    _w(tmp_path, "results/data/backtests.csv", _bt([
        ("fam@v1", "3Y", 300, 0.1), ("fam@v1", "5Y", 500, 0.2),
        ("fam@v2", "3Y", 300, 0.1), ("fam@v2", "5Y", 500, 0.2),          # the same to the cent: flagged
        ("fam@v3", "3Y", 300, 0.1), ("fam@v3", "5Y", 501, 0.2)]))        # one trade more: a real result
    got = since.no_bite(tmp_path)
    assert len(got) == 1 and "fam@v2 = fam@v1 (3Y, 5Y)" in got[0] and "fam@v3" not in got[0]


def test_no_bite_needs_two_periods_and_skips_pruned_versions(tmp_path):
    _strat(tmp_path, "fam", 1, "null")
    _strat(tmp_path, "fam", 2, "fam@v1")
    _w(tmp_path, "results/data/backtests.csv", _bt([("fam@v1", "3Y", 300, 0.1), ("fam@v2", "3Y", 300, 0.1)]))
    assert since.no_bite(tmp_path) == []                                 # one period is too early to say
    _w(tmp_path, "results/data/backtests.csv", _bt([("fam@v1", "3Y", 300, 0.1), ("fam@v1", "5Y", 5, 0.2),
                                                    ("fam@v2", "3Y", 300, 0.1), ("fam@v2", "5Y", 5, 0.2)]))
    _w(tmp_path, "control/portfolio.yaml", "families:\n  fam: {enabled: false, prune: [v2]}\n")
    assert since.no_bite(tmp_path) == []


def test_researcher_section_lists_its_rules_answers_since_its_last_run(tmp_path):
    root = _repo(tmp_path)
    rule = "### K-x-001 · a law\n**Owner:** Researcher\n**Tested by:** formation aaa, job old-job\n\n"
    _w(root, "knowledge/under_test.md", "# under test\n\n" + rule + "### K-x-002 · not mine\n**Tested by:** job other-job\n")
    _w(root, "results/jobs/old-job.md", "# JOB old-job | backfill\n")
    _w(root, "results/jobs/other-job.md", "# JOB other-job\n")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "researcher: run")
    _w(root, "results/formations/aaa.md", "# aaa verdict\n")
    text = since.since_md(root, datetime(2026, 10, 9, tzinfo=timezone.utc))
    res = text.split("## Researcher")[1]
    assert "K-x-001: formation aaa answered" in res and "old-job" not in res.split("Decisions")[0]
    assert "other-job" not in res and "K-x-002" not in res
    assert "every test has answered" in res and "K-x-001" in res.split("Decisions")[1]


def test_a_stalled_routine_is_a_decision_line_for_the_executor(tmp_path):
    (tmp_path / "control").mkdir()
    (tmp_path / "control" / "agents.yaml").write_text('inventor:\n  routine: "0 23 * * *"\n')
    (tmp_path / "RAPORT.md").write_text("## Inventor\n\n- 2026-01-01 23:20 UTC · old\n")
    assert "routine stopped" in since.stalled_routines(tmp_path)[0] and "Inventor" in since.stalled_routines(tmp_path)[0]
    (tmp_path / "RAPORT.md").write_text(f"## Inventor\n\n- {datetime.now(timezone.utc):%Y-%m-%d %H:%M} UTC · now\n")
    assert since.stalled_routines(tmp_path) == []
