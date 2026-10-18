"""T-159: the execution job (research/execution.py): a version against its limit-entry variants, paired by signal,
counted as trials, and results/EXECUTION.md."""
import json
from datetime import datetime, timezone
from pathlib import Path

import pytest
import yaml

from tradelab.backtest.run import backtest
from tradelab.market.bar_cache import BarCache
from tradelab.research import execution as X
from tradelab.research import jobs as J

from .test_backtest import Source, real_like
from .test_jobs import PERIOD, job_repo

UTC = timezone.utc
PER = "2026-01-12..2026-02-28"


@pytest.fixture(scope="module")
def m1():
    return real_like(55, 5)                              # EURUSD M1 from 2026-01-05, ~8 weeks


def _job(**orders):
    return {"job": "execution", "question": "cheaper entry?", "strategies": ["brk@v1"], "periods": [PERIOD],
            **({"orders": orders} if orders else {})}


# ---------------- the variants ----------------
def test_the_default_grid_is_two_offsets_two_waits_and_both_fallbacks():
    g = X.grid(None)
    assert len(g) == 8 and {"offset_ticks": 0, "wait_bars": 1, "then": "market"} in g
    assert [X.label(o) for o in X.grid({"offset_ticks": 3, "wait_bars": [2], "then": ["skip"]})] == ["limit 3t 2b skip"]


@pytest.mark.parametrize("orders, reason", [
    ({"offset": [1]}, "unknown offset"),
    ({"offset_ticks": [-1]}, "offset_ticks: whole numbers from 0 to 50"),
    ({"wait_bars": [0]}, "wait_bars: whole numbers from 1 to 20"),
    ({"wait_bars": [1.5]}, "wait_bars: whole numbers"),
    ({"then": ["cancel"]}, "then: market or skip"),
    ([1, 2], "orders: {offset_ticks"),
])
def test_a_bad_grid_is_refused(orders, reason):
    with pytest.raises(X.ExecutionError, match=reason):
        X.grid(orders)


def test_every_entry_becomes_the_limit_in_the_overrides_too():
    doc = {"open": {"long": {"trigger": "a", "order": {"type": "market"}}, "short": {"trigger": "b"}},
           "overrides": {"XAUUSD": {"open": {"long": {"trigger": "c"}}}, "NAS100": {"params": {"x": 1}}}}
    o = {"offset_ticks": 1, "wait_bars": 2, "then": "market"}
    d = X.entry_doc(doc, o)
    want = {"type": "limit", **o}
    assert d["open"]["long"]["order"] == want and d["open"]["short"]["order"] == want
    assert d["overrides"]["XAUUSD"]["open"]["long"]["order"] == want and "open" not in d["overrides"]["NAS100"]
    assert d["open"]["long"]["trigger"] == "a" and doc["open"]["long"]["order"] == {"type": "market"}   # a copy


@pytest.mark.parametrize("open_, reason", [
    ({"long": {"trigger": "x", "order": {"type": "stop", "price": "high"}}}, "a stop order already"),
    ({"long": {"trigger": "x"}, "short": {"mirror_of": "long"}}, "mirror_of"),
])
def test_a_version_without_market_entries_is_refused(open_, reason):
    with pytest.raises(X.ExecutionError, match=reason):
        X.variants("x@v1", {"open": open_}, None, "EURUSD", "M15")


# ---------------- pairing by signal ----------------
class _Job:
    def __init__(self, runs):
        self.runs = runs


def test_a_variants_trades_pair_with_the_versions_by_signal():
    r = J.Run("s@v1", "base", "EURUSD", "M15", PER, datetime(2026, 1, 12, tzinfo=UTC), datetime(2026, 2, 28, tzinfo=UTC))
    v = J.Run("s@v1", "limit 0t 1b skip", "EURUSD", "M15", PER, r.start, r.end)
    runs = {r.key: {"log": [["a", "long", 1.0], ["b", "short", -1.0], ["c", "long", 2.0]]},
            v.key: {"log": [["a", "long", 1.1], ["b", "short", -0.9], ["d", "long", 0.5]],
                    "passive": {"filled": 2, "to_market": 0, "missed": 4}}}
    got = X.compare(_Job([r, v]), runs, "s@v1", v.variant, PER)
    assert got["paired"] == 2 and got["saved"] == pytest.approx(0.1)
    assert got["missed"] == 1 and got["missed_mean"] == 2.0             # the breakout the limit never caught
    assert got["extra"] == 1 and got["extra_mean"] == 0.5
    assert got["limits"] == {"filled": 2, "to_market": 0, "missed": 4}


def test_the_best_entry_must_beat_the_versions_score_in_every_period():
    def row(v, per, score, n=150, r=10.0):
        return {"strategy": "s@v1", "variant": v, "period": per, "score": score, "trades": n, "r": r}
    rows = [row("base", "5Y", 2.0), row("base", "10Y", 2.0),
            row("a", "5Y", 2.5), row("a", "10Y", 1.9),                   # better on 5Y only
            row("b", "5Y", 2.2), row("b", "10Y", 2.3),
            row("c", "5Y", 3.0, 90), row("c", "10Y", 3.0)]                 # under 100 trades on 5Y
    assert X.best(rows) == {"s@v1": {"variant": "b", "gain": 0.2}}
    assert X.best(rows[:4]) == {"s@v1": {"variant": None, "gain": None}}
    rows[4:6] = [row("b", "5Y", 2.2, r=-1.0), row("b", "10Y", 2.3)]       # a losing total never wins
    assert X.best(rows) == {"s@v1": {"variant": None, "gain": None}}


def test_the_backtest_keeps_each_trades_signal_bar_on_request(tmp_path, m1):
    root = job_repo(tmp_path, _job())
    cache = BarCache(tmp_path / "bars", Source(m1))
    a, b = datetime(2026, 1, 12, tzinfo=UTC), datetime(2026, 2, 28, tzinfo=UTC)
    path = root / "strategies/brk/v1.tsf.yaml"
    plain, twin = backtest(path, "EURUSD", "M15", a, b, cache=cache), backtest(path, "EURUSD", "M15", a, b, cache=cache, twin=True)
    assert plain["trades_r"] == twin["trades_r"] and "signal" not in plain["trade_fields"]
    log_ = X.trade_log(twin)
    assert len(log_) == twin["trades"] > 0 and all(x[0] <= t[0] for x, t in zip(log_, twin["trade_log"]))
    assert X.trade_log(plain) == []


# ---------------- the job ----------------
def test_an_execution_job_runs_each_limit_beside_the_version_and_answers(tmp_path, m1):
    root = job_repo(tmp_path, _job(offset_ticks=[0], wait_bars=[1, 3], then=["market", "skip"]))
    data, cache = tmp_path / "data", BarCache(tmp_path / "bars", Source(m1))
    assert J.step(root, data, cache) == "job j1 done: 5 runs"
    st = J.load_state(data)["j1"]
    assert st["state"] == "done" and all("log" not in x and "daily" not in x for x in st["runs"].values())
    rows = {x["variant"]: x for x in st["execution"]["rows"]}
    assert list(rows) == ["base", "limit 0t 1b market", "limit 0t 1b skip", "limit 0t 3b market", "limit 0t 3b skip"]
    direct = backtest(root / "strategies/brk/v1.tsf.yaml", "EURUSD", "M15", datetime(2026, 1, 12, tzinfo=UTC),
                      datetime(2026, 2, 28, tzinfo=UTC), cache=cache)
    assert rows["base"]["trades"] == direct["trades"] > 0 and rows["base"]["r"] == pytest.approx(direct["r"])
    for v, x in rows.items():
        if v == "base":
            continue
        assert x["paired"] + x["missed"] == direct["trades"]             # every version trade is paired or missed
        assert x["paired"] + x["extra"] == x["trades"]
        assert x["score"] is not None and x["cost_r"] is None          # a limit pays no slippage: no model cost
    assert rows["base"]["cost_r"] > 0
    assert rows["limit 0t 1b market"]["limits"]["missed"] == 0            # a market fallback never skips
    assert rows["limit 0t 1b skip"]["limits"]["to_market"] == 0
    assert sum(rows["limit 0t 1b skip"]["limits"].values()) > 0
    assert st["execution"]["best"] == {"brk@v1": {"variant": None, "gain": None}}   # the version loses: nothing wins
    # each limit is a trial for the evolver's FDR; the version itself is not
    assert J.variants_tried(data, "brk") == 4
    md = (root / "results/jobs/j1.md").read_text(encoding="utf-8")
    assert "# JOB j1 | execution" in md and "## Execution: each limit entry" in md and "best for brk@v1: none" in md
    ex = (root / "results/EXECUTION.md").read_text(encoding="utf-8")
    assert "## brk@v1 (job j1," in ex and "| own (market) |" in ex and "| limit 0t 3b skip |" in ex
    assert "brk@v1:" in J.summary(root, J.parse(root, root / "control/jobs/j1.yaml"), st)


@pytest.mark.parametrize("job, reason", [
    ({"job": "sweep", "strategies": ["brk@v1"], "params": {"rr": [2.0]}, "orders": {"then": "skip"}},
     "orders: belongs to an execution job"),
    (_job(wait_bars=[30]), "wait_bars: whole numbers from 1 to 20"),
])
def test_a_bad_execution_job_is_refused(tmp_path, job, reason):
    root = job_repo(tmp_path, job)
    with pytest.raises(J.JobError, match=reason):
        J.parse(root, root / "control/jobs/j1.yaml")


def test_a_stop_entry_version_is_refused_as_a_job(tmp_path):
    root = job_repo(tmp_path, _job())
    p = root / "strategies/brk/v1.tsf.yaml"
    doc = yaml.safe_load(p.read_text())
    doc["open"]["long"]["order"] = {"type": "stop", "price": "high", "expire_bars": 2}
    p.write_text(yaml.safe_dump(doc))
    with pytest.raises(J.JobError, match="long entry is a stop order already"):
        J.parse(root, root / "control/jobs/j1.yaml")


# ---------------- results/EXECUTION.md ----------------
def test_the_report_shows_the_demos_measured_slippage_and_the_newest_job_only(tmp_path):
    root, data = tmp_path / "repo", tmp_path / "data"
    (root / "results/data").mkdir(parents=True)
    (root / "results/data/costs_measured.csv").write_text(
        "kind,symbol,type,hour,n,median,ci90_lo,ci90_hi,model,x_model,x_ci90_lo,x_ci90_hi,suggest_key,suggest_value\n"
        "slippage,NAS100,market,all,21,-0.1,-0.8,0.2,0.5,-0.2,,,,\n"
        "slippage,NAS100,market,9,3,4.5,,,0.5,9.0,,,,\n", encoding="utf-8")
    assert X.measured(root) == {"NAS100": {"n": "21", "median": "-0.1", "model": "0.5", "x_model": "-0.2"}}

    def rec(at, mean):
        base = {"strategy": "orb@v2", "variant": "base", "period": "10Y", "trades": 1676, "r": 1676 * mean,
                "mean": mean, "half": 0.05, "cost_r": 0.08, "score": 2.8, "symbols": ["NAS100"]}
        lim = base | {"variant": "limit 2t 1b market", "mean": mean + 0.02, "cost_r": None, "score": 3.1, "paired": 1600,
                      "saved": 0.03, "saved_half": 0.01, "missed": 76, "missed_mean": 0.4, "missed_half": 0.3,
                      "extra": 10, "extra_mean": 0.1, "limits": {"filled": 1500, "to_market": 176, "missed": 0}}
        return {"kind": "execution", "state": "done", "finished_at": at,
                "execution": {"rows": [base, lim], "best": {"orb@v2": {"variant": "limit 2t 1b market", "gain": 0.3}}}}
    (data / "research/jobs").mkdir(parents=True)
    (data / "research/jobs/state.json").write_text(json.dumps(
        {"old": rec("2026-10-17T10:00:00+00:00", 0.10), "new": rec("2026-10-18T10:00:00+00:00", 0.16),
         "sweep1": {"kind": "sweep", "state": "done"}}), encoding="utf-8")
    md = X.report(root, data).read_text(encoding="utf-8")
    assert md.count("## orb@v2") == 1 and "## orb@v2 (job new, 2026-10-18)" in md
    assert "NAS100 -0.1 vs 0.5 (x-0.20, n 21)" in md and "best: **limit 2t 1b market**" in md
    assert "| own (market) | 10Y | 1676 | +0.160 ±0.050 | +0.080 | +2.80 |" in md
    assert "| limit 2t 1b market | 10Y | 1676 | +0.180 ±0.050 | - | +3.10 | 1600 | +0.030 ±0.010 | 76 (+0.400) | 1500 / 176 / 0 |" in md


def test_the_report_says_when_no_job_answered(tmp_path):
    md = X.report(tmp_path / "repo", tmp_path / "data").read_text(encoding="utf-8")
    assert "No execution job answered yet." in md
