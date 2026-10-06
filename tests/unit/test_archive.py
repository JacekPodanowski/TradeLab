"""The archive (src/tradelab/archive.py): failed strategies / formations and their reports leave the live folders."""
from datetime import date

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
        "| bad@v1 | -1.0R 50tr (-0.02R/tr ±0.20) n<100 | -10.0R 500tr (-0.05R/tr ±0.03) | -2.0R 900tr (-0.00R/tr ±0.02) | |\n"
        "| good@v1 | +5.0R 120tr (+0.04R/tr ±0.10) | +1.0R 500tr (+0.00R/tr ±0.03) | +9.0R 900tr (+0.01R/tr ±0.02) "
        "| -50.0R 2000tr (-0.03R/tr ±0.02) |\n"
        "| gone@v1 | x | -10.0R 500tr (-0.05R/tr ±0.03) | -9.0R 900tr (-0.01R/tr ±0.02) | |\n"
        "| slow@v1 | -0.2R 106tr (-0.00R/tr ±0.26) | +1.0R 500tr (+0.00R/tr ±0.03) | 3/14 running "
        "| -5.0R 2000tr (-0.00R/tr ±0.02) |\n"
        "| slow@v2 | +3.0R 110tr (+0.03R/tr ±0.20) | -1.0R 500tr (-0.00R/tr ±0.03) | | -2.0R 1900tr (-0.00R/tr ±0.02) |\n"
        "\n## Costs\n| good@v1 | x | -99.0R 999tr (-0.50R/tr ±0.01) | -1.0R 999tr (-0.50R/tr ±0.01) | |\n", encoding="utf-8")
    return tmp_path


def test_suggest_follows_the_rules(tmp_path):
    s = ar.suggest(_repo(tmp_path))
    assert [f for f, _ in s["strategies"]] == ["bad", "slow"]   # 2+ losing periods (1Y n<100 doesn't count),
    assert "lost money in 2 periods" in dict(s["strategies"])["bad"]  # every version of slow; gone has no folder
    assert [f for f, _ in s["formations"]] == ["f1"]       # the inverse of f2 is still open
    assert [(f, w.split(":")[0]) for f, w in s["watch"]] == [("good", "10Y -50.0R (-0.03R/tr ±0.02) on 2000 trades")]
    assert s["watch_formations"] == []                    # f3 has no verdict from the current study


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
