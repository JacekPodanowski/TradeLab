"""The evidence system (docs/EVIDENCE.md): config and bounds, the ledger, every method, and the error rates of the
sequential test and online FDR on simulated data."""
from __future__ import annotations

import json
import math
import random
import shutil
from pathlib import Path

import pytest
import yaml

from tradelab.analyzer.stats import bh_qvalues
from tradelab.evidence import EvidenceError, Ledger, Sample, config, gate
from tradelab.evidence.config import load
from tradelab.evidence.methods import METHODS
from tradelab.evidence.stats import (bh_threshold, clopper_pearson, cs_halfwidth, deflated_sharpe, lord_gamma,
                                     lord_levels, paired_difference, pbo)
from tradelab.evolver.stats import difference

ROOT = Path(__file__).resolve().parents[2]


def trades(rs, start_day=0, per_day=1):
    """[(exit time, R)]: `per_day` trades a day on consecutive dates."""
    out = []
    for i, r in enumerate(rs):
        d = start_day + i // per_day
        out.append((f"{2020 + d // 336:04d}-{1 + d // 28 % 12:02d}-{1 + d % 28:02d}T10:{i % per_day:02d}:00", r))
    return out


def repo(tmp_path, edit=None) -> Path:
    root = tmp_path / "repo"
    (root / "control").mkdir(parents=True)
    doc = yaml.safe_load((ROOT / "control" / "evidence.yaml").read_text(encoding="utf-8"))
    if edit:
        edit(doc)
    (root / "control" / "evidence.yaml").write_text(yaml.safe_dump(doc, sort_keys=False), encoding="utf-8")
    return root


# ---------------- config ----------------
def test_the_repo_file_loads_and_every_gate_builds():
    cfg = config(ROOT)
    assert {"screen.backfill", "decide.evolver_finding", "commit.promote", "commit.retire", "commit.holdout"} <= set(cfg.gates)
    for name in cfg.gates:
        g = gate(name, ROOT)
        assert g.tier in ("screen", "decide", "commit") and g.steps
    assert gate("decide.verdict", ROOT).param("ci", "conf") == 0.90          # the tier's default applies


def test_a_value_outside_the_owners_bounds_is_refused(tmp_path):
    def widen(doc):
        doc["gates"]["decide.evolver_parent"]["steps"][0]["n"]["value"] = 50       # min is 100
    with pytest.raises(EvidenceError, match=r"outside the owner's bounds \[100, 1000\]"):
        load(repo(tmp_path, widen))


def test_the_commit_tier_never_tunes_itself(tmp_path):
    def auto(doc):
        doc["gates"]["commit.promote"]["steps"][0]["n"]["auto"] = True
    with pytest.raises(EvidenceError, match="never tunes itself"):
        load(repo(tmp_path, auto))


def test_an_unknown_method_or_tier_is_refused(tmp_path):
    def bad(doc):
        doc["gates"]["decide.verdict"]["steps"].append({"method": "astrology"})
    with pytest.raises(EvidenceError, match="unknown method 'astrology'"):
        load(repo(tmp_path, bad))

    def tier(doc):
        doc["gates"]["decide.verdict"]["tier"] = "maybe"
    with pytest.raises(EvidenceError, match="tier must be"):
        load(repo(tmp_path / "b", tier))


def test_a_tuned_value_applies_only_when_auto_and_inside_the_bounds(tmp_path):
    root, data = repo(tmp_path), tmp_path / "data"
    (data / "evidence").mkdir(parents=True)
    key = "decide.evolver_finding.online_fdr.alpha"
    (data / "evidence" / "tuned.json").write_text(json.dumps({key: {"value": 0.14},
                                                              "decide.evolver_parent.floor.n": {"value": 500}}))
    cfg = load(root, data)
    assert dict(cfg.resolved_steps("decide.evolver_finding"))["online_fdr"]["alpha"] == 0.14
    assert dict(cfg.resolved_steps("decide.evolver_parent"))["floor"]["n"] == 100     # not auto: ignored
    (data / "evidence" / "tuned.json").write_text(json.dumps({key: {"value": 0.5}}))  # outside [0.05, 0.20]
    assert dict(load(root, data).resolved_steps("decide.evolver_finding"))["online_fdr"]["alpha"] == 0.10


# ---------------- the ledger ----------------
def test_the_ledger_imports_the_old_files_once_and_skips_rows_already_in_it(tmp_path):
    data = tmp_path / "data"
    (data / "evolver").mkdir(parents=True)
    (data / "formations").mkdir(parents=True)
    rows = [{"id": "X-00001", "family": "f", "role": "candidate", "p": 0.01},
            {"id": "X-00002", "family": "f", "role": "neighbour", "p": 0.2},
            {"id": "X-00003", "family": "f", "role": "oos", "p": 0.3},                 # not a counted test
            {"id": "X-00004", "family": "f", "role": "candidate", "p": 0.4, "ledger": True}]   # already in it
    (data / "evolver" / "registry.jsonl").write_text("".join(json.dumps(r) + "\n" for r in rows))
    (data / "formations" / "tests.jsonl").write_text(json.dumps({"id": "fx", "date": "2026-09-30", "p": None}) + "\n")
    led = Ledger(data)
    pool = led.pool("evolver:f")
    assert [(r["subject"], r["discovery"]) for r in pool] == [("X-00001", True), ("X-00002", False)]
    assert [r["p"] for r in led.pool("formations")] == [None]
    led.sync()
    assert len(led.rows("trial")) == 3                                             # nothing twice
    t = led.trial("evolver:f", "new", 0.03)
    assert t["id"].startswith("T-") and led.pool("evolver:f")[-1]["id"] == t["id"]


# ---------------- methods ----------------
def test_the_paired_difference_is_the_evolvers():
    rng = random.Random(3)
    par = trades([rng.gauss(0, 1) for _ in range(400)], per_day=2)
    new = [(t, r + (0.3 if i % 3 == 0 else 0.0)) for i, (t, r) in enumerate(par) if i % 5]
    old_way = difference(new, par)
    s = Sample.trades(new, base=Sample.trades(par))
    new_way = paired_difference(s.values, s.days, s.base.values, s.base.days)
    for k in ("d", "se", "p", "lo", "hi"):
        assert new_way[k] == pytest.approx(old_way[k])


def test_bh_matches_the_analyzers_q_values_and_counts_tests_without_a_p(tmp_path):
    data = tmp_path / "data"
    led = Ledger(data)
    ps = [0.001, 0.02, 0.04, 0.3, None, 0.9]
    ids = [led.trial("pool", f"s{i}", p)["id"] for i, p in enumerate(ps)]
    g = gate("decide.segment_finding", ROOT, data)
    qs = bh_qvalues([p for p in ps if p is not None], m=len(ps))
    v = g.test(Sample(values=[0.0] * 20), pool="pool", trial_id=ids[0], effect=0.3, record=False)
    assert v.passed and v.num["q"] == pytest.approx(qs[0]) and v.num["m"] == 6
    v = g.test(Sample(values=[0.0] * 20), pool="pool", trial_id=ids[2], effect=0.3, record=False)
    assert v.passed and v.num["q"] == pytest.approx(0.08)                         # 0.04 x 6 tests / rank 3
    v = g.test(Sample(values=[0.0] * 20), pool="pool", trial_id=ids[3], effect=0.3, record=False)
    assert not v.passed and v.num["q"] == pytest.approx(qs[3])                    # 0.3 x 6 / 4 = 0.45
    assert bh_threshold([p for p in ps if p is not None], 0.10, 6) == 0.04


def test_floor_ci_mean_and_ratio():
    rng = random.Random(5)
    good = Sample.trades(trades([rng.gauss(0.5, 1) for _ in range(150)]))
    thin = Sample.trades(trades([1.0] * 20))
    assert gate("decide.verdict", ROOT).test(good, record=False)
    v = gate("decide.verdict", ROOT).test(thin, record=False)
    assert not v and v.steps[-1]["method"] == "floor" and "20 trades < 100" in v.why
    bad = Sample.trades(trades([rng.gauss(-0.5, 1) for _ in range(150)]))
    assert gate("decide.verdict_avoid", ROOT).test(bad, record=False)
    assert not gate("decide.verdict", ROOT).test(bad, record=False)
    s = Sample.trades(trades([0.1] * 50), base=Sample.trades(trades([0.1] * 100)))
    assert METHODS["ratio"](s, {"min": 0.6}, {}).ok is False
    assert METHODS["ratio"](s, {"min": 0.5}, {}).ok is True


def test_a_summary_sample_uses_the_per_trade_interval():
    s = Sample.summary(100, 0.2, 1.0)                                              # t = 2.0
    assert gate("screen.backfill", ROOT).test(s, record=False)                      # one-sided 80%: t > 0.84
    assert not gate("screen.backfill", ROOT).test(Sample.summary(100, 0.05, 1.0), record=False)
    assert not gate("screen.backfill", ROOT).test(Sample.summary(20, 1.0, 1.0), record=False)


def test_oos_neighbours_folds_halving_drawdown_any():
    base = Sample.trades(trades([0.0, 0.2] * 50))
    better = Sample.trades(trades([0.1, 0.3] * 45), base=base)
    assert gate("decide.evolver_oos", ROOT).test(better, folds=[True, False, True], record=False)
    v = gate("decide.evolver_oos", ROOT).test(better, folds=[True, False, False], record=False)   # T-15: 2 of 3
    assert not v and "1 of 3 folds" in v.why
    worse = Sample.trades(trades([0.0, 0.1] * 50), base=base)
    assert "needs +0.05" in gate("decide.evolver_oos", ROOT).test(worse, folds=[True] * 3, record=False).why
    ng = gate("decide.evolver_neighbours", ROOT)
    assert ng.test(tuned=False, record=False)
    assert ng.test(tuned=True, neighbours=[("rr 2.0", 0.1)], parent_e=0.05, record=False)
    v = ng.test(tuned=True, neighbours=[("rr 2.0", -0.1)], parent_e=0.05, record=False)
    assert not v and "rr 2.0 E -0.10" in v.why
    assert METHODS["folds"](Sample(), {"k": 2}, {"folds": [True, False, True]}).ok
    assert not METHODS["folds"](Sample(), {"k": 2}, {"folds": [True, False, False]}).ok
    h = {"eta": 3, "min_keep": 2}
    assert [METHODS["halving"](Sample(), h, {"rank": r, "of": 11}).ok for r in range(6)] == [True] * 4 + [False] * 2
    assert [METHODS["halving"](Sample(), h, {"rank": r, "of": 3}).ok for r in range(3)] == [True, True, False]
    crash = Sample.trades(trades([-1.0] * 16 + [0.5] * 20))
    assert METHODS["drawdown"](crash, {"r": -15}, {}).ok
    assert METHODS["any"](crash, {"steps": [("mean", {"above": 5.0}), ("drawdown", {"r": -15})]},
                          {"num": {}}).ok


# ---------------- sequential (T-17) ----------------
def _cs_path(rs, conf, t_star, start=30):
    """The first day (1-based) the always-valid upper bound goes below 0, else None: incremental, iid days."""
    alpha = 2 * (1 - conf)
    s = s2 = 0.0
    for k, r in enumerate(rs, 1):
        s += r
        s2 += r * r
        if k < start:
            continue
        m = s / k
        sd = math.sqrt(max(s2 / k - m * m, 1e-12) * k / (k - 1))
        if m + cs_halfwidth(sd / math.sqrt(k), k, alpha, t_star) < 0:
            return k
    return None


def test_the_sequential_test_holds_its_error_rate_when_checked_every_day():
    """E = 0: a daily check of the always-valid 90% bound wrongly retires ≤ 10% of the time over 500 days; the
    fixed 90% interval checked daily is wrong far more often (why the demo needs the sequential test)."""
    rng = random.Random(11)
    runs, seq_wrong, fixed_wrong = 300, 0, 0
    for _ in range(runs):
        rs = [rng.gauss(0, 1) for _ in range(500)]
        seq_wrong += _cs_path(rs, 0.90, 60) is not None
        s = s2 = 0.0
        for k, r in enumerate(rs, 1):
            s += r
            s2 += r * r
            if k >= 30:
                m = s / k
                sd = math.sqrt(max(s2 / k - m * m, 1e-12) * k / (k - 1))
                if m + 1.645 * sd / math.sqrt(k) < 0:
                    fixed_wrong += 1
                    break
    assert seq_wrong / runs <= 0.10
    assert fixed_wrong / runs > 2 * max(seq_wrong / runs, 0.05)


def test_a_clear_loser_is_retired_early_and_a_winner_promoted():
    rng = random.Random(12)
    days = [_cs_path([rng.gauss(-0.6, 1) for _ in range(300)], 0.90, 60) for _ in range(100)]
    assert all(d is not None for d in days) and sum(days) / len(days) < 60           # well before 100 trades
    g = gate("commit.retire", ROOT)
    loser = Sample.trades(trades([rng.gauss(-0.8, 1) for _ in range(120)]))
    v = g.test(loser, record=False)
    assert v.passed and "always-valid 90%" in v.why
    assert g.test(Sample.trades(trades([rng.gauss(0.0, 1) for _ in range(40)])), record=False).result == "continue"
    champ = [rng.gauss(0.0, 1) for _ in range(300)]
    base = Sample.trades(trades(champ))
    chall = Sample.trades(trades([c + 0.4 + rng.gauss(0, 0.3) for c in champ]), base=base)
    assert gate("commit.promote", ROOT).test(chall, record=False).passed
    worse = Sample.trades(trades([c - 0.4 + rng.gauss(0, 0.3) for c in champ]), base=base)
    v = gate("commit.promote", ROOT).test(worse, record=False)
    assert v.result == "fail" and v.num["side"] == "below"


# ---------------- online FDR (T-18) ----------------
def test_lord_controls_the_fdr_on_streams_and_discoveries_earn_wealth():
    assert sum(lord_gamma(j) for j in range(1, 200_000)) < 1.0
    rng = random.Random(21)
    fdps = []
    from statistics import NormalDist
    nd = NormalDist()
    for _ in range(300):
        truth = [rng.random() < 0.2 for _ in range(150)]
        ps = [1 - nd.cdf(rng.gauss(3.0, 1)) if t else rng.random() for t in truth]
        _, found = lord_levels(ps, [True] * len(ps), 0.10, 0.05)
        r = sum(found)
        v = sum(1 for f, t in zip(found, truth) if f and not t)
        fdps.append(v / max(r, 1))
    assert sum(fdps) / len(fdps) <= 0.10
    quiet, _ = lord_levels([0.9] * 10, [True] * 10, 0.10, 0.05)
    earned, found = lord_levels([1e-6] + [0.9] * 9, [True] * 10, 0.10, 0.05)
    assert found[0] and earned[5] > quiet[5] * 2                                  # a discovery gives room after it
    blocked, found2 = lord_levels([1e-6] + [0.9] * 9, [False] + [True] * 9, 0.10, 0.05)
    assert not found2[0] and blocked[5] == pytest.approx(quiet[5])                 # can't be a discovery: no wealth


def test_the_online_fdr_step_reads_its_pool_from_the_ledger(tmp_path):
    data = tmp_path / "data"
    led = Ledger(data)
    first = led.trial("evolver:f", "a", 1e-5)["id"]
    later = led.trial("evolver:f", "b", 0.004)["id"]
    g = gate("decide.evolver_finding", ROOT, data)
    lv = METHODS["online_fdr"](Sample(), {"alpha": 0.10, "w0": 0.5}, {"ledger": led, "pool": "evolver:f",
                                                                      "trial_id": later, "num": {}})
    assert lv.num["discoveries"] == 1 and lv.num["t"] == 2
    assert METHODS["online_fdr"](Sample(), {"alpha": 0.10, "w0": 0.5}, {"ledger": led, "pool": "evolver:f",
                                                                          "trial_id": first, "num": {}}).ok
    assert g.param("online_fdr", "alpha") == 0.10


# ---------------- the holdout exam (T-20) ----------------
def test_dsr_deflates_a_lucky_best_of_many_and_keeps_a_real_edge():
    rng = random.Random(31)
    tries = [[rng.gauss(0, 1) for _ in range(250)] for _ in range(60)]
    srs = [sum(t) / len(t) / (sum((x - sum(t) / len(t)) ** 2 for x in t) / (len(t) - 1)) ** 0.5 for t in tries]
    best = tries[max(range(60), key=lambda i: srs[i])]
    naive = deflated_sharpe(best, 1, None)["dsr"]                                  # as if it were the only try
    assert naive > 0.95                                                            # looks proven on its own
    from statistics import pvariance
    assert deflated_sharpe(best, 60, pvariance(srs))["dsr"] < 0.95                 # luck, once the tries count
    real = [rng.gauss(0.35, 1) for _ in range(250)]
    assert deflated_sharpe(real, 60, pvariance(srs))["dsr"] >= 0.95


def test_pbo_is_high_on_noise_and_low_on_a_planted_edge():
    rng = random.Random(41)
    noise = {f"v{i}": [rng.gauss(0, 1) for _ in range(12)] for i in range(8)}
    assert pbo(noise)["pbo"] > 0.3
    edge = dict(noise)
    edge["good"] = [x + 3.0 for x in noise["v0"]]
    assert pbo(edge)["pbo"] < 0.05
    assert pbo({"only": [1, 2, 3, 4]})["pbo"] is None
    rnd = random.Random(4)                                     # T-15: 36 months merge into 16 blocks, fast
    long = {f"v{i}": [rnd.gauss(0, 1) for _ in range(36)] for i in range(5)}
    r = pbo(long)
    assert r["blocks"] == 16 and r["splits"] == 12870 and 0 <= r["pbo"] <= 1


def test_clopper_pearson_bounds():
    lo, hi = clopper_pearson(2, 10, 0.90)
    assert 0.03 < lo < 0.2 < hi < 0.45
    assert clopper_pearson(0, 10, 0.9)[0] == 0.0 and clopper_pearson(10, 10, 0.9)[1] == 1.0


def test_a_decision_is_recorded_in_the_ledger(tmp_path):
    data = tmp_path / "data"
    g = gate("decide.verdict", ROOT, data)
    g.test(Sample.trades(trades([0.5] * 120)), family="f", subject="f@v1")
    d = Ledger(data).rows("decision")
    assert d[-1]["gate"] == "decide.verdict" and d[-1]["result"] == "pass" and d[-1]["subject"] == "f@v1"
    shutil.rmtree(data)


# ---------------- the calibrator (T-19) ----------------
def _forwards(data, good, bad):
    led = Ledger(data)
    for i in range(good):
        led.forward(f"f@v{i + 2}", "good", "commit.promote", "t")
    for i in range(bad):
        led.forward(f"g@v{i + 2}", "bad", "commit.retire", "t")


def test_the_calibrator_tightens_on_bad_outcomes_and_loosens_on_clean_ones(tmp_path):
    from datetime import datetime, timedelta, timezone
    from tradelab.analyzer import evidence as AE
    from tradelab.evidence import calibrate
    now = datetime(2026, 10, 1, tzinfo=timezone.utc)
    key = "decide.evolver_finding.online_fdr.alpha"
    root, data = repo(tmp_path), tmp_path / "d1"
    _forwards(data, 4, 8)                                                          # 67% bad: far above 0.20
    msg = calibrate.step(root, data, now=now)
    assert f"{key} 0.1→0.08" in msg and "tighten" in msg
    assert dict(config(root, data).resolved_steps("decide.evolver_finding"))["online_fdr"]["alpha"] == 0.08
    assert calibrate.step(root, data, now=now + timedelta(days=1)) is None          # weekly
    assert not calibrate.due(root, data, now + timedelta(days=1)) and calibrate.due(root, data, now + timedelta(days=8))
    _forwards(data, 0, 10)
    msg = calibrate.step(root, data, now=now + timedelta(days=8))
    assert f"{key}" not in msg.split("→")[0] or "nothing to move" in msg           # one step a month
    assert "at most one step per 30 days" in json.dumps(json.loads((data / "evidence" / "calibrate.json").read_text()))
    data2 = tmp_path / "d2"
    _forwards(data2, 25, 0)                                                        # clean: loosen
    assert f"{key} 0.1→0.12" in calibrate.step(root, data2, now=now)
    ev = AE.load(root, data2)
    assert "finding α 0.12 (tuned)" in AE.brief_line(ev) and "forward good 25 bad 0" in AE.brief_line(ev)
    assert AE.why_lines(ev, now - timedelta(hours=1), now + timedelta(hours=1))


def test_the_calibrator_keeps_the_owners_bounds_and_frozen_values(tmp_path):
    from datetime import datetime, timezone
    from tradelab.evidence import calibrate
    now = datetime(2026, 10, 1, tzinfo=timezone.utc)

    def at_max(doc):
        doc["gates"]["decide.evolver_finding"]["steps"][2]["alpha"].update(value=0.20)
    root, data = repo(tmp_path, at_max), tmp_path / "d"
    _forwards(data, 30, 0)
    msg = calibrate.step(root, data, now=now)
    assert "nothing to move" in msg
    held = json.loads((data / "evidence" / "calibrate.json").read_text())["last"]
    assert any("at the owner's bound" in h.get("hold", "") for h in held)

    def frozen(doc):
        doc["gates"]["decide.evolver_finding"]["steps"][2]["alpha"]["auto"] = False
    root2, data2 = repo(tmp_path / "b", frozen), tmp_path / "d2"
    _forwards(data2, 0, 30)
    assert "decide.evolver_finding" not in calibrate.step(root2, data2, now=now)


def test_the_screen_tightens_when_its_survivors_rarely_become_findings(tmp_path):
    from datetime import datetime, timezone
    from tradelab.evidence import calibrate
    root, data = repo(tmp_path), tmp_path / "d"
    led = Ledger(data)
    for i in range(24):
        led.decision({"gate": "screen.evolver", "result": "pass", "subject": f"S-1:C{i}"})
    led.decision({"gate": "decide.evolver_finding", "result": "pass", "subject": "S-1:C0"})   # 1 of 24 = 4%
    msg = calibrate.step(root, data, now=datetime(2026, 10, 1, tzinfo=timezone.utc))
    assert "screen.evolver.halving.eta 3→4" in msg and "yield 4%" in msg
