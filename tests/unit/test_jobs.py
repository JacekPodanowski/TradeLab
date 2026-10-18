"""T-07: the callable backtest (backtest.run) and research jobs (research.jobs, analyzer.jobs)."""
import json
import threading
from datetime import datetime, timedelta, timezone
from pathlib import Path

import pytest
import yaml

from tradelab.backtest.engine import BackfillEngine
from tradelab.backtest.run import CacheOnly, HoldoutError, backtest
from tradelab.execution.costs import costs_for
from tradelab.market.bar_cache import BarCache
from tradelab.research import jobs as J
from tradelab.research.backfill import Backfill, Cell

from .test_backtest import Source, breakout, real_like

ROOT = Path(__file__).resolve().parents[2]
UTC = timezone.utc
NOW = datetime(2026, 9, 29, tzinfo=UTC)


@pytest.fixture(scope="module")
def m1():
    return real_like(55, 5)                              # EURUSD M1 from 2026-01-05, ~8 weeks


# ---------------- backtest.run ----------------
def test_backtest_gives_the_numbers_of_a_backfill_cell(tmp_path, m1):
    root = tmp_path / "repo"
    (root / "strategies" / "brk").mkdir(parents=True)
    path = root / "strategies" / "brk" / "v1.tsf.yaml"
    path.write_text(breakout(tmp_path, "M15").read_text())
    bf = Backfill(root, tmp_path / "data", lambda: BarCache(tmp_path / "bars", Source(m1)), BackfillEngine(),
                  results_dir=tmp_path / "results")
    cell = Cell("brk", 1, "EURUSD", "M15", "1Y", "strategies/brk/v1.tsf.yaml")
    assert bf.run_cell(cell, threading.Event(), now=NOW) == "done"
    e = bf.state["cells"][cell.key]
    cell_out = json.loads((tmp_path / "data/research/backfill/brk/v1/EURUSD_M15_1Y.json").read_text())

    start, end = datetime.fromisoformat(e["period_start"]), datetime.fromisoformat(e["period_end"])
    s = backtest(path, "EURUSD", "M15", start, end, cache=BarCache(tmp_path / "bars", Source(m1)))
    assert {"r", "trades", "pf", "max_dd_r", "sd_r", "trades_r", "exits", "skipped"} <= set(s)
    assert s["trades"] > 0
    for k in ("r", "trades", "pf", "max_dd_r", "sd_r", "trades_r", "exits", "skipped", "trade_log"):
        assert s[k] == cell_out[k], k
    assert s["data_warning"] == cell_out["data_warning"] and s["data_warning"]      # 2 of 12 months have bars

    # a document (an evolver variant) gives the same as its file; nothing is left in the temp dir
    doc = yaml.safe_load(path.read_text())
    assert backtest(doc, "EURUSD", "M15", start, end, cache=BarCache(tmp_path / "bars", Source(m1)))["trades_r"] == s["trades_r"]


def test_backtest_never_reads_the_holdout(tmp_path, m1):
    cache = BarCache(tmp_path / "bars", Source(m1))
    now = datetime.now(UTC)
    with pytest.raises(HoldoutError):
        backtest(breakout(tmp_path, "M15"), "EURUSD", "M15", datetime(2025, 1, 1, tzinfo=UTC), now, cache=cache)
    with pytest.raises(ValueError):
        backtest(breakout(tmp_path, "M15"), "EURUSD", "M15", datetime(2026, 2, 1, tzinfo=UTC),
                 datetime(2026, 1, 1, tzinfo=UTC), cache=cache)


def test_a_cache_only_source_refuses_to_download(tmp_path):
    cache = BarCache(tmp_path / "bars", CacheOnly("x"))
    with pytest.raises(LookupError, match="not in the bar cache"):
        backtest(breakout(tmp_path, "M15"), "EURUSD", "M15", datetime(2026, 1, 12, tzinfo=UTC),
                 datetime(2026, 2, 1, tzinfo=UTC), cache=cache)


# ---------------- research jobs ----------------
PERIOD = {"from": "2026-01-12", "to": "2026-02-28"}


def job_repo(tmp_path, job: dict, name="j1"):
    root = tmp_path / "repo"
    (root / "strategies" / "brk").mkdir(parents=True, exist_ok=True)
    doc = yaml.safe_load(breakout(tmp_path, "M15").read_text())
    doc["params"] = {"rr": 1.5}
    doc["close"]["take_profit"] = {"r": "$rr"}
    doc["evolution"] = {"tune": {"rr": {"min": 1.0, "max": 3.0, "step": 0.5}}, "max_changes_per_version": 2}
    (root / "strategies" / "brk" / "v1.tsf.yaml").write_text(yaml.safe_dump(doc))
    (root / "control" / "jobs").mkdir(parents=True, exist_ok=True)
    (root / "control" / "jobs" / f"{name}.yaml").write_text(yaml.safe_dump(job))
    return root


def test_a_sweep_runs_every_variant_and_answers(tmp_path, m1):
    root = job_repo(tmp_path, {"job": "sweep", "question": "which rr?", "strategies": ["brk@v1"], "periods": [PERIOD],
                               "params": {"rr": [1.5, 2.5]}})
    data, cache = tmp_path / "data", BarCache(tmp_path / "bars", Source(m1))
    assert J.step(root, data, cache) == "job j1 done: 2 runs"
    st = J.load_state(data)["j1"]
    assert st["state"] == "done" and len(st["runs"]) == 2
    base, v = (st["runs"][f"brk@v1|{x}|EURUSD|M15|2026-01-12..2026-02-28"] for x in ("base", "rr=2.5"))
    direct = backtest(root / "strategies/brk/v1.tsf.yaml", "EURUSD", "M15", datetime(2026, 1, 12, tzinfo=UTC),
                      datetime(2026, 2, 28, tzinfo=UTC), cache=cache)
    assert base["r"] == direct["r"] and base["trades"] == direct["trades"] > 0
    assert v["r"] != base["r"]                                   # the target moved
    md = (root / "results/jobs/j1.md").read_text(encoding="utf-8")
    assert "# JOB j1 | sweep" in md and "which rr?" in md and "rr=2.5" in md and "n<100" in md
    assert J.variants_tried(data) == 1                          # base is the version itself, not a variant
    assert J.variants_tried(data, "brk") == 1 and J.variants_tried(data, "other") == 0
    row = json.loads((data / "research/jobs/variants.jsonl").read_text())
    assert row["family"] == "brk" and row["trades"] == v["trades"] and 0 <= row["p"] <= 1
    assert J.step(root, data, cache) is None                    # answered: nothing more to do
    # editing the file runs it again
    (root / "control/jobs/j1.yaml").write_text(yaml.safe_dump({"job": "backtest", "strategies": ["brk@v1"], "periods": [PERIOD]}))
    assert J.step(root, data, cache) == "job j1 done: 1 runs"


def test_a_sweep_keeps_each_variants_daily_r_for_the_luck_bootstrap(tmp_path, m1, monkeypatch):
    from tradelab.evolver.score import cell_series
    from tradelab.research import luck
    per = "2026-01-12..2026-02-28"
    monkeypatch.setattr(luck, "PERIODS", ("5Y", per))           # the test's period stands in for a luck period
    root = job_repo(tmp_path, {"job": "sweep", "question": "which rr?", "strategies": ["brk@v1"], "periods": [PERIOD],
                               "params": {"rr": [1.5, 2.5, 3.0]}})
    data, cache = tmp_path / "data", BarCache(tmp_path / "bars", Source(m1))
    assert J.step(root, data, cache) == "job j1 done: 3 runs"
    st = J.load_state(data)["j1"]
    assert all("daily" not in r for r in st["runs"].values())  # the state keeps no daily R once the job is done
    files = list((data / "research/jobs/daily").glob("j1-*.json"))
    assert [f.name for f in files] == [f"j1-{st['hash']}.json"]
    got = J.variant_series(data, per)
    assert sorted(got) == [f"j1-{st['hash']}:brk@v1|rr=2.5", f"j1-{st['hash']}:brk@v1|rr=3.0"]   # base: the version
    fam, days, r = got[f"j1-{st['hash']}:brk@v1|rr=2.5"]
    direct = backtest(J.parse(root, root / "control/jobs/j1.yaml").docs[("brk@v1", "rr=2.5")], "EURUSD", "M15",
                      datetime(2026, 1, 12, tzinfo=UTC), datetime(2026, 2, 28, tzinfo=UTC), cache=cache)
    want = cell_series(direct)
    assert fam == "brk" and days == list(want) and r == [round(v, 4) for v in want.values()]
    assert abs(sum(r) - st["runs"][f"brk@v1|rr=2.5|EURUSD|M15|{per}"]["r"]) < 1e-3
    assert J.variant_series(data, "10Y") == {}


def test_a_jobs_variants_on_other_periods_keep_no_daily_r(tmp_path, m1):
    root = job_repo(tmp_path, {"job": "sweep", "question": "which rr?", "strategies": ["brk@v1"], "periods": [PERIOD],
                               "params": {"rr": [2.5]}})
    data, cache = tmp_path / "data", BarCache(tmp_path / "bars", Source(m1))
    J.step(root, data, cache)
    assert not (data / "research/jobs/daily").exists()


def test_a_filter_job_runs_each_filter_kept_and_removed_beside_the_base(tmp_path, m1):
    # PLAN direction 1 (2026-10-06): do the level and trend detectors make our other strategies better?
    root = job_repo(tmp_path, {"job": "filter", "question": "trend agrees?", "strategies": ["brk@v1"], "periods": [PERIOD],
                               "indicators": {"st": {"fn": "structure", "swing": 3, "tf": "H1"}},
                               "filters": {"trend": {"long": "st.dir == 1", "short": "st.dir == -1"}}})
    job = J.parse(root, root / "control/jobs/j1.yaml")
    plus = job.docs[("brk@v1", "+trend")]
    assert plus["market"]["context_timeframes"] == ["H1"] and "st" in plus["indicators"]
    assert plus["filters"]["long"] == [{"name": "job_trend", "when": "st.dir == 1"}]
    assert job.docs[("brk@v1", "-trend")]["filters"]["short"] == [{"name": "job_trend", "when": "not (st.dir == -1)"}]
    assert "st" not in (job.docs[("brk@v1", "base")].get("indicators") or {})         # the version itself, untouched
    data, cache = tmp_path / "data", BarCache(tmp_path / "bars", Source(m1))
    assert J.step(root, data, cache) == "job j1 done: 3 runs"
    runs = J.load_state(data)["j1"]["runs"]
    base, kept, gone = (runs[f"brk@v1|{v}|EURUSD|M15|2026-01-12..2026-02-28"] for v in ("base", "+trend", "-trend"))
    assert kept["trades"] > 0 and gone["trades"] > 0 and kept["trades"] < base["trades"]
    assert J.variants_tried(data, "brk") == 1                                         # + counted, - is the same split
    md = (root / "results/jobs/j1.md").read_text(encoding="utf-8")
    assert "# JOB j1 | filter" in md and "| +trend |" in md and "| -trend |" in md and "the trades it removes" in md


def test_a_placebo_job_pairs_each_trade_with_its_flip_and_draws_the_direction(tmp_path, m1):
    # tools audit A-26: does the version's direction beat a coin at the same moments and distances?
    root = job_repo(tmp_path, {"job": "placebo", "question": "direction or timing?", "strategies": ["brk@v1"],
                               "periods": [PERIOD], "draws": 500})
    job = J.parse(root, root / "control/jobs/j1.yaml")
    assert job.draws == 500 and set(v for (_, v) in job.docs) == {"base", "flip"}
    data, cache = tmp_path / "data", BarCache(tmp_path / "bars", Source(m1))
    assert J.step(root, data, cache) == "job j1 done: 2 runs"
    runs = J.load_state(data)["j1"]["runs"]
    base, fl = (runs[f"brk@v1|{v}|EURUSD|M15|2026-01-12..2026-02-28"] for v in ("base", "flip"))
    assert base["trades"] > 0 and len(base["log"]) == base["trades"] and len(fl["log"]) == fl["trades"]
    pairs, only_a, only_b = J.placebo_pairs(job, runs, "brk@v1", "2026-01-12..2026-02-28")
    assert pairs and len(pairs) + only_a == base["trades"] and len(pairs) + only_b == fl["trades"]
    md = (root / "results/jobs/j1.md").read_text(encoding="utf-8")
    assert "# JOB j1 | placebo" in md and "## Placebo: the direction drawn at random (500 draws" in md
    assert "beats the placebo" in md or "no better than a random direction" in md
    assert J.variants_tried(data) == 0                                     # a test of the version, not a variant
    (root / "control/jobs/j1.yaml").write_text(yaml.safe_dump({"job": "backtest", "strategies": ["brk@v1"],
                                                               "periods": [PERIOD], "draws": 500}))
    with pytest.raises(J.JobError, match="draws: belongs to a placebo job"):
        J.parse(root, root / "control/jobs/j1.yaml")


def test_a_timing_placebo_job_runs_an_anytime_twin_and_ranks_the_version_among_any_moments(tmp_path, m1):
    # tools audit A-32: a long-only version in a rising market beats the direction placebo by the drift alone
    root = job_repo(tmp_path, {"job": "placebo", "strategies": ["brk@v1"], "periods": [PERIOD], "draws": 300,
                               "timing": True})
    job = J.parse(root, root / "control/jobs/j1.yaml")
    sides = [x for x in ("long", "short") if isinstance(yaml.safe_load(
        (root / "strategies/brk/v1.tsf.yaml").read_text())["open"].get(x), dict)]
    twins = {"anytime"} if len(sides) == 1 else {f"anytime_{x}" for x in sides}
    assert job.timing and set(v for (_, v) in job.docs) == {"base", "flip"} | twins
    data, cache = tmp_path / "data", BarCache(tmp_path / "bars", Source(m1))
    assert J.step(root, data, cache) == f"job j1 done: {2 + len(twins)} runs"
    runs = J.load_state(data)["j1"]["runs"]
    base = runs["brk@v1|base|EURUSD|M15|2026-01-12..2026-02-28"]
    pooled = sum(runs[f"brk@v1|{v}|EURUSD|M15|2026-01-12..2026-02-28"]["trades"] for v in twins)
    assert pooled > base["trades"] > 0                                    # any moment trades more often
    real, pool = J.timing_samples(job, runs, "brk@v1", "2026-01-12..2026-02-28")
    assert sum(map(len, real.values())) == base["trades"] and sum(map(len, pool.values())) == pooled
    md = (root / "results/jobs/j1.md").read_text(encoding="utf-8")
    assert "## Timing: the version against entries at any moment" in md and "| brk@v1 (timing) |" in md
    (root / "control/jobs/j1.yaml").write_text(yaml.safe_dump({"job": "backtest", "strategies": ["brk@v1"], "timing": True}))
    with pytest.raises(J.JobError, match="timing: belongs to a placebo job"):
        J.parse(root, root / "control/jobs/j1.yaml")


def test_a_level_stop_puts_the_timing_placebo_on_the_versions_median_risk():
    # 2026-10-16: keltner_d1_trend's stop is the daily mid-line; its anytime twin entered beside it with a tiny 1R and
    # won or lost tens of R (USDJPY +3.25R a trade), so its timing p meant nothing. One unit: R x 1R / median real 1R.
    from types import SimpleNamespace
    assert J.level_stop({"close": {"stop_loss": {"price": "kc.mid"}}})
    assert J.level_stop({"close": {"stop_loss": {"atr": 2}}, "overrides": {"X": {"close": {"stop_loss": {"price": "lo"}}}}})
    assert not J.level_stop({"close": {"stop_loss": {"pips": 20}}})
    runs_ = [SimpleNamespace(strategy="s@v1", symbol="EURUSD", tf="H4", period="5Y")]
    runs = {"s@v1|base|EURUSD|H4|5Y": {"log": [["t1", 1.0, "long", 0.01], ["t2", -1.0, "long", 0.03]]},
            "s@v1|anytime|EURUSD|H4|5Y": {"log": [["t3", 40.0, "long", 0.0005], ["t4", -1.0, "long", 0.02]]}}
    twin = {"close": {"stop_loss": {"price": "kc.mid"}}, "open": {"long": {"trigger": "true"}}}
    job = SimpleNamespace(docs={("s@v1", "base"): {}, ("s@v1", "anytime"): twin}, runs=runs_)
    real, pool = J.timing_samples(job, runs, "s@v1", "5Y")
    assert real["EURUSD H4"] == pytest.approx([0.5, -1.5]) and pool["EURUSD H4"] == pytest.approx([1.0, -1.0])
    job.docs[("s@v1", "anytime")] = {"close": {"stop_loss": {"atr": 2}}, "open": {"long": {"trigger": "true"}}}
    real, pool = J.timing_samples(job, runs, "s@v1", "5Y")                     # an ATR stop: R is already one unit
    assert real["EURUSD H4"] == [1.0, -1.0] and pool["EURUSD H4"] == [40.0, -1.0]
    runs["s@v1|base|EURUSD|H4|5Y"]["log"][0] = ["t1", 1.0, "long"]           # an old log without 1R: as it was
    job.docs[("s@v1", "anytime")] = twin
    assert J.timing_samples(job, runs, "s@v1", "5Y")[1]["EURUSD H4"] == [40.0, -1.0]


def test_the_anytime_twin_frees_every_trigger_and_keeps_the_rest():
    doc = {"filters": [{"name": "up", "when": "close > ema"}], "close": {"stop_loss": {"atr": 2}},
           "open": {"long": {"stages": [{"name": "a", "when": "x"}], "order": {"type": "stop", "price": "high"}},
                    "short": {"mirror_of": "long"}, "max_per_day": 1},
           "overrides": {"XAUUSD": {"open": {"long": {"trigger": "y"}}}, "@H1": {"params": {"a": 1}}}}
    t = J.anytime(doc)
    assert t["open"]["long"] == {"trigger": "true", "order": {"type": "market"}}
    assert t["open"]["short"] == {"mirror_of": "long"} and t["open"]["max_per_day"] == 1
    two = J.anytime({"open": {"long": {"trigger": "a"}, "short": {"trigger": "b"}}}, "short")["open"]
    assert two["long"]["trigger"] == "false" and two["short"]["trigger"] == "true"
    assert t["overrides"]["XAUUSD"]["open"]["long"]["trigger"] == "true"
    assert t["filters"] == doc["filters"] and t["close"] == doc["close"]
    assert doc["open"]["long"]["stages"]                                   # the version itself, untouched


def test_a_filter_with_an_override_list_holds_on_its_tracks_too():
    d = {"filters": [{"name": "a", "when": "x"}], "overrides": {"XAUUSD": {"filters": ["y"]}, "@H1": {"params": {}}}}
    J._add_filter(d, "long", {"name": "job_f", "when": "z"})
    assert d["filters"] == {"both": [{"name": "a", "when": "x"}], "long": [{"name": "job_f", "when": "z"}]}
    assert d["overrides"]["XAUUSD"]["filters"] == {"both": ["y"], "long": [{"name": "job_f", "when": "z"}]}
    assert "filters" not in d["overrides"]["@H1"]


def test_a_cost_stress_job_runs_with_higher_costs_only(tmp_path, m1):
    # tools audit A-25: rerun a version at the Trader's recorded slippage; the swaps and hourly spreads stay
    root = job_repo(tmp_path, {"job": "backtest", "strategies": ["brk@v1"], "periods": [PERIOD],
                               "costs": {"EURUSD": {"slippage": 0.0005}}})
    data, cache = tmp_path / "data", BarCache(tmp_path / "bars", Source(m1))
    assert J.step(root, data, cache) == "job j1 done: 1 runs"
    run = J.load_state(data)["j1"]["runs"]["brk@v1|base|EURUSD|M15|2026-01-12..2026-02-28"]
    a, b = datetime(2026, 1, 12, tzinfo=UTC), datetime(2026, 2, 28, tzinfo=UTC)
    plain = backtest(root / "strategies/brk/v1.tsf.yaml", "EURUSD", "M15", a, b, cache=cache)
    assert run["trades"] > 0 and plain["trades"] > 0 and run["r"] < plain["r"]   # (a fill past its stop is skipped)
    assert run["stress"] == {"slippage": 0.0005} and "stress" not in plain
    same = backtest(root / "strategies/brk/v1.tsf.yaml", "EURUSD", "M15", a, b, cache=cache,
                    costs={"EURUSD": {"slippage": costs_for("EURUSD").slippage}})
    assert same["r"] == pytest.approx(plain["r"])              # the model's own values: the same result
    assert "costs stressed (over config/costs.yaml): EURUSD slippage 0.0005" in (root / "results/jobs/j1.md").read_text()


def test_a_job_pauses_between_runs_and_resumes(tmp_path, m1):
    root = job_repo(tmp_path, {"job": "sweep", "strategies": ["brk@v1"], "periods": [PERIOD], "params": {"rr": [2.0, 3.0]}})
    data, cache = tmp_path / "data", BarCache(tmp_path / "bars", Source(m1))
    stop = threading.Event()
    calls = []

    def progress(jid, x):
        calls.append(x)
        if len(calls) == 2:
            stop.set()
    assert J.step(root, data, cache, stop, progress).startswith("job j1 paused at run 3/3")
    assert len(J.load_state(data)["j1"]["runs"]) == 2 and J.pending(root, data)
    assert J.step(root, data, cache) == "job j1 done: 3 runs"


@pytest.mark.parametrize("job, reason", [
    ({"job": "walkforward", "strategies": ["brk@v1"]}, "not built yet"),
    ({"job": "fly", "strategies": ["brk@v1"]}, "must be one of"),
    ({"job": "backtest", "strategies": ["nope@v1"]}, "no file"),
    ({"job": "sweep", "strategies": ["brk@v1"], "params": {"rr": [2.0]}, "symbols": ["XAUUSD"]}, "can't run on symbols XAUUSD"),
    ({"job": "backtest", "strategies": ["brk@v1"], "timeframes": ["D1"]}, "can't run on timeframes D1"),
    ({"job": "backtest", "strategies": ["brk@v1"], "periods": [{"from": "2025-01-01", "to": "2099-01-01"}]}, "holdout"),
    ({"job": "backtest", "strategies": ["brk@v1"], "periods": ["2Y"]}, "must be one of"),
    ({"job": "backtest", "strategies": ["brk@v1"], "params": {"rr": [2]}}, "only a sweep"),
    ({"job": "sweep", "strategies": ["brk@v1"], "params": {"rr": [5]}}, "outside its evolution.tune"),
    ({"job": "sweep", "strategies": ["brk@v1"], "params": {"rr": [1.7]}}, "outside its evolution.tune"),
    ({"job": "sweep", "strategies": ["brk@v1"], "params": {"atr": [3]}}, "not in brk@v1's evolution.tune"),
    ({"job": "backtest", "strategies": ["brk@v1"], "colour": "red"}, "unknown keys: colour"),
    ({"job": "backtest", "strategies": ["brk@v1"], "costs": {"EURUSD": {"slippage": 0.0}}}, "below the model"),
    ({"job": "backtest", "strategies": ["brk@v1"], "costs": {"EURUSD": {"swap": 1}}}, "unknown swap"),
    ({"job": "backtest", "strategies": ["brk@v1"], "costs": {"NAS100": {"slippage": 7}}}, "not a symbol this job runs"),
    ({"job": "backtest", "strategies": ["brk@v1"], "costs": {"EURUSD": {"slippage": "lots"}}}, "must be a number"),
    ({"job": "backtest", "strategies": ["brk@v1"], "filters": {"f": "close > open"}}, "belong to a filter job"),
    ({"job": "filter", "strategies": ["brk@v1"]}, "for a filter job"),
    ({"job": "filter", "strategies": ["brk@v1"], "filters": {"f": "close >> open"}}, "filters: f on brk@v1"),
    ({"job": "filter", "strategies": ["brk@v1"], "filters": {"f": "nope.dir == 1"}}, "filters: f on brk@v1"),
    ({"job": "filter", "strategies": ["brk@v1"], "indicators": {"atr": {"fn": "atr"}}, "filters": {"f": "atr > 0"}},
     "already exists"),
    ({"job": "filter", "strategies": ["brk@v1"], "filters": {"Bad Name": "close > open"}}, "a short name"),
    ({"job": "sweep", "strategies": ["brk@v1"], "periods": ["1Y", "3Y", "5Y", "10Y"],
      "params": {"rr": [1.0, 1.5, 2.0, 2.5, 3.0]}, "timeframes": ["M15"]}, None),
])
def test_a_bad_job_is_refused_with_its_reason(tmp_path, job, reason):
    root = job_repo(tmp_path, job)
    if reason is None:                                          # a big but valid one parses
        assert len(J.parse(root, root / "control/jobs/j1.yaml").runs) == 5 * 4
        return
    with pytest.raises(J.JobError, match=reason):
        J.parse(root, root / "control/jobs/j1.yaml")
    data = tmp_path / "data"
    assert J.step(root, data, None).startswith("job j1 refused:")
    assert "REFUSED" in (root / "results/jobs/j1.md").read_text() and J.step(root, data, None) is None


def test_a_refusal_is_retried_on_new_code(tmp_path, monkeypatch):
    root = job_repo(tmp_path, {"job": "teleport", "strategies": ["brk@v1"]})
    data = tmp_path / "data"
    monkeypatch.setattr(J, "_CODE", {str(root): "old"})
    assert J.step(root, data, None).startswith("job j1 refused:") and not J.pending(root, data)
    monkeypatch.setattr(J, "_CODE", {str(root): "new"})        # the workers restarted on code that may know the kind
    assert [p.stem for p in J.pending(root, data)] == ["j1"]


def test_a_role_alone_sweeps_on_its_default_range(tmp_path):
    from tradelab.strategy.params import default_range
    root = job_repo(tmp_path, {"job": "sweep", "strategies": ["brk@v1"], "params": {"rr": [1.0]}})
    p = root / "strategies/brk/v1.tsf.yaml"
    doc = yaml.safe_load(p.read_text())
    doc["evolution"]["tune"] = {"rr": {"role": "target"}}          # a role alone: the evolver's default range
    p.write_text(yaml.safe_dump(doc))
    rng = default_range(1.5)
    on, off = rng["min"] + rng["step"], rng["max"] + rng["step"]
    (root / "control/jobs/j1.yaml").write_text(yaml.safe_dump({"job": "sweep", "strategies": ["brk@v1"], "params": {"rr": [on]}}))
    assert J.parse(root, root / "control/jobs/j1.yaml").runs
    (root / "control/jobs/j1.yaml").write_text(yaml.safe_dump({"job": "sweep", "strategies": ["brk@v1"], "params": {"rr": [off]}}))
    with pytest.raises(J.JobError, match="outside its evolution.tune"):
        J.parse(root, root / "control/jobs/j1.yaml")


def test_too_many_runs_are_refused(tmp_path, monkeypatch):
    monkeypatch.setattr(J, "MAX_RUNS", 3)
    root = job_repo(tmp_path, {"job": "sweep", "strategies": ["brk@v1"], "params": {"rr": [1.0, 2.0, 3.0]}})
    with pytest.raises(J.JobError, match="at most 3"):
        J.parse(root, root / "control/jobs/j1.yaml")


def test_a_sweep_value_holds_in_the_overrides_too():
    doc = {"params": {"rr": 2}, "overrides": {"@H1": {"params": {"rr": 2.5}}, "XAUUSD": {"session": {}}}}
    v = J.variant_doc(doc, {"rr": 3})
    assert v["params"]["rr"] == 3 and v["overrides"]["@H1"]["params"]["rr"] == 3 and doc["params"]["rr"] == 2
    assert J.allowed(15, {"choices": [5, 15, 30]}) and not J.allowed(10, {"choices": [5, 15, 30]})
    assert J.allowed(0.075, {"min": 0.0, "max": 0.2, "step": 0.025}) and not J.allowed(0.07, {"min": 0.0, "max": 0.2, "step": 0.025})


def test_a_filter_job_may_run_on_new_markets(tmp_path):
    root = job_repo(tmp_path, {"job": "filter", "strategies": ["brk@v1"], "symbols": ["GBPUSD"],
                               "filters": {"up": "close > open"}})
    job = J.parse(root, root / "control/jobs/j1.yaml")
    assert job.runs and {r.symbol for r in job.runs} == {"GBPUSD"}


def test_a_sweep_refuses_holds_past_max_hold():
    doc = {"market": {"timeframes": ["M5"]}, "session": {"max_hold": "25m"},
           "close": {"time_exit_bars": "$hold_bars"}, "params": {"hold_bars": 5}}
    assert J._past_max_hold(doc, "hold_bars", 6) and not J._past_max_hold(doc, "hold_bars", 5)
    assert not J._past_max_hold(doc, "stop_pips", 60)                 # not the time exit
    doc["session"]["max_hold"] = "40m"
    assert not J._past_max_hold(doc, "hold_bars", 8) and J._past_max_hold(doc, "hold_bars", 9)


# ---------------- in the reports ----------------
def test_the_brief_and_health_show_jobs_and_the_bar_cache(tmp_path, m1):
    from tradelab.analyzer import jobs as report
    root = job_repo(tmp_path, {"job": "backtest", "strategies": ["brk@v1"], "periods": [PERIOD]})
    (root / "control/jobs/bad.yaml").write_text("job: fly\n")
    data = tmp_path / "data"
    cache = BarCache(tmp_path / "bars", Source(m1))
    J.step(root, data, cache)
    J.step(root, data, cache)
    now = datetime.now(UTC)
    j = report.status(root, data, now - timedelta(hours=4), now + timedelta(minutes=1))
    assert j["done"] == ["j1"] and j["refused"] == ["bad"] and j["waiting"] == 0
    line = report.brief_line(j)
    assert line.startswith("JOBS    done j1 | refused bad | waiting 0 | running -")
    assert any(w.startswith("job refused bad: job: must be one of") for w in j["why"])
    bars = {"EURUSD": {"until": "2026-09-30T10:00:00+00:00", "lag_s": 3 * 3600, "stale": True},
            "BTCUSD": {"until": "2026-09-30T12:58:00+00:00", "lag_s": 120, "stale": False}}
    h = report.health_lines(bars, {"last_run": "2026-09-30T12:58:10+00:00",
                                   "symbols": {"EURUSD": {"error": "OSError: x"}}})
    assert "## BAR DATA" in h[1] and "(through the Trader) | failed: EURUSD" in h[2]
    assert h[3] == "EURUSD 3.0h STALE | BTCUSD 2m" and h[4] == "stale: EURUSD"


def test_a_backtest_job_tries_a_version_on_new_markets(tmp_path):
    """INVENTOR.md (owner, 2026-10-07): a rule on new markets is a research job first, not a new family."""
    root = job_repo(tmp_path, {"job": "backtest", "strategies": ["brk@v1"], "symbols": ["XAUUSD"], "timeframes": ["H1"]})
    job = J.parse(root, root / "control/jobs/j1.yaml")
    assert {(r.symbol, r.tf) for r in job.runs} == {("XAUUSD", "H1")}
    (root / "control" / "symbols.yaml").write_text("active: [EURUSD, GBPUSD]\n")
    with pytest.raises(J.JobError, match="can't run on symbols XAUUSD"):          # only an active symbol
        J.parse(root, root / "control/jobs/j1.yaml")


def test_a_metalabel_job_keeps_each_trades_features_and_judges_the_model(tmp_path, m1):
    # T-79: a second, shallow model learns which of the version's trades to skip, judged out of sample
    root = job_repo(tmp_path, {"job": "metalabel", "question": "can a model skip the losers?", "strategies": ["brk@v1"],
                               "periods": [PERIOD]})
    job = J.parse(root, root / "control/jobs/j1.yaml")
    assert set(v for (_, v) in job.docs) == {"base"} and J.unit(job, job.runs[0])[5] == {"features": True}
    data, cache = tmp_path / "data", BarCache(tmp_path / "bars", Source(m1))
    assert J.step(root, data, cache) == "job j1 done: 1 runs"
    rec = J.load_state(data)["j1"]
    log_ = rec["runs"]["brk@v1|base|EURUSD|M15|2026-01-12..2026-02-28"]["log"]
    assert log_ and all(len(x) == 4 and (x[3] is None or len(x[3]) == 9) for x in log_)
    assert any(x[3] is not None for x in log_)
    m = rec["metalabel"]["brk@v1|2026-01-12..2026-02-28"]
    assert m["n"] + m["no_features"] == len(log_) and m["kept"]["n"] + m["skipped"]["n"] == m["n"]
    if m["kept"]["n"] and m["kept"]["mean"] <= 0:                          # the synthetic breakout loses: whatever
        assert not m["verdict"].startswith("helps")                         # it skips, a loser isn't helped
    md = (root / "results/jobs/j1.md").read_text(encoding="utf-8")
    assert "# JOB j1 | metalabel" in md and "## Meta-label model: out of sample" in md
    row = json.loads((data / "research/jobs/variants.jsonl").read_text())
    assert row["variant"] == "+meta" and row["trades"] == m["kept"]["n"]


def test_a_metalabel_verdict_needs_the_skipped_trades_to_lose_beyond_the_noise():
    from .test_metalabel import synthetic
    a, b = datetime(2018, 1, 1, tzinfo=UTC), datetime(2024, 1, 1, tzinfo=UTC)
    for edge, verdict in ((True, "helps: the skipped trades lose, on most paths"), (False, "no help")):
        job = J.Job("m", "metalabel", "", "h", [J.Run("x@v1", "base", "XAUUSD", "H1", "6Y", a, b)])
        log_ = [[t["open"], t["exit"], t["r"], t["x"]] for t in synthetic(edge=edge)]
        res = J.metalabel_results(ROOT, job, {"runs": {job.runs[0].key: {"log": log_}}})["x@v1|6Y"]
        assert res["verdict"].startswith(verdict) and res["n"] == 900
        assert res["kept"]["n"] + res["skipped"]["n"] == 900
    # a losing version: the model skips most of its trades and they lose, but what it keeps doesn't earn
    log_ = [[t["open"], t["exit"], t["r"] - 0.8, t["x"]] for t in synthetic()]
    res = J.metalabel_results(ROOT, job, {"runs": {job.runs[0].key: {"log": log_}}})["x@v1|6Y"]
    assert res["verdict"].startswith("no help") and res["skipped"]["mean"] < 0


def test_a_sweeps_answer_shows_each_variants_swing_score(tmp_path, m1):
    # Inventor, 2026-10-16: a filter or sweep was judged by hand from means; the switch compares swing scores
    from tradelab.evolver.score import cell_series, score
    root = job_repo(tmp_path, {"job": "sweep", "question": "which rr?", "strategies": ["brk@v1"], "periods": [PERIOD],
                               "params": {"rr": [1.5, 2.5]}})
    data, cache = tmp_path / "data", BarCache(tmp_path / "bars", Source(m1))
    J.step(root, data, cache)
    st = J.load_state(data)["j1"]
    per = "2026-01-12..2026-02-28"
    direct = backtest(root / "strategies/brk/v1.tsf.yaml", "EURUSD", "M15", datetime(2026, 1, 12, tzinfo=UTC),
                      datetime(2026, 2, 28, tzinfo=UTC), cache=cache)
    want = round(score(cell_series(direct)), 2)
    assert st["scores"][f"brk@v1|base|{per}"] == want and f"brk@v1|rr=2.5|{per}" in st["scores"]
    assert all("daily" not in r for r in st["runs"].values())
    md = (root / "results/jobs/j1.md").read_text(encoding="utf-8")
    assert "| mean R/tr ±90% | score | note |" in md
    assert any(ln.startswith("| brk@v1 | base (rr=") and f"| {want:+.2f} |" in ln for ln in md.splitlines())


def test_a_twin_with_the_very_same_trades_is_not_measurable():
    # 2026-10-16: tokyo_fix_gotobi sells at 09:55 in a 09:55-10:00 window; its anytime twin is itself (p 1.000)
    same = {"n": 813, "pool": 813, "real": 0.116, "anytime": 0.116, "p": 1.0}
    assert J._timing_verdict(same) == J.SAME_TRADES
    assert J._timing_verdict(same | {"pool": 2000, "anytime": 0.05}) == "no better than any moment its filters allow"
