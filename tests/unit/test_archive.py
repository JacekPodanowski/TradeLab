"""The archive (src/tradelab/archive.py): failed strategies / formations and their reports leave the live folders."""
import json
from datetime import date
from pathlib import Path

import pytest
import yaml

from tradelab import archive as ar


def _repo(tmp_path):
    (tmp_path / "strategies" / "bad").mkdir(parents=True)
    (tmp_path / "strategies" / "bad" / "v1.tsf.yaml").write_text("x")
    (tmp_path / "strategies" / "good").mkdir()
    (tmp_path / "strategies" / "good" / "v1.tsf.yaml").write_text("x")
    (tmp_path / "strategies" / "slow").mkdir()
    (tmp_path / "results" / "families").mkdir(parents=True)
    (tmp_path / "results" / "families" / "bad.md").write_text("r")
    (tmp_path / "results" / "charts").mkdir()
    (tmp_path / "results" / "charts" / "bad_equity.svg").write_text("s")
    (tmp_path / "control").mkdir()
    (tmp_path / "control" / "portfolio.yaml").write_text(
        "# head\nfamilies:\n  bad:  {enabled: true}\n  good: {enabled: true}\n\n# tail\n")
    (tmp_path / "formations").mkdir()
    for fid, st in (("f1", "rejected"), ("f1_inverse", "rejected"), ("f2", "rejected"),
                    ("f2_inverse", "needs_more_data"), ("f3", "needs_more_data")):
        (tmp_path / "formations" / f"{fid}.yaml").write_text(f"id: {fid}\nstatus: {st}\n")
    (tmp_path / "results" / "formations").mkdir()
    (tmp_path / "results" / "formations" / "f1.md").write_text("r")
    (tmp_path / "results" / "BACKFILL.md").write_text(
        "| strategy | 1Y | 3Y | 5Y | 10Y |\n|---|---|---|---|---|\n"
        "| bad@v1 | -1.0R 50tr (-0.02R/tr ±0.20) n<100 | +1.0R 500tr (+0.00R/tr ±0.08) | -2.0R 900tr (-0.00R/tr ±0.02) "
        "| -50.0R 2000tr (-0.03R/tr ±0.02) |\n"
        "| good@v1 | +5.0R 120tr (+0.04R/tr ±0.10) | +30.0R 500tr (+0.06R/tr ±0.08) | +9.0R 900tr (+0.01R/tr ±0.02) "
        "| -50.0R 2000tr (-0.03R/tr ±0.02) |\n"
        "| gone@v1 | x | -10.0R 500tr (-0.05R/tr ±0.03) | -9.0R 900tr (-0.01R/tr ±0.02) | |\n"
        "| slow@v1 | -0.2R 106tr (-0.00R/tr ±0.26) | +1.0R 500tr (+0.00R/tr ±0.03) | 3/14 running "
        "| +60.0R 2000tr (+0.03R/tr ±0.02) |\n"
        "\n## Costs\n| good@v1 | x | -99.0R 999tr (-0.50R/tr ±0.01) | -1.0R 999tr (-0.50R/tr ±0.01) | |\n", encoding="utf-8")
    return tmp_path


def test_suggest_follows_the_rules(tmp_path):
    root = _repo(tmp_path)
    pf = root / "control" / "portfolio.yaml"
    pf.write_text(pf.read_text().replace("{enabled: true}", "{enabled: false}"))      # none trades on the demo
    s = ar.suggest(root, today=date(2026, 10, 6))
    assert [f for f, _ in s["strategies"]] == ["bad"]      # good and slow: the Inventor's; gone has no folder
    assert "no edge now" in dict(s["strategies"])["bad"]
    assert [f for f, _ in s["formations"]] == ["f1"]       # the inverse of f2 is still open
    assert [f for f, _ in s["watch"]] == ["good", "slow"]
    assert "a new regime, or luck?" in dict(s["watch"])["good"]
    assert s["watch_formations"] == []                    # f3 has no verdict from the current study


def test_the_archive_rule_judges_now_and_overall():
    rl = ar.RULE_DEFAULTS

    def c(t, n, m, h):
        return {"t": t, "n": n, "m": m, "h": h}
    win, flat, lose = c(50.0, 600, 0.08, 0.05), c(1.0, 600, 0.002, 0.08), c(-60.0, 2000, -0.03, 0.02)
    assert ar.judge({"3Y": win, "10Y": c(90.0, 2000, 0.05, 0.03)}, rl)[0] == "keep"
    assert ar.judge({"3Y": flat, "10Y": lose}, rl)[0] == "archive"                  # no edge now, none overall
    assert ar.judge({"3Y": win, "10Y": lose}, rl)[0] == "inventor"                  # a new regime, or luck?
    assert ar.judge({"3Y": flat, "10Y": c(80.0, 2000, 0.04, 0.02)}, rl)[0] == "inventor"   # an edge that faded?
    assert ar.judge({"3Y": win, "10Y": c(20.0, 900, 0.02, 0.02)}, rl)[0] == "archive"      # 10Y under +0.03R a trade
    assert ar.judge({"3Y": win, "10Y": c(40.0, 2000, 0.02, 0.02)}, rl)[0] == "keep"         # +30R or more over 10Y: the total is proof enough
    ten = c(90.0, 2000, 0.05, 0.03)
    g = {"years": 11, "years_pos": 7, "best_year": "2022", "best_share": 0.2, "stress_n": 2000, "stress_r": 80.0}
    assert ar.judge({"3Y": win, "10Y": ten}, rl, g)[0] == "keep"
    assert ar.judge({"3Y": win, "10Y": ten}, rl, {**g, "years_pos": 5})[0] == "archive"        # under 6 of 10 years positive
    assert ar.judge({"3Y": win, "10Y": ten}, rl, {**g, "best_share": 0.55})[0] == "archive"    # one year is the profit
    few = c(90.0, 300, 0.30, 0.15)                                                              # the other years pay +0.135R a trade
    assert ar.judge({"3Y": win, "10Y": few}, rl, {**g, "best_share": 0.55, "stress_n": 300})[0] == "keep"
    assert ar.judge({"3Y": win, "10Y": ten}, rl, {**g, "stress_r": 20.0})[0] == "archive"      # 0.01R a trade at 3x slippage
    assert ar.judge({"3Y": win, "10Y": ten}, rl, {**g, "stress_r": -3.0})[0] == "archive"      # costs eat the edge
    assert ar.judge({"3Y": win, "10Y": ten}, rl, {**g, "ho_verdict": "fail", "ho_r": -2.0, "ho_n": 30})[0] == "archive"
    assert ar.judge({"3Y": win, "10Y": ten}, rl, {**g, "ho_verdict": "pass", "ho_r": 4.0, "ho_n": 30})[0] == "keep"
    assert ar.judge({"3Y": c(-30.0, 600, -0.05, 0.03)}, rl)[0] == "archive"         # loses now: no need to wait
    assert ar.judge({"3Y": flat, "10Y": None}, rl)[0] == "wait"                     # 10Y not finished
    assert ar.judge({"1Y": c(-5.0, 150, -0.03, 0.1), "3Y": win, "10Y": c(90.0, 2000, 0.05, 0.03)}, rl)[0] == "keep"
    assert ar.judge({"3Y": c(1.0, 60, 0.0, 0.3), "5Y": flat, "10Y": lose}, rl)[0] == "archive"   # 5Y when 3Y is thin
    assert ar.judge({"3Y": c(1.0, 20, 0.0, 0.3), "5Y": c(1.0, 30, 0.0, 0.3), "10Y": c(2.0, 40, 0.0, 0.2)}, rl)[0] == "inventor"


def test_the_inventor_has_a_deadline_and_live_families_go_to_the_owner(tmp_path):
    root = _repo(tmp_path)                                # bad and good trade on the demo (enabled: true)
    pf = root / "control" / "portfolio.yaml"
    s = ar.suggest(root, today=date(2026, 10, 6))
    assert [f for f, _ in s["owner"]] == ["bad"] and s["strategies"] == []      # live: the owner decides
    assert ar.record_watch(root, s, today=date(2026, 10, 6)) == {"good": "2026-10-06", "slow": "2026-10-06"}
    assert ar.record_watch(root, s, today=date(2026, 10, 9)) == {"good": "2026-10-06", "slow": "2026-10-06"}
    pf.write_text(pf.read_text().replace("good: {enabled: true}", "good: {enabled: false}  # iterating: exits"))
    later = ar.suggest(root, today=date(2026, 10, 13))
    assert [f for f, _ in later["strategies"]] == ["slow"]           # 7 days with the Inventor, no new version
    assert "7 days with the Inventor" in dict(later["strategies"])["slow"]
    assert [f for f, _ in later["watch"]] == ["good"] and "iterating" in dict(later["watch"])["good"]
    assert ar.record_watch(root, later, today=date(2026, 10, 13)) == {"good": "2026-10-06"}   # slow left the list


def test_the_rule_numbers_come_from_evidence_yaml_inside_the_owners_bounds(tmp_path):
    (tmp_path / "control").mkdir()
    (tmp_path / "control" / "evidence.yaml").write_text("archive:\n  working_r: {value: 0.03, min: 0.0, max: 0.05}\n")
    assert ar.rule(tmp_path)["working_r"] == 0.03 and ar.rule(tmp_path)["min_trades"] == 50
    (tmp_path / "control" / "evidence.yaml").write_text("archive:\n  working_r: {value: 0.09, min: 0.0, max: 0.05}\n")
    with pytest.raises(ar.ArchiveError):
        ar.rule(tmp_path)
    assert ar.rule(Path(__file__).resolve().parents[2]) == {"min_trades": 50, "proof_trades": 100, "working_r": 0.02, "inventor_days": 7, "min_r_trade": 0.03, "keep_total_r": 30, "max_year_share": 0.4, "min_years_pos_share": 0.6}


def test_suggest_watches_a_formation_inconclusive_on_the_full_period(tmp_path):
    from tradelab.formations.study import STUDY_V
    root = _repo(tmp_path)
    res = {"study_v": STUDY_V, "events": 900, "why": "inconclusive: excess +0.03 R, q 0.6"}
    (root / "formations" / "f4.yaml").write_text(yaml.safe_dump({"id": "f4", "status": "needs_more_data",
                                                                 "results": res}), encoding="utf-8")
    (root / "formations" / "f5.yaml").write_text(yaml.safe_dump({"id": "f5", "status": "needs_more_data",   # too few
                                                                 "results": {**res, "events": 40}}), encoding="utf-8")
    old = {**res, "study_v": STUDY_V - 1}                                                   # waits for its re-test
    (root / "formations" / "f6.yaml").write_text(yaml.safe_dump({"id": "f6", "status": "needs_more_data",
                                                                 "results": old}), encoding="utf-8")
    assert ar.suggest(root)["watch_formations"] == [("f4", res["why"])]


def test_a_strategy_moves_with_its_reports_and_leaves_the_portfolio(tmp_path):
    root = _repo(tmp_path)
    ar.strategy(root, "bad", "3Y -0.05R ±0.03", today=date(2026, 10, 3))
    assert (root / "strategies" / "archive" / "bad" / "v1.tsf.yaml").exists()
    assert not (root / "strategies" / "bad").exists()
    assert (root / "results" / "families" / "archive" / "bad.md").exists()
    assert (root / "results" / "charts" / "archive" / "bad_equity.svg").exists()
    pf = (root / "control" / "portfolio.yaml").read_text()
    assert "  bad:" not in pf and "good: {enabled: true}" in pf and "# tail" in pf
    assert yaml.safe_load(pf)["archived"] == ["bad"]                  # the Trader closes its positions
    assert "**bad** · 3Y -0.05R" in (root / "strategies" / "archive" / "ARCHIVE.md").read_text(encoding="utf-8")
    ar.restore(root, "strategy", "bad")
    assert (root / "strategies" / "bad" / "v1.tsf.yaml").exists()
    assert "  bad: {enabled: false}" in (root / "control" / "portfolio.yaml").read_text()
    assert yaml.safe_load((root / "control" / "portfolio.yaml").read_text())["archived"] == []


def test_a_formation_moves_with_its_inverse_and_report(tmp_path):
    root = _repo(tmp_path)
    moved = ar.formation(root, "f1", "rejected")
    assert set(moved) == {"formations/f1.yaml", "formations/f1_inverse.yaml", "results/formations/f1.md"}
    assert sorted(p.name for p in (root / "formations").glob("*.yaml")) == ["f2.yaml", "f2_inverse.yaml", "f3.yaml"]
    with pytest.raises(ar.ArchiveError):
        ar.formation(root, "f1", "again")


def test_the_loaders_never_see_the_archive(tmp_path):
    from tradelab.formations.spec import files
    root = _repo(tmp_path)
    ar.formation(root, "f1", "rejected")
    ar.strategy(root, "bad", "x")
    assert all("archive" not in p.parts for p in files(root))
    assert [p.parent.name for p in sorted((root / "strategies").glob("*/v*.tsf.yaml"))] == ["good"]


# ---------------- the Lab archives by itself (archive.auto) ----------------
def _auto_repo(tmp_path):
    root = _repo(tmp_path)
    pf = root / "control" / "portfolio.yaml"
    pf.write_text("families:\n  bad: {enabled: false}\n  good: {enabled: false}\n\narchived: []\n")
    (root / "knowledge").mkdir()
    (root / "knowledge" / "failed.md").write_text("# Failed\n\n## Formations\n- **old** · formation x → rejected\n\n"
                                                  "## Strategies\n- **older** · strategy y → archived\n\n## Filters\n- **f**\n", encoding="utf-8")
    return root


def test_auto_archives_what_the_rule_lists_and_records_it(tmp_path):
    root = _auto_repo(tmp_path)
    (root / "strategies" / "bad" / "v1.tsf.yaml").write_text("meta:\n  name: Bad idea\n  lineage: {origin: lab}\n")
    (root / "formations" / "f1.yaml").write_text("id: f1\nname: First claim\nstatus: rejected\nresults: {events: 900, excess_r: -0.02}\n")
    r = ar.auto(root, today=date(2026, 10, 9))
    assert [n for _, n, _ in r["archived"]] == ["bad", "f1"]
    assert not (root / "strategies" / "bad").exists() and (root / "strategies" / "archive" / "bad").is_dir()
    assert not (root / "formations" / "f1.yaml").exists() and not (root / "formations" / "f1_inverse.yaml").exists()
    assert "archived: [bad]" in (root / "control" / "portfolio.yaml").read_text()
    failed = (root / "knowledge" / "failed.md").read_text(encoding="utf-8").split("## Strategies")
    assert "formation f1 → archived: rejected (its inverse too); 900 events; excess -0.02 R (2026-10-09)" in failed[0]
    assert "strategy bad → archived" in failed[1].split("## Filters")[0] and "Bad idea" in failed[1]
    assert "2026-10-09" in (root / "strategies" / "archive" / "ARCHIVE.md").read_text(encoding="utf-8")
    report = (root / "results" / "ARCHIVE.md").read_text(encoding="utf-8")
    assert "strategy **bad**" in report and "good" in report                    # good: with the Inventor
    assert ar.auto(root, today=date(2026, 10, 9))["archived"] == []              # a second pass changes nothing


def test_auto_logs_a_harvested_draft_in_intake_not_in_failed(tmp_path):
    root = _auto_repo(tmp_path)
    (root / "strategies" / "bad" / "v1.tsf.yaml").write_text(
        "meta:\n  source: topic-a#2\n  author: webharvester\n  lineage: {origin: harvester}\n")
    ar.auto(root, today=date(2026, 10, 9))
    rows = [json.loads(x) for x in (root / "research" / "intake.jsonl").read_text().splitlines()]
    assert rows == [{"name": "bad", "kind": "strategy", "source": "topic-a#2", "date": "2026-10-09", "state": "archived",
                     "why": rows[0]["why"]}] and "none overall" in rows[0]["why"]
    assert "strategy bad" not in (root / "knowledge" / "failed.md").read_text(encoding="utf-8")      # a draft can be coded wrong


def test_auto_leaves_pinned_iterating_and_demo_families(tmp_path):
    root = _auto_repo(tmp_path)
    pf = root / "control" / "portfolio.yaml"
    pf.write_text(pf.read_text().replace("bad: {enabled: false}", "bad: {enabled: false, pin: [v1]}"))
    r = ar.auto(root, today=date(2026, 10, 9))
    assert [k for k, _, _ in r["archived"]] == ["formation"] and (root / "strategies" / "bad").is_dir() and "pinned" in r["left"][0][2]
    pf.write_text(pf.read_text().replace("pin: [v1]}", "}  # iterating: exits").replace("{enabled: false, }", "{enabled: false}"))
    assert [k for k, _, _ in ar.auto(root, today=date(2026, 10, 9))["archived"]] == []
    pf.write_text(pf.read_text().replace("bad: {enabled: false}", "bad: {enabled: true}"))
    r = ar.auto(root, today=date(2026, 10, 9))
    assert (root / "strategies" / "bad").is_dir() and [n for n, _ in r["s"]["owner"]] == ["bad"]
    assert "trading on the demo" in (root / "results" / "ARCHIVE.md").read_text(encoding="utf-8")


def test_auto_lists_what_looks_broken_instead_of_archiving_it(tmp_path):
    root = _auto_repo(tmp_path)
    (root / "strategies" / "narrow").mkdir()
    bf = root / "results" / "BACKFILL.md"
    bf.write_text(bf.read_text(encoding="utf-8").replace("| gone@v1", "| narrow@v1 | +0.0R 0tr (+0.00R/tr ±0.00) | -1.0R 40tr (-0.02R/tr ±0.20) "
                                          "| -2.0R 45tr (-0.03R/tr ±0.2) | -9.0R 40tr (-0.11R/tr ±0.2) |\n| gone@v1"), encoding="utf-8")
    (root / "formations" / "f1.yaml").write_text("id: f1\nstatus: rejected\nresults: {events: 0}\n")
    (root / "formations" / "f2.yaml").write_text(
        "id: f2\nstatus: rejected\nresults: {events: 500, excess_r: 0.30, backtest: {trades: 400, e_r: -0.30, cost_atr: 0.1}}\n")
    (root / "formations" / "f2_inverse.yaml").write_text("id: f2_inverse\nstatus: rejected\n")
    r = ar.auto(root, today=date(2026, 10, 9))
    assert [n for _, n, _ in r["archived"]] == ["bad"]                          # narrow: 40 trades, never judged a loser
    assert dict(r["broken"]["strategies"])["narrow"].endswith("untestable, the rules are too narrow")
    assert {n for n, _ in r["broken"]["formations"]} == {"f1", "f2"}
    assert (root / "formations" / "f1.yaml").exists() and (root / "formations" / "f2.yaml").exists()
    assert "zero events" in (root / "results" / "ARCHIVE.md").read_text(encoding="utf-8")
