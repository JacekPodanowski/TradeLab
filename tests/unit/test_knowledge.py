"""`tradelab knowledge check` (src/tradelab/knowledge.py): every rule names its test and sits where it says."""
from tradelab.knowledge import check

RULE = "### {id} · {title}\n**Rule:** x\n{tested}\n**Use:** y\n\n"


def _repo(tmp_path, topic: str, proven: str = ""):
    (tmp_path / "knowledge").mkdir()
    (tmp_path / "knowledge" / "gold.md").write_text("# Gold\n\n" + topic, encoding="utf-8")
    (tmp_path / "knowledge" / "compendium.md").write_text(f"# C\n\n## Proven\n\n{proven}\n## Under test\n", encoding="utf-8")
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
