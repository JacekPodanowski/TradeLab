"""research/sources.py: each family credited to its first version's source, counted by its best version."""
from pathlib import Path

from tradelab.research import sources

HEAD = "variant,symbol,tf,period,start,end,n,e,sd,ci_lo,ci_hi\n"


def _strategy(root: Path, fam: str, v: int, author: str, origin: str = "lab", archived: bool = False) -> None:
    folder = root / "strategies" / ("archive" if archived else "") / fam
    folder.mkdir(parents=True, exist_ok=True)
    (folder / f"v{v}.tsf.yaml").write_text(
        f"meta:\n  id: {fam}\n  version: {v}\n  author: {author}\n  lineage: {{origin: {origin}}}\n", encoding="utf-8")


def _rows(root: Path, *rows: str) -> None:
    (root / "results" / "data").mkdir(parents=True, exist_ok=True)
    (root / "results" / "data" / "backtests.csv").write_text(HEAD + "".join(r + "\n" for r in rows), encoding="utf-8")


def _row(variant: str, period: str, n: int, e: float, lo: float) -> str:
    return f"{variant},ALL,ALL,{period},2016-04-01,2026-04-01,{n},{e},1.0,{lo},{e + (e - lo)}"


def test_a_family_is_credited_to_its_first_version_and_counted_by_its_best(tmp_path):
    _strategy(tmp_path, "gold_trend", 1, "webharvester", origin="harvester")
    _strategy(tmp_path, "gold_trend", 2, "inventor")           # a later version by the Inventor
    _rows(tmp_path, _row("gold_trend@v1", "10Y", 300, -0.02, -0.08),
          _row("gold_trend@v2", "10Y", 280, 0.12, 0.03), _row("gold_trend@v2", "3Y", 120, 0.10, 0.01))
    fam = sources.families(tmp_path)["gold_trend"]
    assert fam["source"] == "free agents (harvested)" and fam["best"]["version"] == 2
    t = sources.table(sources.families(tmp_path))["free agents (harvested)"]
    assert (t["families"], t["versions"], t["10Y interval > 0"], t["3Y and 10Y interval > 0"]) == (1, 2, 1, 1)


def test_a_version_under_100_trades_never_beats_one_that_reached_them(tmp_path):
    _strategy(tmp_path, "orb", 1, "jacek")
    _strategy(tmp_path, "orb", 2, "jacek")
    _rows(tmp_path, _row("orb@v1", "10Y", 150, 0.05, -0.01), _row("orb@v2", "10Y", 40, 0.90, 0.20))
    t = sources.table(sources.families(tmp_path))["owner's sessions"]
    assert sources.families(tmp_path)["orb"]["best"]["version"] == 1
    assert (t["10Y ≥ 100 trades"], t["10Y > 0"], t["10Y interval > 0"]) == (1, 1, 0)


def test_archived_and_demo_families_are_counted_and_a_family_without_rows_still_counts(tmp_path):
    _strategy(tmp_path, "dead", 1, "inventor", archived=True)
    _strategy(tmp_path, "live", 1, "inventor")
    _strategy(tmp_path, "new", 1, "inventor")                   # no backfill yet
    (tmp_path / "control").mkdir()
    (tmp_path / "control" / "portfolio.yaml").write_text(
        "families:\n  live: {enabled: true}\n  new: {enabled: false}\n", encoding="utf-8")
    _rows(tmp_path, _row("live@v1", "10Y", 500, 0.08, 0.02))
    t = sources.table(sources.families(tmp_path))["Inventor"]
    assert (t["families"], t["archived"], t["on the demo"], t["10Y ≥ 100 trades"]) == (3, 1, 1, 1)


def test_the_report_names_the_families_whose_10y_interval_is_above_zero(tmp_path):
    _strategy(tmp_path, "keeper", 1, "manager")
    _rows(tmp_path, _row("keeper@v1", "10Y", 400, 0.10, 0.04))
    text = sources.report(tmp_path)
    assert "| Executor | 1 | 1 | 0 | 1 | 1 | 1 | 0 | 0 |" in text
    assert "- Executor: keeper@v1" in text
