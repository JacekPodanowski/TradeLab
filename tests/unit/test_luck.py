"""research/luck.py: the Deflated Sharpe and the Reality Check over our own backfilled versions."""
import json
import random
from datetime import date, datetime, timedelta, timezone

import numpy as np

from tradelab.research import compare as cp
from tradelab.research import luck as L

UTC = timezone.utc
NOW = datetime(2026, 10, 15, 2, 0, tzinfo=UTC)
D0 = date(2021, 4, 5)                                          # a Monday
DAYS = [D0 + timedelta(d) for d in range(5 * 365) if (D0 + timedelta(d)).weekday() < 5]


def _cell(path, rs, period="5Y"):
    """A backfill cell with its trades spread evenly over the period's weekdays."""
    from tradelab.backtest.engine import COSTS_V
    from tradelab.evolver.score import day_of
    step = len(DAYS) / len(rs)
    log = [[f"{DAYS[int(i * step)]}T10:00:00+00:00", f"{DAYS[int(i * step)]}T12:00:00+00:00", "long", r]
           for i, r in enumerate(rs)]
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps({"trade_log": log, "trade_fields": ["open", "exit", "side", "r"], "costs_v": COSTS_V,
                                "days": [day_of(datetime(d.year, d.month, d.day, tzinfo=UTC)) for d in DAYS],
                                "trades": len(rs), "r": sum(rs)}), encoding="utf-8")


def _lib(tmp_path, edge=0.25, noise=40, n=600):
    """data/: `good` v1 (a real edge), `noise_k` v1 (no edge, `noise` families), `good` v2 under 100 trades."""
    rnd = random.Random(3)
    bf = tmp_path / "data" / "research" / "backfill"
    _cell(bf / "good" / "v1" / "XAUUSD_H1_5Y.json", [edge + rnd.gauss(0, 1) for _ in range(n)])
    _cell(bf / "good" / "v2" / "XAUUSD_H1_5Y.json", [edge + rnd.gauss(0, 1) for _ in range(60)])
    for k in range(noise):
        _cell(bf / f"noise_{k}" / "v1" / "NAS100_M5_5Y.json", [rnd.gauss(0, 1) for _ in range(n)])
    (bf / "good" / "v1" / "XAUUSD_H1_5Y.costs_v1.json").write_text("{}", encoding="utf-8")   # a kept old result
    return tmp_path / "data"


def test_a_stationary_draw_is_runs_of_consecutive_days():
    rng = np.random.default_rng(0)
    idx = L.stationary_index(rng, 500, 25.0)
    assert len(idx) == 500 and idx.min() >= 0 and idx.max() < 500
    steps = np.diff(idx)
    runs = np.sum((steps != 1) & (steps != -499))
    assert 5 < runs < 50                                       # about 500 / 25 new starts
    one = L.stationary_index(rng, 50, 1e9)                     # one run: consecutive, wrapping around
    assert all((one[i + 1] - one[i]) % 50 == 1 for i in range(49))


def test_the_reality_check_tells_a_planted_edge_from_the_best_of_noise():
    rng = np.random.default_rng(4)
    x = rng.normal(0, 1, (1500, 60))
    x[:, 7] += 0.15                                             # one real edge among 60 tries
    t, p = L.stepdown(x, draws=400)
    assert int(np.argmax(t)) == 7 and p[7] < 0.01
    noise = np.delete(p, 7)
    assert noise.min() > 0.05                                   # the luckiest noise column is no discovery
    best_noise = np.delete(np.arange(60), 7)[np.argmax(np.delete(t, 7))]
    assert p[best_noise] >= p[7]                                # the stepdown never ranks a worse column better


def test_pure_noise_is_rejected_about_as_often_as_alpha():
    rng = np.random.default_rng(2)
    found = sum(L.stepdown(rng.normal(0, 1, (300, 20)), draws=200, seed=s)[1].min() <= 0.05 for s in range(40))
    assert found <= 6                                           # FWER ≈ 5%: 2 expected of 40, 6 is generous


def test_a_column_without_swing_and_a_too_short_sample():
    x = np.column_stack([np.zeros(200), np.random.default_rng(3).normal(0.3, 1, 200)])
    t, p = L.stepdown(x, draws=100)
    assert t[0] == 0 and p[0] == 1.0 and p[1] < 0.05
    t, p = L.stepdown(np.ones((1, 3)), draws=10)
    assert list(p) == [1.0, 1.0, 1.0]


def test_analyse_counts_every_try_and_judges_each_version(tmp_path):
    data = _lib(tmp_path)
    (tmp_path / "control").mkdir()
    rows = {r["version"]: r for r in L.analyse(tmp_path, data, "5Y", ["good@v1", "good@v2", "noise_0@v1", "missing@v1"],
                                               draws=300)}
    assert set(rows) == {"good@v1", "good@v2", "noise_0@v1"}           # no done period: left out
    g = rows["good@v1"]
    assert g["n"] == 600 and g["n_families"] == 41 and g["n_tries"] == 42 and g["library_k"] == 42
    assert g["family_k"] == 2
    assert g["dsr_families"] >= 0.95 and g["dsr_tries"] >= 0.95 and g["library_p"] < 0.05
    assert g["verdict"] == "beats luck"
    assert rows["good@v2"]["verdict"] == "under 100 trades"
    nz = rows["noise_0@v1"]
    assert nz["dsr_tries"] < 0.95 and nz["library_p"] > 0.05 and nz["verdict"] == "luck can explain it"


def test_more_tries_raise_the_luck_bar(tmp_path):
    few = {r["version"]: r for r in L.analyse(tmp_path / "a", _lib(tmp_path / "a", edge=0.1, noise=2), "5Y",
                                              ["good@v1"], draws=100)}["good@v1"]
    many = {r["version"]: r for r in L.analyse(tmp_path / "b", _lib(tmp_path / "b", edge=0.1, noise=60), "5Y",
                                               ["good@v1"], draws=100)}["good@v1"]
    assert many["dsr_tries"] < few["dsr_tries"]


def test_the_ledger_and_job_variants_count_as_tries(tmp_path):
    from tradelab.evidence.ledger import Ledger
    data = _lib(tmp_path, noise=3)
    led = Ledger(data)
    for i in range(5):
        led.trial("evolver:good", f"c{i}", 0.5)
    led.trial("formations", "f1", 0.5)                                  # not a strategy try
    (data / "research" / "jobs").mkdir(parents=True)
    (data / "research" / "jobs" / "variants.jsonl").write_text('{"family": "good"}\n{"family": "x"}\n', encoding="utf-8")
    assert L.ledger_tries(data) == 7
    row = L.analyse(tmp_path, data, "5Y", ["good@v1"], draws=50)[0]
    assert row["n_tries"] == 5 + 7 and row["n_families"] == 4


def test_write_once_a_day_and_compare_shows_it(tmp_path):
    data = _lib(tmp_path, noise=3)
    (tmp_path / "control").mkdir()
    (tmp_path / "strategies" / "good").mkdir(parents=True)
    (tmp_path / "strategies" / "good" / "v1.tsf.yaml").write_text(
        "market: {symbols: [XAUUSD], timeframes: [H1]}\nopen: {long: {trigger: close > open}}\n", encoding="utf-8")
    (tmp_path / "control" / "portfolio.yaml").write_text("families:\n  good: {enabled: true, pin: [v1]}\n", encoding="utf-8")
    assert L.write(tmp_path, data, NOW, draws=50)
    assert not L.write(tmp_path, data, NOW + timedelta(hours=3), draws=50)       # once a day
    lk = L.load(tmp_path)
    assert set(lk) == {("good@v1", "5Y")} and lk[("good@v1", "5Y")]["verdict"] == "beats luck"
    assert L.summary(lk, "good@v1") == "5Y beats luck" and L.summary(lk, "other@v1") == "not measured yet"
    md = cp.report([{"version": "good@v1", "kind": "drift", "demo": True, "symbol": "ALL", "tf": "ALL", "period": "5Y",
                     "start": "", "n": 600, "score": 1.0, "dd_sd": None, "note": ""}], {}, 100, NOW, lk)
    assert "| 5Y beats luck |" in md and "## Against luck" in md and "| good@v1 | 5Y | 600 |" in md
    assert "Not measured yet" in cp.report([], {}, 100, NOW, {})


def test_a_day_with_nothing_to_measure_is_still_done_once(tmp_path):
    (tmp_path / "control").mkdir()
    assert L.write(tmp_path, tmp_path / "data", NOW, draws=10)
    assert not L.write(tmp_path, tmp_path / "data", NOW + timedelta(hours=1), draws=10)
    assert L.load(tmp_path) == {}


def test_clearly_losing_tries_do_not_raise_the_bar():
    rng = np.random.default_rng(5)
    good = rng.normal(0.05, 1, (1500, 1))                      # t about 2.7: the max of 200 noise tries
    losers = rng.normal(-0.3, 1, (1500, 200))                   # cost-dragged: far below 0
    _, p_alone = L.stepdown(good, draws=300)
    _, p_lib = L.stepdown(np.hstack([good, losers]), draws=300)
    assert p_alone[0] < 0.05 and p_lib[0] <= p_alone[0] + 0.02  # 200 sure losers cost the real edge nothing
    assert p_lib[1:].min() == 1.0 or p_lib[1:].min() > 0.5


def _sweep(data, job, variants, family="good", period="5Y", seed=9, mean=0.0):
    """data/research/jobs/daily/<job>-h.json: `variants` noise variants of `family`@v1 on the period's weekdays."""
    from tradelab.evolver.score import day_of
    rnd = random.Random(seed)
    days = [day_of(datetime(d.year, d.month, d.day, tzinfo=UTC)) for d in DAYS]
    series = [{"strategy": f"{family}@v1", "variant": f"rr={k}", "period": period, "tracks": 1, "days": days,
               "r": [round(mean + rnd.gauss(0, 1), 4) for _ in days]} for k in range(variants)]
    d = data / "research" / "jobs" / "daily"
    d.mkdir(parents=True, exist_ok=True)
    (d / f"{job}-h.json").write_text(json.dumps({"job": job, "hash": "h", "series": series}), encoding="utf-8")
    return days


def test_a_sweeps_variants_join_both_bootstraps(tmp_path):
    data = _lib(tmp_path, edge=0.1, noise=3)
    (tmp_path / "control").mkdir()
    alone = L.analyse(tmp_path, data, "5Y", ["good@v1"], draws=200)[0]
    assert alone["sweeps"] == 0 and alone["library_k"] == 5 and alone["family_k"] == 2
    _sweep(data, "s1", 30)
    _sweep(data, "other", 4, family="noise_0")
    _sweep(data, "ten", 7, period="10Y")                                   # another period: not in this one
    row = L.analyse(tmp_path, data, "5Y", ["good@v1"], draws=200)[0]
    assert row["sweeps"] == 34 and row["library_k"] == 5 + 34 and row["family_k"] == 2 + 30
    assert row["family_p"] >= alone["family_p"] and row["library_p"] >= alone["library_p"]
    assert row["n_tries"] == alone["n_tries"]                              # N counts variants.jsonl, not these files


def test_a_version_kept_from_a_sweep_of_noise_is_no_discovery(tmp_path):
    """Alone it beats its family; beside the 60 values its sweep tried (no edge), its best is what luck reaches."""
    data = _lib(tmp_path, edge=0.1, noise=0, n=1200)
    (tmp_path / "control").mkdir()
    alone = L.analyse(tmp_path, data, "5Y", ["good@v1"], draws=300)[0]
    _sweep(data, "s1", 60)
    row = L.analyse(tmp_path, data, "5Y", ["good@v1"], draws=300)[0]
    assert alone["family_p"] <= 0.05 and row["family_p"] > 0.05 and row["library_p"] > 0.05


def test_sweep_days_outside_the_library_are_clipped(tmp_path):
    data = _lib(tmp_path, noise=1)
    days = _sweep(data, "s1", 1)
    doc = json.loads((data / "research/jobs/daily/s1-h.json").read_text(encoding="utf-8"))
    doc["series"][0]["days"] = [d + 4000 for d in days]                    # years after every backfilled day
    (data / "research/jobs/daily/s1-h.json").write_text(json.dumps(doc), encoding="utf-8")
    assert L.sweeps(data, "5Y", L.library(data, "5Y")) == {}
    assert L.sweeps(data, "5Y", {}) == {}


def test_the_stepdown_sums_runs_as_the_positions_draw_would():
    rng = np.random.default_rng(6)
    x = rng.normal(0.01, 1, (700, 9))
    starts, lens = L.stationary_runs(np.random.default_rng(1), 700, 26.0)
    idx = L.stationary_index(np.random.default_rng(1), 700, 26.0)
    assert lens.sum() == 700 and list(idx[:lens[0]]) == [(starts[0] + i) % 700 for i in range(lens[0])]
    cum = np.vstack([np.zeros((1, 9)), np.cumsum(x, axis=0)])
    end = starts + lens
    tot = (cum[np.minimum(end, 700)] - cum[starts] + cum[np.where(end > 700, end - 700, 0)]).sum(axis=0)
    assert np.allclose(tot, x[idx].sum(axis=0))
