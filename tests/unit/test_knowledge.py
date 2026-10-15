"""`tradelab knowledge check` (src/tradelab/knowledge.py): every rule names its test and sits where it says."""
from tradelab.knowledge import check

RULE = "### {id} · {title}\n**Rule:** x\n{tested}\n**Use:** y\n\n"


def _repo(tmp_path, topic: str, proven: str = ""):
    (tmp_path / "knowledge").mkdir()
    (tmp_path / "knowledge" / "gold.md").write_text("# Gold\n\n" + topic, encoding="utf-8")
    (tmp_path / "knowledge" / "worked.md").write_text(f"# C\n\n## Proven\n\n{proven}\n## Under test\n", encoding="utf-8")
    (tmp_path / "formations" / "archive").mkdir(parents=True)
    (tmp_path / "formations" / "conf.yaml").write_text("status: confirmed\n")
    (tmp_path / "formations" / "open.yaml").write_text("status: needs_more_data\n")
    (tmp_path / "formations" / "rej.yaml").write_text("status: rejected\n")
    (tmp_path / "formations" / "archive" / "old.yaml").write_text("status: rejected\n")
    (tmp_path / "strategies" / "orb").mkdir(parents=True)
    (tmp_path / "strategies" / "archive" / "gone").mkdir(parents=True)
    return tmp_path


def r(i, tested):
    return RULE.format(id=f"K-gold-00{i}", title=f"rule {i}", tested=tested)


def test_each_rule_lands_in_the_right_bucket(tmp_path):
    root = _repo(tmp_path, "".join([
        r(1, "**Tested by:** formation conf (confirmed)"),
        r(2, "**Tested by:** formation open (needs_more_data)"),
        r(3, "**Tested by:** formation rej, formation old"),
        r(4, "**Tested by:** strategy gone"),
        r(5, "**Tested by:** nothing yet: test being built (PLAN.md)"),
        r(6, "**Evidence:** paper"),
        r(7, "**Tested by:** formation nope"),
    ]), proven=r(8, "**Tested by:** strategy orb") + r(9, "**Tested by:** strategy gone"))
    out = check(root)
    assert [x.split(" ·")[0] for x in out["prove"]] == ["K-gold-001"]
    assert [x.split(" ·")[0] for x in out["fail"]] == ["K-gold-003", "K-gold-004"]
    assert [x.split(" ·")[0] for x in out["build"]] == ["K-gold-005"]
    assert [x.split(":")[0].split(" ·")[0] for x in out["missing"]] == ["K-gold-006", "K-gold-007"]
    assert [x.split(" ·")[0] for x in out["stale"]] == ["K-gold-009"]
    assert out["test"] == ["K-gold-002 · rule 2 · formation open (needs_more_data) (gold.md)"]   # listed, never kept by hand


def test_a_negative_rule_is_proven_by_its_failed_test(tmp_path):
    neg = "**Kind:** negative\n**Tested by:** strategy gone"
    root = _repo(tmp_path, r(1, neg), proven=r(2, neg))
    out = check(root)
    assert [x.split(" ·")[0] for x in out["prove"]] == ["K-gold-001"]           # "no edge", and the test lost
    assert out["fail"] == [] and out["stale"] == []


def test_a_tool_fact_is_tested_by_a_unit_test_or_an_audit_item(tmp_path):
    root = _repo(tmp_path, "".join([
        r(1, "**Tested by:** test test_fills_never_on_the_signal_close"),
        r(2, "**Tested by:** audit A-25, audit A-01"),
        r(3, "**Tested by:** test test_nobody_wrote"),
    ]))
    (root / "tests").mkdir()
    (root / "tests" / "test_x.py").write_text("def test_fills_never_on_the_signal_close():\n    pass\n")
    (root / "research").mkdir()
    (root / "research" / "TOOLS_AUDIT.md").write_text(
        "| A-25 | costs | x | y | z | high | open |\n\n## History\n- 2026-09-30 · A-01 · done (x) · fills\n", encoding="utf-8")
    out = check(root)
    assert out["test"] == ["K-gold-001 · rule 1 · test test_fills_never_on_the_signal_close (applied) (gold.md)",
                           "K-gold-002 · rule 2 · audit A-25 (open), audit A-01 (done) (gold.md)"]
    assert [x.split(":")[0].split(" ·")[0] for x in out["missing"]] == ["K-gold-003"]
    assert not out["prove"] and not out["fail"]                 # tool facts never prove or fail a market rule


def test_a_tests_answer_is_written_into_every_rule_that_names_it(tmp_path):
    from tradelab.knowledge import record_result
    root = _repo(tmp_path, "".join([
        r(1, "**Tested by:** formation open (needs_more_data)"),
        r(2, "**Tested by:** strategy orb; as a filter: control/jobs/levels-trend-filters-*.yaml"),
        r(3, "**Tested by:** job placebo-orb"),
    ]))
    (root / "control" / "jobs").mkdir(parents=True)
    (root / "control" / "jobs" / "placebo-orb.yaml").write_text("job: placebo\n")
    assert "K-gold-003 · rule 3 · job placebo-orb (waiting)" in " ".join(check(root)["test"])   # a job is a test
    assert record_result(root, "job", "levels-trend-filters-orb", "+trend_h4 1Y: +0.050R/tr", link="results/jobs/x.md",
                         day="2026-10-06") == ["K-gold-002 · rule 2"]
    assert record_result(root, "formation", "open", "rejected: no edge", day="2026-10-06") == ["K-gold-001 · rule 1"]
    record_result(root, "formation", "open", "needs_more_data: 80 events", day="2026-10-07")     # replaces its line
    text = (root / "knowledge" / "gold.md").read_text(encoding="utf-8")
    assert text.count("**Result (formation open,") == 1 and "**Result (formation open, 2026-10-07):** needs_more_data" in text
    assert ("control/jobs/levels-trend-filters-*.yaml\n**Result (job levels-trend-filters-orb, 2026-10-06):** "
            "+trend_h4 1Y: +0.050R/tr → results/jobs/x.md\n**Use:** y") in text
    assert record_result(root, "job", "nobody-names-it", "x") == []


def test_every_named_test_gets_its_current_answer(tmp_path):
    from tradelab.knowledge import named_tests, sync_results
    root = _repo(tmp_path, "".join([
        r(1, "**Tested by:** formation conf"),
        r(2, "**Tested by:** strategy orb"),
        r(3, "**Tested by:** formation open; control/jobs/pl-*.yaml"),
    ]))
    (root / "formations" / "conf.yaml").write_text(
        "status: confirmed\nresults: {tested: 2026-10-05, why: 'edge +0.30 R, +0.12R/trade after costs'}\n")
    (root / "results" / "jobs").mkdir(parents=True)
    (root / "results" / "jobs" / "pl-orb.md").write_text("# JOB pl-orb | placebo\n")
    assert named_tests(root) == {("formation", "conf"), ("strategy", "orb"), ("formation", "open"), ("job", "pl-orb")}
    done = sync_results(root, tmp_path / "data")
    text = (root / "knowledge" / "gold.md").read_text(encoding="utf-8")
    assert "**Result (formation conf, 2026-10-05):** confirmed: edge +0.30 R" in text and done == ["formation conf"]
    assert "formation open" not in text.split("**Tested by:** formation open")[1].split("###")[0].replace(
        "**Tested by:** formation open", "")                   # no verdict yet: nothing written
    assert sync_results(root, tmp_path / "data") == []          # nothing new: no file changes


def test_an_archived_inconclusive_formation_is_not_a_rejection(tmp_path):
    root = _repo(tmp_path, "".join([
        r(1, "**Tested by:** formation inc (needs_more_data)"),
        r(2, "**Tested by:** formation old (rejected)"),
    ]))
    (root / "formations" / "archive" / "inc.yaml").write_text("status: needs_more_data\n")
    out = check(root)
    assert any("K-gold-001" in x for x in out["test"])
    assert not any("K-gold-001" in x for x in out["fail"])
    assert any("K-gold-002" in x for x in out["fail"])
