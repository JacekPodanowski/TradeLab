"""Candidates (src/tradelab/research/candidates.py): a version profitable in every backfill period gets its placebo
and cost-stress jobs at once."""
from datetime import date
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
    assert cd.write_jobs(root) == ["auto-placebo-good-v1", "auto-stress-good-v1", "auto-regime-good-v1"]
    stress = yaml.safe_load((root / "control" / "jobs" / "auto-stress-good-v1.yaml").read_text(encoding="utf-8"))
    costs = yaml.safe_load((root / "config" / "costs.yaml").read_text(encoding="utf-8"))["symbols"]
    assert stress["costs"]["XAUUSD"]["slippage"] == pytest.approx(costs["XAUUSD"]["slippage"] * cd.STRESS_X)
    assert stress["periods"] == ["5Y", "10Y"]
    assert cd.write_jobs(root) == []                                   # written once, never rewritten
    assert jobs.job_files(root)[0].name == "auto-placebo-good-v1.yaml"


def test_a_version_on_the_small_sample_route_gets_the_same_jobs(tmp_path, monkeypatch):
    from tradelab.research import waiting
    root = _repo(tmp_path)
    monkeypatch.setattr(waiting, "small_passers", lambda r: ["thin@v1", "good@v1"])
    written = cd.write_jobs(root)
    assert {"auto-placebo-thin-v1", "auto-stress-thin-v1", "auto-placebo-good-v1"} <= set(written)
    assert written.count("auto-placebo-good-v1") == 1


def test_a_version_an_agent_already_tests_gets_no_second_job(tmp_path):
    root = _repo(tmp_path)
    (root / "control" / "jobs" / "placebo-good.yaml").write_text(
        "job: placebo\nstrategies: [good@v1]\n", encoding="utf-8")
    (root / "control" / "jobs" / "plain-good.yaml").write_text(                    # no costs: not a stress test
        "job: backtest\nstrategies: [good@v1]\n", encoding="utf-8")
    assert cd.write_jobs(root) == ["auto-stress-good-v1", "auto-regime-good-v1"]


def test_the_regime_split_parses_and_skips_a_pruned_version_or_one_already_split(tmp_path):
    root = _repo(tmp_path)
    (root / "strategies" / "good" / "v1.tsf.yaml").write_text(
        (ROOT / "strategies" / "supertrend_ema200_trend" / "v9.tsf.yaml").read_text(encoding="utf-8"), encoding="utf-8")
    assert "auto-regime-good-v1" in cd.write_jobs(root)
    doc = yaml.safe_load((root / "control" / "jobs" / "auto-regime-good-v1.yaml").read_text(encoding="utf-8"))
    assert doc["job"] == "filter" and set(doc["filters"]) == set(cd.REGIME_FILTERS) and doc["periods"] == ["5Y", "10Y"]
    assert len(jobs.parse(root, root / "control" / "jobs" / "auto-regime-good-v1.yaml").runs) <= cd.MAX_RUNS
    assert doc["filters"]["d1_mom12_with"] == {"long": "rg_mom_d > 0", "short": "rg_mom_d < 0"}   # the side of the year
    root2 = _repo(tmp_path / "b")
    (root2 / "control" / "portfolio.yaml").write_text("families:\n  good: {enabled: false, prune: [v1]}\n",
                                                      encoding="utf-8")
    assert "auto-regime-good-v1" not in cd.write_jobs(root2)
    root3 = _repo(tmp_path / "c")
    (root3 / "control" / "jobs" / "mine.yaml").write_text(
        "job: filter\nstrategies: [good@v1]\nfilters: {vol_calm: 'atr < 1'}\n", encoding="utf-8")
    assert "auto-regime-good-v1" not in cd.write_jobs(root3)


def test_the_regime_split_parses_for_a_version_with_its_own_mom_d_and_sma_d(tmp_path):
    root = _repo(tmp_path)                       # keltner_d1_trend v4 has mom_d, golden_master v10 sma_d: was refused
    src = (ROOT / "strategies" / "keltner_breakout" / "v9.tsf.yaml").read_text(encoding="utf-8")
    src = src.replace("  atr:\n    fn: atr\n    length: 14\n", "  atr:\n    fn: atr\n    length: 14\n  sma_d:\n    fn: sma\n    length: 200\n    tf: D1\n")
    assert "sma_d:" in src and "mom_d:" in src
    (root / "strategies" / "good" / "v1.tsf.yaml").write_text(src, encoding="utf-8")
    assert "auto-regime-good-v1" in cd.write_jobs(root)
    assert jobs.parse(root, root / "control" / "jobs" / "auto-regime-good-v1.yaml").runs


def test_the_regime_split_takes_the_pinned_or_newest_candidate_of_a_family(tmp_path):
    (tmp_path / "control").mkdir()
    (tmp_path / "control" / "portfolio.yaml").write_text(
        "families:\n  a: {enabled: true, pin: [v2]}\n  b: {enabled: false, prune: [v3]}\n", encoding="utf-8")
    assert cd._regime_versions(tmp_path, ["a@v1", "a@v2", "a@v3", "b@v1", "b@v2", "b@v3"]) == {"a@v2", "b@v2"}


def test_a_regime_split_too_big_for_one_job_keeps_10y_or_is_skipped():
    two = {"market": {"timeframes": ["H1", "H4"]}}
    assert cd._regime_job("x@v1", two, ["A"] * 10)["periods"] == ["10Y"]          # 20 tracks x 9 x 2 > 200
    assert cd._regime_job("x@v1", two, ["A"] * 20) is None                        # 40 tracks x 9 > 200


# ---------------- the Lab switches to a better version by itself (switch_better) ----------------
def _cellp(t, n, m, h=0.05):
    return f"{t:+.1f}R {n}tr ({m:+.2f}R/tr ±{h})"


def _switch_repo(tmp_path, v2_means=(0.12, 0.10, 0.09), v2_10y_total=130.0, placebo=(0.01, 0.002), stress=(40.0, 30.0),
                 jobs=True, portfolio="  fam: {enabled: true, pin: [v1]}\n", worked_pin=False, objective="total"):
    root = tmp_path
    for d in ("results/jobs", "control", "knowledge"):
        (root / d).mkdir(parents=True)
    (root / "control" / "evolution.yaml").write_text(f"objective: {objective}\n", encoding="utf-8")
    for v, changes in ((1, "[]"), (2, "[{path: filters.h4, from: none, to: st.dir@H4 == 1}]")):
        (root / "strategies" / "fam").mkdir(parents=True, exist_ok=True)
        (root / "strategies" / "fam" / f"v{v}.tsf.yaml").write_text(
            f"meta:\n  lineage: {{parent: null, origin: inventor, changes: {changes}}}\n", encoding="utf-8")
    m1, m2 = (0.08, 0.07, 0.06), v2_means
    row = lambda v, ms, t10: (f"| fam@v{v} | {_cellp(2, 120, 0.02)} | {_cellp(ms[0] * 300, 300, ms[0])} | "      # noqa: E731
                              f"{_cellp(ms[1] * 500, 500, ms[1])} | {_cellp(t10, 1000, t10 / 1000)} |")
    (root / "results" / "BACKFILL.md").write_text(
        "| strategy | 1Y | 3Y | 5Y | 10Y |\n|---|---|---|---|---|\n" + row(1, m1, 60.0) + "\n" + row(2, m2, v2_10y_total) + "\n",
        encoding="utf-8")
    (root / "control" / "portfolio.yaml").write_text("families:\n" + portfolio + "\narchived: []\n", encoding="utf-8")
    (root / "knowledge" / "worked.md").write_text(
        "# The compendium\n\n## Improvements that worked\n\nIntro.\n\n"
        + ("#### fam v1 over v0 · 2026-09-01\n- **Why it worked:** a reason\n\n" if worked_pin else "")
        + "## Proven\n\n### K-x-001 · a rule\n", encoding="utf-8")
    if jobs:
        (root / "results" / "jobs" / "auto-placebo-fam-v2.md").write_text(
            "## Placebo\n| strategy | period | signals paired | real | flipped | median | 95% | p | verdict |\n|---|---|---|---|---|---|---|---|---|\n"
            f"| fam@v2 | 5Y | 858 (2 + 0 unpaired) | +0.157 | -0.099 | +0.025 | +0.123 | {placebo[0]:.3f} | beats the placebo |\n"
            f"| fam@v2 | 10Y | 1672 (4 + 1 unpaired) | +0.157 | -0.175 | -0.008 | +0.058 | {placebo[1]:.3f} | beats the placebo |\n",
            encoding="utf-8")
        (root / "results" / "jobs" / "auto-stress-fam-v2.md").write_text(
            "## By strategy and period (tracks pooled)\n| strategy | variant | period | N | R | mean R/tr ±90% | note |\n|---|---|---|---|---|---|---|\n"
            f"| fam@v2 | base | 5Y | 860 | {stress[0]:+.1f} | +0.105 ±0.120 | screen ✓ |\n"
            f"| fam@v2 | base | 10Y | 1676 | {stress[1]:+.1f} | +0.065 ±0.087 | screen ✓ |\n\n## Runs\n", encoding="utf-8")
    return root


def _portfolio_entry(root):
    return yaml.safe_load((root / "control" / "portfolio.yaml").read_text(encoding="utf-8"))["families"]["fam"]


def test_a_better_version_replaces_the_older_one_with_a_draft_worked_entry(tmp_path):
    root = _switch_repo(tmp_path, worked_pin=True)                    # v1 was pinned by the rule earlier
    r = cd.switch_better(root, today=date(2026, 10, 9))
    assert r["switched"] == [("fam", 2, [1])]
    assert _portfolio_entry(root) == {"enabled": True, "pin": ["v2"], "prune": ["v1"]}
    assert "v2 replaces v1 (the Lab, by the total rule, 2026-10-09)" in (root / "control" / "portfolio.yaml").read_text(encoding="utf-8")
    comp = (root / "knowledge" / "worked.md").read_text(encoding="utf-8")
    assert comp.index("#### fam v2 over v1 · 2026-10-09") < comp.index("#### fam v1 over v0") < comp.index("## Proven")
    assert "filters.h4: none → st.dir@H4 == 1" in comp and "3Y +0.08 ±0.05 → +0.12 ±0.05" in comp and "Placebo p 0.010 (5Y) / 0.002 (10Y)" in comp
    assert "**Why it worked:** TODO (Executor)" in comp
    assert cd.switch_better(root)["switched"] == []                       # v1 is pruned: nothing left to switch
    from tradelab.knowledge import check
    assert check(root)["why"] == ["fam v2 over v1 · 2026-10-09"]


def test_a_pin_chosen_by_the_owner_is_not_switched_away_from(tmp_path):
    root = _switch_repo(tmp_path)                                         # v1 pinned, and no rule entry: by hand
    r = cd.switch_better(root, today=date(2026, 10, 9))
    assert r["switched"] == [] and "pinned by the owner" in r["waiting"][0][2]
    assert _portfolio_entry(root) == {"enabled": True, "pin": ["v1"]}


def test_a_version_must_beat_every_older_one_not_only_the_weakest(tmp_path):
    """The biggest total trades (owner, 2026-10-11): v3 beats v2 but not v1, the champion, so nothing switches."""
    for d, v3, switched in (("lose", (0.07, 0.06, 50.0), []), ("win", (0.10, 0.09, 90.0), [("fam", 3, [2, 1])])):
        root = _switch_repo(tmp_path / d, v2_means=(0.05, 0.04, 0.03), v2_10y_total=30.0, worked_pin=True)
        (root / "strategies" / "fam" / "v3.tsf.yaml").write_text(
            (root / "strategies" / "fam" / "v2.tsf.yaml").read_text(encoding="utf-8"), encoding="utf-8")
        for kind in ("placebo", "stress"):
            src = (root / "results" / "jobs" / f"auto-{kind}-fam-v2.md").read_text(encoding="utf-8")
            (root / "results" / "jobs" / f"auto-{kind}-fam-v3.md").write_text(src.replace("fam@v2", "fam@v3"), encoding="utf-8")
        bf = root / "results" / "BACKFILL.md"
        bf.write_text(bf.read_text(encoding="utf-8") + f"| fam@v3 | {_cellp(2, 120, 0.02)} | {_cellp(v3[0] * 300, 300, v3[0])} | "
                      f"{_cellp(v3[1] * 500, 500, v3[1])} | {_cellp(v3[2], 1000, v3[2] / 1000)} |\n", encoding="utf-8")
        assert cd.switch_better(root, today=date(2026, 10, 11))["switched"] == switched


def test_nothing_switches_unless_every_part_of_the_rule_is_met(tmp_path):
    free = "  fam: {enabled: true}\n"
    for i, (kw, why) in enumerate([({"jobs": False}, "have not answered"), ({"placebo": (0.20, 0.002)}, "failed"),
                    ({"stress": (40.0, -3.0)}, "failed")]):
        r = cd.switch_better(_switch_repo(tmp_path / f"c{i}", portfolio=free, **kw))
        assert r["switched"] == [] and why in r["waiting"][0][2]
    base = _switch_repo(tmp_path / "a", portfolio=free, v2_means=(0.12, 0.05, 0.09))        # 5Y mean lower
    assert cd.switch_better(base) == {"switched": [], "waiting": []}
    base = _switch_repo(tmp_path / "b", portfolio=free, v2_10y_total=50.0)                 # 10Y total lower
    assert cd.switch_better(base) == {"switched": [], "waiting": []}
    assert _portfolio_entry(base) == {"enabled": True}


def _score_cells(data, ver, daily):
    """Backfill cells of fam@v<ver> on one track for 3Y / 5Y / 10Y: one trade a weekday, R = daily(i)."""
    import json
    from tradelab.backtest.engine import COSTS_V
    from tradelab.evolver import score as S
    d = data / "research" / "backfill" / "fam" / f"v{ver}"
    d.mkdir(parents=True, exist_ok=True)
    for period, days in (("3Y", 300), ("5Y", 500), ("10Y", 1000)):
        ds = [x for x in range(S.day_of("2016-01-04"), S.day_of("2016-01-04") + 2 * days) if S.to_date(x).weekday() < 5][:days]
        log = [[f"{S.to_date(x)}T10:00:00+00:00", f"{S.to_date(x)}T12:00:00+00:00", "long", daily(i), "TP"]
               for i, x in enumerate(ds)]
        (d / f"XAUUSD_H1_{period}.json").write_text(json.dumps({
            "r": sum(t[3] for t in log), "trades": len(log), "cost_r": 0.02, "costs_v": COSTS_V, "days": ds,
            "trade_fields": ["open", "exit", "side", "r", "exit_reason"], "trade_log": log}), encoding="utf-8")


def test_the_score_rule_switches_to_a_cleaner_version_with_a_lower_total(tmp_path):
    """T-120 (owner 2026-10-12): a quality filter (fewer losing days, a lower total) wins on profit at equal swing."""
    root = _switch_repo(tmp_path / "repo", portfolio="  fam: {enabled: true}\n", objective="score", v2_10y_total=40.0,
                        v2_means=(0.05, 0.05, 0.04))                        # lower totals than v1 in BACKFILL.md too
    data = tmp_path / "data"
    _score_cells(data, 1, lambda i: 1.0 if i % 2 == 0 else -0.8)          # +0.1R a day, a big swing
    _score_cells(data, 2, lambda i: 0.2 if i % 2 == 0 else (-0.2 if i % 10 == 1 else 0.0))   # +0.08R a day, calm
    ok, why, num = cd.better_score(data, "fam", 2, 1)
    assert ok and num["total_10Y"] < num["total_old_10Y"] and num["score_10Y"] > num["score_old_10Y"], why
    r = cd.switch_better(root, today=date(2026, 10, 12), data=data)
    assert r["switched"] == [("fam", 2, [1])]
    assert "by the score rule" in (root / "control" / "portfolio.yaml").read_text(encoding="utf-8")
    assert "**The rule's numbers (swing score, T-120):** 3Y score" in (root / "knowledge" / "worked.md").read_text(encoding="utf-8")
    assert cd.better(cd.backfill_cells(root)[("fam", 2)], cd.backfill_cells(root)[("fam", 1)], 100)[0] is False   # the old rule: no


def test_the_score_rule_stops_a_thin_edge_and_a_lucky_gain(tmp_path):
    import random
    data, rng = tmp_path / "data", random.Random(5)
    base = [rng.gauss(0.1, 1.0) for _ in range(1000)]
    _score_cells(data, 1, lambda i: base[i])
    _score_cells(data, 2, lambda i: 0.015 if i % 3 else 0.0)                 # 0.01R a trade, under its 0.02R of costs
    ok, why, _ = cd.better_score(data, "fam", 2, 1)
    assert not ok and "under 1× its costs" in why
    noise = [rng.gauss(0.0, 0.3) for _ in range(1000)]
    _score_cells(data, 3, lambda i: base[i] + 0.005 + noise[i])             # the same edge, a hair more: luck
    ok, why, _ = cd.better_score(data, "fam", 3, 1)
    assert not ok and "10Y gain" in why
    assert not cd.better_score(tmp_path / "none", "fam", 2, 1)[0]           # no cells: not finished


def _cell_dict(t, n):
    return {"t": float(t), "n": n, "m": t / n, "h": 0.05}


def _judge(new, old):
    """better() on {period: (total R, trades)} for the newer and the older version (3Y, 5Y, 10Y)."""
    to = lambda d: {p: _cell_dict(*d[p]) for p in ("3Y", "5Y", "10Y")}  # noqa: E731
    return cd.better(to(new), to(old), 100)[0]


OLD = {"3Y": (24.0, 300), "5Y": (35.0, 500), "10Y": (60.0, 1000)}


def test_a_higher_total_in_every_period_switches_even_with_a_lower_r_a_trade_in_3y():
    assert _judge({"3Y": (36.0, 600), "5Y": (50.0, 500), "10Y": (130.0, 1000)}, OLD)   # 3Y R a trade 0.06 < 0.08


def test_a_lower_total_in_any_one_period_blocks_the_switch():
    assert not _judge({"3Y": (20.0, 300), "5Y": (50.0, 500), "10Y": (130.0, 1000)}, OLD)
    assert not _judge({"3Y": (36.0, 300), "5Y": (30.0, 500), "10Y": (130.0, 1000)}, OLD)


def test_a_higher_r_a_trade_alone_is_not_enough():
    assert not _judge({"3Y": (36.0, 300), "5Y": (34.0, 400), "10Y": (130.0, 1000)}, OLD)   # 5Y total lower


def test_a_lower_r_a_trade_on_10y_blocks_the_switch():
    assert not _judge({"3Y": (36.0, 300), "5Y": (50.0, 500), "10Y": (130.0, 2600)}, OLD)   # 10Y R a trade 0.05 < 0.06


def test_much_fewer_trades_with_a_better_r_a_trade_is_not_a_switch():
    assert not _judge({"3Y": (30.0, 120), "5Y": (40.0, 150), "10Y": (50.0, 300)}, OLD)     # R a trade higher, total lower


def test_the_portfolio_switch_keeps_other_pins_and_clears_a_retired_mark():
    from tradelab.evolver.portfolio import switch
    e = switch({"enabled": True, "pin": ["v1", "v3"], "prune": ["v4"], "retired": ["v2", "v4"], "champion": "v2"}, 5, [1, 2])
    assert e == {"enabled": True, "pin": ["v3", "v5"], "prune": ["v1", "v2", "v4"], "retired": ["v4"]}


def test_a_kept_version_that_is_not_a_candidate_gets_its_stress_job_only(tmp_path, monkeypatch):
    root = _repo(tmp_path)
    monkeypatch.setattr(cd, "kept_versions", lambda r: ["thin@v1", "good@v1"])
    written = cd.write_jobs(root)
    assert "auto-stress-thin-v1" in written
    assert "auto-placebo-thin-v1" not in written and "auto-regime-thin-v1" not in written
    assert cd.write_jobs(root) == []
