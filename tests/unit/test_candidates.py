"""Candidates (src/tradelab/research/candidates.py): a version profitable in every backfill period gets its placebo
and cost-stress jobs at once."""
from pathlib import Path

import pytest
import yaml

from tradelab.research import candidates as cd
from tradelab.research import jobs

ROOT = Path(__file__).resolve().parents[2]


def _repo(tmp_path):
    for d in ("results", "control/jobs", "config", "strategies"):
        (tmp_path / d).mkdir(parents=True)
    (tmp_path / "config" / "costs.yaml").write_text((ROOT / "config" / "costs.yaml").read_text(encoding="utf-8"),
                                                    encoding="utf-8")
    (tmp_path / "control" / "symbols.yaml").write_text((ROOT / "control" / "symbols.yaml").read_text(encoding="utf-8"),
                                                       encoding="utf-8")
    for fam in ("good", "thin", "late", "mixed"):
        (tmp_path / "strategies" / fam).mkdir()
        (tmp_path / "strategies" / fam / "v1.tsf.yaml").write_text(
            "market: {symbols: [XAUUSD, BTCUSD], timeframes: [H1]}\n", encoding="utf-8")
    (tmp_path / "results" / "BACKFILL.md").write_text(
        "| strategy | 1Y | 3Y | 5Y | 10Y |\n|---|---|---|---|---|\n"
        "| good@v1 | +1.0R 40tr (+0.02R/tr ±0.3) n<100 | +9.0R 300tr (+0.03R/tr ±0.1) | +12.0R 500tr (+0.02R/tr ±0.1) "
        "| +20.0R 900tr (+0.02R/tr ±0.05) |\n"
        "| thin@v1 | +1.0R 40tr (+0.02R/tr ±0.3) | +2.0R 60tr (+0.03R/tr ±0.3) n<100 | +3.0R 120tr (+0.02R/tr ±0.2) "
        "| +4.0R 300tr (+0.01R/tr ±0.1) |\n"
        "| late@v1 | +1.0R 140tr (+0.01R/tr ±0.1) | +9.0R 300tr (+0.03R/tr ±0.1) | +12.0R 500tr (+0.02R/tr ±0.1) "
        "| 4/14 running |\n"
        "| mixed@v1 | +1.0R 140tr (+0.01R/tr ±0.1) | +9.0R 300tr (+0.03R/tr ±0.1) | +12.0R 500tr (+0.02R/tr ±0.1) "
        "| -3.0R 900tr (-0.00R/tr ±0.05) |\n"
        "| gone@v1 | +1.0R 140tr (+0.01R/tr ±0.1) | +9.0R 300tr (+0.03R/tr ±0.1) | +12.0R 500tr (+0.02R/tr ±0.1) "
        "| +3.0R 900tr (+0.00R/tr ±0.05) |\n"
        "\n## Costs\n| thin@v1 | +1.0R 140tr (+0.01R/tr ±0.1) | +9.0R 300tr (+0.03R/tr ±0.1) | +1.0R 140tr (+0.01R/tr ±0.1) "
        "| +1.0R 140tr (+0.01R/tr ±0.1) |\n", encoding="utf-8")
    return tmp_path


def test_a_candidate_is_profitable_in_every_finished_period_with_enough_trades(tmp_path):
    # thin: 3Y under 100 trades; late: 10Y not finished; mixed: 10Y lost; gone: no strategy file; the costs table
    # below is never read
    assert cd.candidates(_repo(tmp_path)) == ["good@v1"]


def test_it_gets_a_placebo_and_a_stress_job_once_and_they_parse(tmp_path):
    root = _repo(tmp_path)
    assert cd.write_jobs(root) == ["auto-placebo-good-v1", "auto-stress-good-v1"]
    stress = yaml.safe_load((root / "control" / "jobs" / "auto-stress-good-v1.yaml").read_text(encoding="utf-8"))
    costs = yaml.safe_load((root / "config" / "costs.yaml").read_text(encoding="utf-8"))["symbols"]
    assert stress["costs"]["XAUUSD"]["slippage"] == pytest.approx(costs["XAUUSD"]["slippage"] * cd.STRESS_X)
    assert stress["periods"] == ["5Y", "10Y"]
    assert cd.write_jobs(root) == []                                   # written once, never rewritten
    assert jobs.job_files(root)[0].name == "auto-placebo-good-v1.yaml"


def test_a_version_an_agent_already_tests_gets_no_second_job(tmp_path):
    root = _repo(tmp_path)
    (root / "control" / "jobs" / "placebo-good.yaml").write_text(
        "job: placebo\nstrategies: [good@v1]\n", encoding="utf-8")
    (root / "control" / "jobs" / "plain-good.yaml").write_text(                    # no costs: not a stress test
        "job: backtest\nstrategies: [good@v1]\n", encoding="utf-8")
    assert cd.write_jobs(root) == ["auto-stress-good-v1"]
