"""research/risk.py: who loses together, and whether sizing them as one bet cuts the risk."""
import math
import random
from datetime import date, datetime, timezone

import pytest

from tradelab.research import risk as R

D0 = (date(2016, 1, 4) - date(1970, 1, 1)).days          # a Monday


def book(seed=1, weeks=520):
    """a, b: two gold-long-like strategies sharing a slow drift (a new level each quarter) that turns into a long fall
    in the last 2 years; c: an independent edge. One result a week (on the week's Monday)."""
    rnd = random.Random(seed)
    s = {"a@v1": {}, "b@v1": {}, "c@v1": {}}
    drift = 0.0
    for w in range(weeks):
        if w % 13 == 0:
            drift = rnd.gauss(0.2, 0.5) if w < weeks - 104 else -0.6     # the shared regime, then the joint fall
        d = D0 + 7 * w
        s["a@v1"][d] = drift + rnd.gauss(0, 1)
        s["b@v1"][d] = drift + rnd.gauss(0, 1)
        s["c@v1"][d] = 0.12 + rnd.gauss(0, 1)
    return s


def test_weeks_sum_the_days_monday_first():
    assert R.weekly({D0: 1.0, D0 + 4: 2.0, D0 + 7: 5.0}) == {(D0 + 3) // 7: 3.0, (D0 + 10) // 7: 5.0}


def test_a_shared_slow_drift_is_one_bet_even_when_weeks_barely_correlate():
    s = book()
    wk = {n: R.weekly(v) for n, v in s.items()}
    p = R.pair(wk["a@v1"], wk["b@v1"])
    assert p["quarter"] >= R.RHO_QUARTER and p["quarter"] > p["week"]     # quarters show the shared drift
    assert R.clusters(list(s), wk) == [["a@v1", "b@v1"], ["c@v1"]]


def test_every_scheme_is_scaled_to_the_same_book_swing():
    s = book()
    wk = {n: R.weekly(v) for n, v in s.items()}
    names = sorted(s)
    lo, hi = min(min(v) for v in wk.values()), max(max(v) for v in wk.values())
    groups = R.clusters(names, wk)
    for sc in R.SCHEMES:
        w = R.weights(sc, names, wk, groups, lo, hi)
        assert R._sd(R._book(R._matrix(names, wk, lo, hi), w)) == pytest.approx(1.0)
    cl = R.weights("cluster", names, wk, groups, lo, hi)
    eq = R.weights("equal_swing", names, wk, groups, lo, hi)
    assert cl[2] / cl[0] > eq[2] / eq[0]                          # the one bet gets less, the lone edge more


def test_erc_equalises_the_risk_contributions():
    cov = [[4.0, 1.0, 0.0], [1.0, 1.0, 0.0], [0.0, 0.0, 9.0]]
    w = R._erc(cov)
    rc = [w[i] * sum(cov[i][j] * w[j] for j in range(3)) for i in range(3)]
    assert max(rc) / min(rc) == pytest.approx(1.0, abs=1e-6)


def test_the_cluster_budget_cuts_the_drawdown_of_a_joint_fall_out_of_sample():
    res = R.analyse(sorted(book()), book())
    assert res["clusters"][0] == ["a@v1", "b@v1"]
    oos = res["oos"]
    assert oos["cluster"]["max_dd"] < oos["equal_r"]["max_dd"]   # same swing, smaller joint fall
    assert res["factors"]["a@v1"] < 1 and res["factors"]["c@v1"] > 1


def test_metrics_drawdown_and_worst_year():
    m = R.metrics([1.0, -2.0, -1.0, 3.0] * 13)
    assert m["max_dd"] == 3.0 and m["weeks"] == 52 and m["worst_year"] == m["total"] == 13.0


def test_the_verdict_needs_a_smaller_drawdown_at_no_real_cost_in_sharpe():
    base = {"sharpe": 1.0, "max_dd": 10.0}
    assert R.verdict({"equal_r": base, "cluster": {"sharpe": 0.97, "max_dd": 7.0}})[0] == "cluster"
    assert R.verdict({"equal_r": base, "cluster": {"sharpe": 0.80, "max_dd": 5.0}})[0] is None     # Sharpe lost
    base = {"sharpe": 1.0, "max_dd": 10.0, "worst_year": 1.0}
    assert R.verdict({"equal_r": base, "cluster": {"sharpe": 1.2, "max_dd": 9.5, "worst_year": 0.5}})[0] is None
    assert R.verdict({"equal_r": base, "equal_swing": {"sharpe": 1.1, "max_dd": 9.6, "worst_year": 4.0},
                      "cluster": {"sharpe": 1.05, "max_dd": 9.6, "worst_year": 4.0}})[0] == "equal_swing"   # better on all three
    assert R.verdict({"equal_r": base, "erc": {"sharpe": 2.0, "max_dd": 1.0, "worst_year": 9.0}})[0] is None  # not applied


def test_one_chance_link_does_not_chain_unrelated_strategies(monkeypatch):
    # a~b and c~d are one bet each; one chance link b~c alone must not join the two pairs (single linkage would)
    q = {frozenset("ab"): 0.8, frozenset("cd"): 0.8, frozenset("bc"): 0.45}
    monkeypatch.setattr(R, "pair", lambda x, y, lo=None, hi=None: {"weeks": 520, "week": 0.0,
                                                                   "quarter": q.get(frozenset((x, y)), 0.0)})
    names = list("abcd")
    assert R.clusters(names, {n: n for n in names}) == [["a", "b"], ["c", "d"]]

def test_the_report_and_its_csv_give_the_demo_factors(tmp_path):
    res = {"demo": R.analyse(sorted(book()), book())}
    md, data = R.report(res, datetime(2026, 10, 15, tzinfo=timezone.utc))
    assert md.startswith("# RISK · 2026-10-15") and "one bet: a@v1, b@v1" in md and "Verdict" in md
    (tmp_path / "results" / "data").mkdir(parents=True)
    (tmp_path / "results" / "data" / "risk.csv").write_text(data, encoding="utf-8")
    f = R.factors(tmp_path)
    assert set(f) == {"a", "b", "c"} and f["a"] < 1


def test_a_book_of_one_has_nothing_to_compare():
    res = R.analyse(["a@v1", "x@v1"], {"a@v1": book()["a@v1"]})
    assert res["names"] == ["a@v1"] and res["oos"] == {}
    assert "Fewer than two" in R.report({"demo": res}, datetime(2026, 10, 15, tzinfo=timezone.utc))[0]


def test_the_report_is_daily_but_redone_when_the_method_changes(tmp_path, monkeypatch):
    monkeypatch.setattr(R, "books", lambda root: {"demo": sorted(book())})
    monkeypatch.setattr(R, "load_series", lambda data, names: book())
    now = datetime(2026, 10, 15, 13, tzinfo=timezone.utc)
    assert R.write(tmp_path, tmp_path, now)
    (tmp_path / "results" / "data" / "risk.csv").write_text("changed", encoding="utf-8")
    assert not R.write(tmp_path, tmp_path, now)                         # once a day
    md = tmp_path / "results" / "RISK.md"
    md.write_text(md.read_text(encoding="utf-8").replace(f"risk v{R.RISK_V}", "risk v1"), encoding="utf-8")
    assert R.write(tmp_path, tmp_path, now)                             # an older method: redone at once


def test_hrp_on_independent_strategies_is_inverse_variance():
    w = R.hrp([[4.0, 0.0, 0.0], [0.0, 1.0, 0.0], [0.0, 0.0, 2.0]])
    iv = [0.25, 1.0, 0.5]
    assert sum(w) == pytest.approx(1.0)
    assert w == pytest.approx([x / sum(iv) for x in iv])


def test_hrp_gives_a_correlated_pair_about_one_strategys_share():
    # a and b nearly one bet, c alone, all with the same variance: the tree pairs a with b, so c gets about half
    cov = [[1.0, 0.9, 0.0], [0.9, 1.0, 0.0], [0.0, 0.0, 1.0]]
    w = R.hrp(cov)
    assert R._tree([[0.0, 0.2, 0.7], [0.2, 0.0, 0.7], [0.7, 0.7, 0.0]]) == ((0, 1), 2)
    assert w[0] == pytest.approx(w[1]) and w[2] == pytest.approx(0.95 / 1.95)   # the pair: variance 0.95 at 1/2 each
    assert R.hrp([[1.0, 0.0], [0.0, 0.0]]) == [1.0, 0.0]                  # no variance: no weight
    assert R.hrp([]) == []


def test_hrp_caps_a_cluster_the_weekly_correlation_misses():
    # a, b share only a slow quarterly drift (weekly corr low): HRP alone sees two edges, the cap sees one bet
    s = book()
    wk = {n: R.weekly(v) for n, v in s.items()}
    names = sorted(s)
    lo, hi = min(min(v) for v in wk.values()), max(max(v) for v in wk.values())
    groups = R.clusters(names, wk)
    rows, sds = R._matrix(names, wk, lo, hi), R._live_sd(names, wk, lo, hi)
    raw = R.hrp(R._cov(rows))
    capped = R._cap_groups(raw, names, rows, sds, groups)
    pair = R._sd(R._book([[r[0], r[1]] for r in rows], capped[:2]))
    assert pair == pytest.approx(sorted(x * s for x, s in zip(raw, sds))[1])   # the median member's own swing
    assert capped[2] == raw[2] and capped[0] < raw[0]                    # only the group is scaled, never up
    w = R.weights("hrp", names, wk, groups, lo, hi)
    assert w[2] / w[0] > raw[2] / raw[0]


def test_the_verdict_can_choose_hrp():
    base = {"sharpe": 1.0, "max_dd": 10.0, "worst_year": 1.0}
    assert R.verdict({"equal_r": base, "equal_swing": {"sharpe": 1.1, "max_dd": 9.6, "worst_year": 4.0},
                      "hrp": {"sharpe": 1.2, "max_dd": 9.0, "worst_year": 4.0}})[0] == "hrp"


def test_the_report_publishes_each_schemes_weights(tmp_path):
    res = {"demo": R.analyse(sorted(book()), book())}
    md, data = R.report(res, datetime(2026, 10, 20, tzinfo=timezone.utc))
    assert "**The weights**" in md and "| strategy | cluster | equal_swing | hrp |" in md
    (tmp_path / "results" / "data").mkdir(parents=True)
    (tmp_path / "results" / "data" / "risk.csv").write_text(data, encoding="utf-8")
    w = R.scheme_weights(tmp_path, "hrp")
    assert set(w) == {"a@v1", "b@v1", "c@v1"} and w["c@v1"] > w["a@v1"]
    assert R.scheme_weights(tmp_path, "nope") == {} and R.scheme_weights(tmp_path / "x", "hrp") == {}
