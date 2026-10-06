"""Research jobs and the Formationer's backtests run side by side (owner, 2026-10-06: up to 4 cores, like the
backfill and the evolver): the same numbers as one at a time, and one by one again when a process dies."""
import threading
from datetime import datetime, timezone

import pytest

from tradelab.evolver import pool
from tradelab.formations import run as frun
from tradelab.market.bar_cache import BarCache
from tradelab.research import jobs as J

from .test_backtest import Source, real_like
from .test_jobs import PERIOD, job_repo

UTC = timezone.utc


@pytest.fixture(scope="module")
def m1():
    return real_like(55, 5)


def _sweep(tmp_path):
    return job_repo(tmp_path, {"job": "sweep", "strategies": ["brk@v1"], "periods": [PERIOD],
                               "params": {"rr": [2.0, 3.0]}, "costs": {"EURUSD": {"slippage": 1.0}}})


def test_a_job_runs_side_by_side_with_the_numbers_of_one_at_a_time(tmp_path, m1, monkeypatch):
    cache = BarCache(tmp_path / "bars", Source(m1))
    one = _sweep(tmp_path / "a")
    assert J.step(one, tmp_path / "a" / "data", cache, workers=1) == "job j1 done: 3 runs"
    batches = []

    def fake_pool(units, n, root=None, data=None):           # the pool, in this process, with the test's bars
        from tradelab.backtest.run import backtest
        batches.append((len(units), n, [u[5] for u in units]))
        return [pool._one(backtest, cache, u) for u in units]
    monkeypatch.setattr(pool, "run", fake_pool)
    two = _sweep(tmp_path / "b")
    assert J.step(two, tmp_path / "b" / "data", cache, workers=2) == "job j1 done: 3 runs"
    assert [(k, n) for k, n, _ in batches] == [(2, 2)]           # 3 runs: 2 side by side, the last alone here
    assert batches[0][2][0] == {"costs": {"EURUSD": {"slippage": 1.0}}}  # the cost stress reaches each process
    a, b = J.load_state(tmp_path / "a" / "data")["j1"]["runs"], J.load_state(tmp_path / "b" / "data")["j1"]["runs"]
    assert a.keys() == b.keys() and all(a[k]["r"] == b[k]["r"] and a[k]["trades"] == b[k]["trades"] for k in a)


def test_a_job_whose_process_dies_goes_on_one_by_one(tmp_path, m1, monkeypatch):
    cache = BarCache(tmp_path / "bars", Source(m1))

    def broken(*a, **k):
        raise pool.BrokenProcessPool("a child died")
    monkeypatch.setattr(pool, "run", broken)
    root = _sweep(tmp_path)
    assert J.step(root, tmp_path / "data", cache, workers=4) == "job j1 done: 3 runs"
    assert all("error" not in r for r in J.load_state(tmp_path / "data")["j1"]["runs"].values())


def test_the_pool_passes_keyword_arguments_to_the_backtest():
    got = pool._one(lambda doc, s, tf, a, b, cache=None, **kw: {"kw": kw, "cache": cache}, "c",
                    ("d", "EURUSD", "M15", "2026-01-01T00:00:00+00:00", "2026-02-01T00:00:00+00:00", {"costs": {"x": 1}}))
    assert got[0] == "ok" and got[1] == {"kw": {"costs": {"x": 1}}, "cache": "c"}
    assert pool._one(lambda *a, cache=None: "five", None, ("d", "S", "M5", "2026-01-01", "2026-01-02"))[1] == "five"


def test_the_formationer_backtests_its_tracks_side_by_side(monkeypatch):
    f = {"id": "x", "name": "x", "market": {"symbols": ["EURUSD", "GBPUSD"], "timeframes": ["H1"]},
         "detect": {"long": "close > open"}, "claim": {"horizon": "4h", "direction": "with", "move_atr": 1.0}}
    a, b = datetime(2025, 1, 1, tzinfo=UTC), datetime(2026, 1, 1, tzinfo=UTC)
    seen = []

    def fake_pool(units, n, root=None, data=None):
        seen.append((n, [u[1] for u in units]))
        return [("ok", {"trades_r": [0.5, -0.2], "trades": 2, "trade_log": [["2025-03-01T10:00", "2025-03-01T12:00"]] * 2,
                        "trade_fields": ["open", "exit"]}, 0.1) for _ in units]
    monkeypatch.setattr(pool, "run", fake_pool)
    monkeypatch.setattr(frun, "_workers", lambda: 4)
    bt = frun.mini_backtest(f, [("EURUSD", "H1"), ("GBPUSD", "H1")], a, b, None, threading.Event())
    assert seen == [(4, ["EURUSD", "GBPUSD"])] and bt["rs"] == [0.5, -0.2] * 2

    def broken(*a_, **k):
        raise pool.BrokenProcessPool("a child died")
    monkeypatch.setattr(pool, "run", broken)
    called = []
    monkeypatch.setattr("tradelab.backtest.run.backtest",
                        lambda doc, s, tf, x, y, cache=None: called.append(s) or {"trades_r": [0.1], "trades": 1})
    bt = frun.mini_backtest(f, [("EURUSD", "H1"), ("GBPUSD", "H1")], a, b, None, threading.Event())
    assert called == ["EURUSD", "GBPUSD"] and bt["rs"] == [0.1, 0.1]           # one by one after the pool died
