"""Backfill queue, checkpoints and the bar cache (TODO.md Task 8), with a fake bar source and engine."""
import threading
import yaml
from datetime import datetime, timedelta, timezone
from pathlib import Path

from tradelab.broker.base import Bar
from tradelab.market.bar_cache import BarCache
from tradelab.research.backfill import NO_ENGINE, Backfill, Cell, data_warning, discover, is_proven, period_range
from tradelab.research.worker import ResearchWorker, read_status
from tradelab.sync.client import TraderUnreachable

ROOT = Path(__file__).resolve().parents[2]
UTC = timezone.utc
NOW = datetime(2026, 9, 29, 12, tzinfo=UTC)


class Source:
    name = "fake"

    def __init__(self):
        self.calls = []
        self.fail = None

    def fetch(self, symbol, tf, start, end):
        if self.fail:
            raise self.fail
        self.calls.append((symbol, tf, start, end))
        step = {"M1": 1, "M5": 5, "M15": 15, "H1": 60}.get(tf, 60)
        t, out = start, []
        while t < end:
            if t.weekday() < 5:
                out.append(Bar(t, 1.0, 1.1, 0.9, 1.05, 10))
            t += timedelta(minutes=step)
        return out


class Engine:
    """A fake backtester with the I-001 interface: warm-up bars first, then every timeframe + M1 per month."""
    def start(self, path, symbol, tf, start, end, warmup):
        assert all(b.time < start for bars in warmup.values() for b in bars)          # warm-up lies before the period
        return {"months": 0, "bars": 0, "warmup": {x: len(v) for x, v in warmup.items()}, "tfs": []}

    def run_month(self, state, bars):
        return {**state, "months": state["months"] + 1, "bars": state["bars"] + len(bars[state.get("tf", "M1")]),
                "tfs": sorted(bars)}

    def finish(self, state):
        return {"r": 1.5, "trades": state["months"], "pf": 1.2, "max_dd_r": 2.0, "sd_r": 1.0}


def mini_repo(tmp_path, versions=(("alpha", 1),)):
    for fam, v in versions:
        d = tmp_path / "strategies" / fam
        d.mkdir(parents=True, exist_ok=True)
        (d / f"v{v}.tsf.yaml").write_text(f"meta: {{id: {fam}, version: {v}}}\nmarket: {{symbols: [EURUSD], timeframes: [H1]}}\n")
    return tmp_path


def test_periods_are_full_months_ending_where_the_holdout_begins():
    assert period_range("1Y", NOW) == (datetime(2025, 3, 1, tzinfo=UTC), datetime(2026, 3, 1, tzinfo=UTC))
    assert period_range("3Y", NOW) == (datetime(2023, 3, 1, tzinfo=UTC), datetime(2026, 3, 1, tzinfo=UTC))
    assert period_range("5Y", NOW) == (datetime(2021, 3, 1, tzinfo=UTC), datetime(2026, 3, 1, tzinfo=UTC))
    assert period_range("10Y", NOW) == (datetime(2016, 3, 1, tzinfo=UTC), datetime(2026, 3, 1, tzinfo=UTC))
    assert period_range("HO", NOW) == (datetime(2026, 3, 1, tzinfo=UTC), datetime(2026, 9, 1, tzinfo=UTC))


def test_the_real_library_makes_a_grid():
    cells = discover(ROOT)
    assert cells and {c.period for c in cells} == {"1Y", "3Y", "5Y", "10Y"}
    assert any(c.row == "index_orb@v1" and c.symbol == "NAS100" for c in cells)


def test_only_active_symbols_are_backfilled(tmp_path):
    root = mini_repo(tmp_path)
    (root / "strategies/alpha/v1.tsf.yaml").write_text(
        "meta: {id: alpha, version: 1}\nmarket: {symbols: [EURUSD, US30], timeframes: [H1]}\n")
    assert {c.symbol for c in discover(root)} == {"EURUSD", "US30"}              # no policy: everything
    (root / "control").mkdir()
    (root / "control/symbols.yaml").write_text("active: [EURUSD, XAUUSD]\n")
    assert {c.symbol for c in discover(root)} == {"EURUSD"}
    policy = set(yaml.safe_load((ROOT / "control/symbols.yaml").read_text())["active"])
    assert {c.symbol for c in discover(ROOT)} <= policy                         # the real library: only the policy


def test_queue_order_1y_then_3y_new_versions_jump(tmp_path):
    root = mini_repo(tmp_path, [("alpha", 1), ("beta", 1)])
    bf = Backfill(root, tmp_path / "data", None)
    cells = discover(root)
    bf.note_new_versions(cells)
    q = bf.queue(NOW, cells)
    assert [c.period for c in q] == ["1Y", "1Y", "3Y", "3Y"]                  # 5Y and 10Y wait for a 3Y result
    # a new version appears later -> its 1Y cell goes first
    root = mini_repo(tmp_path, [("alpha", 2)])
    cells = discover(root)
    bf.note_new_versions(cells)
    q = bf.queue(NOW, cells)
    assert q[0].key == "alpha@v2|EURUSD|H1|1Y"
    # done cells leave the queue for good: no re-runs when months or years pass
    for c in cells:
        bf.entry(c).update(state="done", period_end=period_range(c.period, NOW)[1].isoformat())
    assert bf.queue(NOW, cells) == []
    assert bf.queue(datetime(2028, 1, 1, tzinfo=UTC), cells) == []
    bf.prioritize("beta@v1")
    assert bf.state["priority"][0] == "beta@v1"
    assert bf.grid(NOW)["priority"] == []              # every cell done: no "next" chip on the panel


def test_run_next_lifts_every_waiting_cell_of_the_row_not_only_its_1y(tmp_path):
    root = mini_repo(tmp_path, [("alpha", 1), ("beta", 1)])
    bf = Backfill(root, tmp_path / "data", None)
    cells = discover(root)
    for c in cells:
        if c.period == "1Y":
            bf.entry(c).update(state="done", period_end=period_range(c.period, NOW)[1].isoformat())
    bf.prioritize("beta@v1")
    q = bf.queue(NOW, cells)
    assert q[0].row == "beta@v1" and q[0].period == "3Y"
    assert bf.grid(NOW)["priority"] == ["beta@v1"]     # cells still waiting: the chip shows


def test_5y_and_10y_run_first_behind_a_promising_3y_the_rest_in_free_time(tmp_path):
    from tradelab.research.backfill import PROMISING_MIN_TRADES
    root = mini_repo(tmp_path, [("alpha", 1), ("beta", 1), ("gamma", 1), ("delta", 1)])
    bf = Backfill(root, tmp_path / "data", None)
    cells = discover(root)
    for c in cells:
        if c.period in ("1Y", "3Y"):
            bf.entry(c).update(state="done")
    enough = PROMISING_MIN_TRADES
    bf.entry(next(c for c in cells if c.row == "alpha@v1" and c.period == "3Y"))["summary"] = {"r": 4.0, "trades": enough}
    bf.entry(next(c for c in cells if c.row == "beta@v1" and c.period == "3Y"))["summary"] = {"r": -2.0, "trades": 200}
    bf.entry(next(c for c in cells if c.row == "gamma@v1" and c.period == "3Y"))["summary"] = {"r": 3.0, "trades": enough - 1}
    bf.entry(next(c for c in cells if c.row == "delta@v1" and c.period == "3Y"))["summary"] = {"r": -5.0, "trades": 300}
    bf.entry(next(c for c in cells if c.row == "delta@v1" and c.period == "1Y"))["summary"] = {"r": 2.0, "trades": 90}
    long = {c.row: bf.status(c, NOW) for c in cells if c.period == "10Y"}
    assert long == {"alpha@v1": "empty", "beta@v1": "empty", "gamma@v1": "empty", "delta@v1": "empty"}
    # owner, 2026-10-05: a positive 1Y or 3Y is promising (gamma: few trades; delta: only 1Y up); 2026-10-06: beta's
    # losing track runs too, last and only in the Lab's free time
    assert {c.row for c in cells if c.period == "10Y" and bf.spare(c)} == {"beta@v1"}
    q = [c.key for c in bf.queue(NOW, cells)]
    assert set(q[:6]) == {f"{r}@v1|EURUSD|H1|{p}" for r in ("alpha", "gamma", "delta") for p in ("5Y", "10Y")}
    assert q[6:] == ["beta@v1|EURUSD|H1|5Y", "beta@v1|EURUSD|H1|10Y"]
    beta5 = next(c for c in cells if c.row == "beta@v1" and c.period == "5Y")
    bf.entry(beta5).update(state="paused")
    assert bf.queue(NOW, cells)[6] == beta5                        # it resumes first of the spare cells, after the others
    bf.entry(next(c for c in cells if c.row == "alpha@v1" and c.period == "3Y"))["state"] = "running"
    assert bf.status(next(c for c in cells if c.row == "alpha@v1" and c.period == "5Y"), NOW) == "held"
    grid = bf.grid(NOW)
    assert grid["periods"] == ["1Y", "3Y", "5Y", "10Y"]


def test_failed_cell_retried_once_then_waits(tmp_path):
    root = mini_repo(tmp_path)
    bf = Backfill(root, tmp_path / "data", None)
    c = discover(root)[0]
    bf.entry(c).update(state="failed", attempts=1)
    assert c in bf.queue(NOW)
    bf.entry(c).update(attempts=2)
    assert c not in bf.queue(NOW)
    bf.code = "b829aca"                                  # new code since it failed: one more try
    assert c in bf.queue(NOW)
    bf.entry(c).update(attempts=3, code="b829aca")       # failed again on this code: waits for the next
    assert c not in bf.queue(NOW)


def test_cell_runs_resumes_from_checkpoint_and_writes_result(tmp_path):
    root = mini_repo(tmp_path)
    src = Source()
    bf = Backfill(root, tmp_path / "data", lambda: BarCache(tmp_path / "bars", src), Engine(), results_dir=tmp_path / "results")
    cell = next(c for c in discover(root) if c.period == "1Y")
    stop = threading.Event()
    seen = []

    def progress(x):
        seen.append(x)
        if len(seen) == 5:
            stop.set()                                                       # research turns OFF mid-run
    assert bf.run_cell(cell, stop, progress, now=NOW) == "paused"
    assert bf.state["cells"][cell.key]["checkpoint"] == 5
    stop.clear()
    later = datetime(2026, 11, 3, tzinfo=UTC)                                # resumed two months later
    assert bf.run_cell(cell, stop, None, now=later) == "done"
    assert bf.state["cells"][cell.key]["period_end"] == "2026-03-01T00:00:00+00:00"   # the dates stayed fixed
    e = bf.state["cells"][cell.key]
    assert e["summary"]["trades"] == 12                                      # 12 months, each run once
    assert (tmp_path / "data/research/backfill/alpha/v1/EURUSD_H1_1Y.json").exists()
    assert "alpha@v1" in bf.write_summary(NOW).read_text()


def test_without_engine_bars_are_cached_and_the_cell_waits(tmp_path):
    root = mini_repo(tmp_path)
    src = Source()
    bf = Backfill(root, tmp_path / "data", lambda: BarCache(tmp_path / "bars", src), None, results_dir=tmp_path / "results")
    cell = next(c for c in discover(root) if c.period == "1Y")
    assert bf.run_cell(cell, threading.Event(), now=NOW) == "blocked"
    assert bf.state["cells"][cell.key]["reason"] == NO_ENGINE and cell not in bf.queue(NOW)
    assert BarCache(tmp_path / "bars", src).load("EURUSD", "H1", *period_range("1Y", NOW))
    bf.engine = Engine()                                                     # the engine arrives -> queued again
    assert cell in bf.queue(NOW)


def test_short_history_and_small_samples_are_flagged(tmp_path):
    assert data_warning({"2026-01": 30000, "2026-02": 29000}) is None
    assert data_warning({"2021-09": 0, "2021-10": 0, "2021-11": 31000, "2021-12": 12000, "2022-01": 30000}) == \
        "2 of 5 months without bars (2021-09 .. 2021-10); 1 thin months (2021-12)"
    root = mini_repo(tmp_path)

    class LateSource(Source):                                                # the broker's history starts in 2025-09
        def fetch(self, symbol, tf, start, end):
            return [b for b in super().fetch(symbol, tf, start, end) if b.time >= datetime(2025, 9, 1, tzinfo=UTC)]
    bf = Backfill(root, tmp_path / "data", lambda: BarCache(tmp_path / "bars", LateSource()), Engine(),
                  results_dir=tmp_path / "results")
    cell = next(c for c in discover(root) if c.period == "1Y")
    assert bf.run_cell(cell, threading.Event(), now=NOW) == "done"
    e = bf.state["cells"][cell.key]
    assert e["m1_bars"]["2025-03"] == 0 and e["m1_bars"]["2026-02"] > 20000
    assert e["data_warning"].startswith("6 of 12 months without bars (2025-03 .. 2025-08)")
    md = bf.write_summary(NOW).read_text(encoding="utf-8")
    assert "12tr (+0.12R/tr ±0.47) n<100 !" in md and "alpha@v1|EURUSD|H1|1Y: 6 of 12 months" in md and "held = waiting for 3Y" in md


def test_the_engine_gets_warm_up_every_timeframe_and_m1_and_the_grid_an_interval(tmp_path):
    from tradelab.research.backfill import pooled, warmup_plan
    doc = {"meta": {"id": "alpha", "version": 1}, "market": {"symbols": ["EURUSD"], "timeframes": ["H1"]},
           "params": {"n": 5}, "indicators": {"ema_d": {"fn": "ema", "length": "$n", "tf": "D1"}, "rsi": {"fn": "rsi", "length": 14}},
           "requirements": {"history_bars": {"H1": 300}}}
    assert warmup_plan(doc, "EURUSD", "H1") == {"H1": 300, "D1": 50}                  # max(10 x 14, 300) and 10 x $n
    doc["indicators"] = {"lv": {"fn": "sr_levels", "lookback": "$n", "left": 3}, "st": {"fn": "structure", "swing": 3, "tf": "H4"}}
    doc["params"]["n"] = 400
    assert warmup_plan(doc, "EURUSD", "H1") == {"H1": 417, "H4": 120}                  # their exact need (400 + 3 + 14, 40 x 3)
    doc["indicators"] = {"ema_d": {"fn": "ema", "length": "$n", "tf": "D1"}, "rsi": {"fn": "rsi", "length": 14}}
    doc["params"]["n"] = 5
    root = mini_repo(tmp_path)
    (root / "strategies/alpha/v1.tsf.yaml").write_text(yaml.safe_dump(doc))
    seen = {}

    class Spy(Engine):
        def finish(self, state):
            seen.update(state)
            log = [["2025-06-02T10:00Z", "2025-06-02T12:00Z", 1, 1.0], ["2025-06-03T10:00Z", "2025-06-03T12:00Z", 1, 0.5]]
            return {**super().finish(state), "trade_log": log}
    bf = Backfill(root, tmp_path / "data", lambda: BarCache(tmp_path / "bars", Source()), Spy(), results_dir=tmp_path / "results")
    cell = next(c for c in discover(root) if c.period == "1Y")
    assert bf.run_cell(cell, threading.Event(), now=NOW) == "done"
    assert seen["warmup"] == {"H1": 300, "D1": 50} and seen["tfs"] == ["D1", "H1", "M1"]
    n, mean, sd = pooled([{"r": 10.0, "trades": 100, "sd_r": 1.0}, {"r": -5.0, "trades": 50, "sd_r": 2.0}])
    assert n == 150 and abs(mean - 0.0333) < 1e-3 and 1.3 < sd < 1.5
    md = bf.write_summary(NOW).read_text(encoding="utf-8")
    assert "+0.12R/tr ±0.47" in md                                    # 1.5R / 12 trades: ±1.645 x 1/√12
    sc = bf.version_scores(NOW)[("alpha@v1", "1Y")]                   # the swing score the switch judges by (T-120)
    assert sc is not None and f"score {sc:+.2f}" in md


def test_the_holdout_is_never_backfilled_and_every_opening_is_recorded(tmp_path):
    root = mini_repo(tmp_path)
    src = Source()
    bf = Backfill(root, tmp_path / "data", lambda: BarCache(tmp_path / "bars", src), Engine(), results_dir=tmp_path / "results")
    cells = discover(root)
    assert all(c.period != "HO" for c in cells) and all(c.period != "HO" for c in bf.queue(NOW, cells))
    for c in cells:                                                         # the backfill never asks for the holdout
        if c.period in ("1Y", "3Y"):
            bf.run_cell(c, threading.Event(), now=NOW)
    assert src.calls and all(e <= datetime(2026, 3, 1, tzinfo=UTC) for *_, e in src.calls)
    res = bf.open_holdout("alpha@v1", now=NOW)
    cell = res["cells"]["alpha@v1|EURUSD|H1|HO"]
    assert cell["state"] == "done" and cell["start"].startswith("2026-03-01") and cell["end"].startswith("2026-09-01")
    assert res["opened_before"] == [] and bf.open_holdout("alpha@v1", now=NOW)["opened_before"]    # the 2nd look is recorded
    md = bf.write_summary(NOW).read_text(encoding="utf-8")
    assert "HO" not in md and "2026-03" not in md                           # never in BACKFILL.md
    old = next(c for c in cells if c.period == "1Y")                        # a cell dated under the old rule
    bf.entry(old).update(state="blocked", period_start="2025-09-01T00:00:00+00:00", period_end="2026-09-01T00:00:00+00:00")
    bf.run_cell(old, threading.Event(), now=NOW)
    assert bf.state["cells"][old.key]["period_end"] == "2026-03-01T00:00:00+00:00"   # re-dated, the holdout left out


def test_bar_source_away_pauses_without_burning_attempts(tmp_path):
    root = mini_repo(tmp_path)
    src = Source()
    src.fail = TraderUnreachable("offline")
    bf = Backfill(root, tmp_path / "data", lambda: BarCache(tmp_path / "bars", src), Engine())
    cell = discover(root)[0]
    assert bf.run_cell(cell, threading.Event(), now=NOW) == "waiting"
    assert bf.state["cells"][cell.key]["state"] == "paused" and not bf.state["cells"][cell.key].get("attempts")


def test_bar_cache_fetches_only_missing_ranges(tmp_path):
    src = Source()
    cache = BarCache(tmp_path, src)
    a, b = datetime(2026, 3, 2, tzinfo=UTC), datetime(2026, 3, 9, tzinfo=UTC)
    cache.ensure("EURUSD", "H1", a, b)
    n = len(src.calls)
    cache.ensure("EURUSD", "H1", a + timedelta(days=1), b - timedelta(days=1))
    assert len(src.calls) == n                                               # nothing new fetched
    cache.ensure("EURUSD", "H1", a, b + timedelta(days=2))
    assert src.calls[-1][2] == b                                             # only the tail
    bars = cache.load("EURUSD", "H1", a, b + timedelta(days=2))
    assert len(bars) == 7 * 24 and bars == sorted(bars, key=lambda x: x.time)
    # across a year boundary
    cache.ensure("EURUSD", "H1", datetime(2025, 12, 30, tzinfo=UTC), datetime(2026, 1, 3, tzinfo=UTC))
    assert (tmp_path / "fake/EURUSD/M1/2025-12.csv.gz").exists() and (tmp_path / "fake/EURUSD/M1/2026-01.csv.gz").exists()
    assert {c[1] for c in src.calls} == {"M1"} and not (tmp_path / "fake/EURUSD/H1").exists()   # only M1 is downloaded


def test_every_timeframe_is_built_from_m1(tmp_path):
    from tradelab.market.bar_cache import resample
    src = Source()
    cache = BarCache(tmp_path, src)
    a = datetime(2026, 3, 2, tzinfo=UTC)                                     # a Monday; New York is on EST (UTC-5)
    cache.ensure("EURUSD", "M15", a, a + timedelta(days=2))
    m1 = cache.load("EURUSD", "M1", a, a + timedelta(days=1))
    m15 = cache.load("EURUSD", "M15", a, a + timedelta(days=1))
    assert len(m1) == 1440 and len(m15) == 96
    first = m1[:15]
    assert (m15[0].open, m15[0].high, m15[0].low, m15[0].close) == (first[0].open, max(b.high for b in first),
                                                                    min(b.low for b in first), first[-1].close)
    # D1 and H4 follow the FX trading day (17:00 New York = 22:00 UTC in winter), and only complete bars come back
    d1 = cache.load("EURUSD", "D1", a, a + timedelta(days=2))
    assert [b.time for b in d1] == [a + timedelta(hours=22)] and d1[0].volume == 1440 * 10
    h4 = cache.load("EURUSD", "H4", a, a + timedelta(days=2))
    assert h4[0].time == a + timedelta(hours=2) and h4[-1].time == a + timedelta(hours=42)   # 22, 02, 06 ... UTC
    # a bar opening before `end` is complete: its minutes after `end` are read too, but never past `until`
    assert cache.load("EURUSD", "D1", a, a + timedelta(days=1))[0].time == a + timedelta(hours=22)
    assert cache.load("EURUSD", "D1", a, a + timedelta(days=1), until=a + timedelta(days=1)) == []
    # crypto keeps the UTC day
    cache.ensure("BTCUSD", "M15", a, a + timedelta(days=2))
    assert [b.time for b in cache.load("BTCUSD", "D1", a, a + timedelta(days=2))] == [a, a + timedelta(days=1)]
    # a start inside a bucket skips the partial bucket
    assert resample(m1, "H1", a + timedelta(minutes=30))[0].time == a + timedelta(hours=1)


def fake_bt(doc, symbol, tf, a, b, cache=None, **kw):
    """A backtest unit's result without bars (a module-level function, as the scheduler's workers need)."""
    return {"r": 1.5, "trades": 12, "pf": 1.2, "max_dd_r": 2.0, "sd_r": 1.0, "m1_bars": {}, "data_warning": None}


def test_worker_runs_when_on_and_sleeps_light_when_off(tmp_path):
    root = mini_repo(tmp_path)
    (root / "control").mkdir()
    bf = Backfill(root, tmp_path / "data", None, Engine(), results_dir=tmp_path / "results")
    w = ResearchWorker(root, tmp_path / "data", bf, commit=False, topup_on=False, fn=fake_bt, cores=2)
    st = w.tick(NOW)
    assert st["state"] == "on" and st["cores_limit"] == 2
    assert "backfill alpha@v1 EURUSD H1 1Y" in [c["now"]["title"] for c in st["cores"] if c["now"]]
    w.pump()
    assert bf.state["cells"]["alpha@v1|EURUSD|H1|1Y"]["state"] == "done"
    (root / "control/research.yaml").write_text('timezone: UTC\ndefault: "off"\n')
    st = w.tick(NOW)
    assert st["state"] == "off" and st["asleep"] and not st["workers"] and "asleep" in st["idle_reason"]
    assert read_status(tmp_path / "data")["state"] == "off" and w.sched.ex is None      # the workers ended


class EngineV2(Engine):
    """The fake backtester under cost model 2: cells it finished say so."""
    costs_v = 2

    def finish(self, state):
        return {"r": 1.5, "trades": state["months"], "pf": 1.2, "max_dd_r": 2.0, "costs_v": 2}


def test_cells_from_an_older_cost_model_run_again_1y_then_3y_and_the_long_ones_wait(tmp_path):
    root = mini_repo(tmp_path)
    bf = Backfill(root, tmp_path / "data", lambda: BarCache(tmp_path / "bars", Source()), EngineV2(),
                  results_dir=tmp_path / "results")
    cells = {c.period: c for c in discover(root)}
    for p, c in cells.items():                                       # everything done under cost model 1
        bf.entry(c).update(state="done", period_start="2025-02-01T00:00:00+00:00",
                           period_end="2026-02-01T00:00:00+00:00", summary={"r": 9.0, "trades": 300})
        out = bf._path(c)
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text('{"r": 9.0}')
    st = {p: bf.status(c, NOW) for p, c in cells.items()}
    assert st == {"1Y": "stale", "3Y": "stale", "5Y": "held", "10Y": "held"}          # long cells wait for the new 3Y
    assert [c.period for c in bf.queue(NOW)] == ["1Y", "3Y"] and bf.rerun_left(NOW) == 2
    assert bf.grid(NOW)["rows"][0]["periods"]["1Y"]["r"] == 0.0                       # old numbers never mix in
    assert "stale = done under an older cost model, running again under costs v2" in bf.write_summary(NOW).read_text()

    assert bf.run_cell(cells["1Y"], threading.Event(), now=NOW) == "done"
    e = bf.state["cells"][cells["1Y"].key]
    assert e["summary"]["costs_v"] == 2 and e["previous"]["costs_v"] == 1 and e["previous"]["r"] == 9.0
    assert e["period_end"] == "2026-03-01T00:00:00+00:00"                              # fresh dates, not the old ones
    kept = bf._path(cells["1Y"]).with_name("EURUSD_H1_1Y.costs_v1.json")
    assert kept.read_text() == '{"r": 9.0}' and bf._path(cells["1Y"]).exists()          # the old result kept beside it
    assert bf.rerun_left(NOW) == 1
    assert bf.run_cell(cells["3Y"], threading.Event(), now=NOW) == "done"               # 36 trades, +1.5R: promising
    assert bf.rerun_left(NOW) == 0
    assert {p: bf.status(cells[p], NOW) for p in ("5Y", "10Y")} == {"5Y": "stale", "10Y": "stale"}   # gated again
    bf.entry(cells["3Y"])["summary"] = {"r": -3.0, "trades": 36, "costs_v": 2}
    bf.entry(cells["1Y"])["summary"] = {"r": -1.0, "trades": 12, "costs_v": 2}          # a positive 1Y would keep it open
    assert bf.status(cells["5Y"], NOW) == "stale" and bf.spare(cells["5Y"])          # not promising: free time only

    (root / "control").mkdir()
    (root / "control/bot.yaml").write_text("backfill: {rerun_old_costs: false}\n")
    bf.entry(cells["1Y"])["summary"] = {"r": 9.0, "trades": 300}
    assert bf.status(cells["1Y"], NOW) == "done"                                    # switched off: old cells stay


def test_the_evolver_waits_while_the_rerun_runs_and_the_rerun_cells_come_first(tmp_path):
    from tradelab.research.planners import BackfillPlanner, EvolverPlanner
    root = mini_repo(tmp_path)
    (root / "control").mkdir()
    bf = Backfill(root, tmp_path / "data", None, EngineV2(), results_dir=tmp_path / "results")
    cells = {c.period: c for c in discover(root)}
    bf.entry(cells["1Y"]).update(state="done", summary={"r": 1.0, "trades": 50})       # cost model 1
    bf.save()
    ev = EvolverPlanner(root, tmp_path / "data", bf)
    ev.refresh(NOW)
    assert ev.tasks == [] and "1 1Y/3Y backfill cells" in ev.waiting and ev.why_idle == ev.waiting
    assert "**waits:** waits for 1 1Y/3Y backfill cells" in (root / "results" / "EVOLVER.md").read_text()   # T-43
    bp = BackfillPlanner(root, tmp_path / "data", bf)
    bp.refresh(NOW)
    assert [t.title for t in bp.tasks] == ["backfill alpha@v1 EURUSD H1 1Y", "backfill alpha@v1 EURUSD H1 3Y"]
    bf.entry(cells["1Y"])["summary"] = {"r": 1.0, "trades": 50, "costs_v": 2}
    bf.save()
    ev.refresh(NOW)
    assert ev.waiting is None and "**waits:** no" in (root / "results" / "EVOLVER.md").read_text()
    e = bf.entry(cells["3Y"])
    e.update(state="running", batch=True, period_start="x")                            # a task cut off by a restart
    bf.save()
    again = Backfill(root, tmp_path / "data", None, EngineV2())
    assert again.state["cells"][cells["3Y"].key]["state"] == "empty" and again.fresh(cells["3Y"], NOW)


def test_a_batch_whose_process_dies_leaves_its_cells_for_one_by_one(tmp_path, monkeypatch):
    from concurrent.futures.process import BrokenProcessPool

    from tradelab.evolver import pool

    def boom(*a, **k):
        raise BrokenProcessPool("a child died")
    monkeypatch.setattr(pool, "run", boom)
    root = mini_repo(tmp_path)
    bf = Backfill(root, tmp_path / "data", None, EngineV2())
    cells = [c for c in discover(root) if c.period in ("1Y", "3Y")]
    assert bf.run_batch(cells, 2, now=NOW) == {c.key: "waiting" for c in cells}
    for c in cells:
        e = bf.state["cells"][c.key]
        assert e["state"] == "empty" and "batch" not in e and not bf.fresh(c, NOW)    # next time alone, checkpointed
    assert [c.period for c in bf.queue(NOW)] == ["1Y", "3Y"]


def test_backfill_md_shows_the_old_costs_beside_the_new_and_the_tracks_re_gated(tmp_path):
    root = mini_repo(tmp_path, [("alpha", 1), ("beta", 1)])
    bf = Backfill(root, tmp_path / "data", None, EngineV2(), results_dir=tmp_path / "results")
    cells = {(c.family, c.period): c for c in discover(root)}
    old = {("alpha", "1Y"): (6.0, 100), ("alpha", "3Y"): (9.0, 300), ("alpha", "5Y"): (5.0, 400),
           ("alpha", "10Y"): (8.0, 800), ("beta", "1Y"): (-1.0, 50), ("beta", "3Y"): (-2.0, 200)}
    for k, (r, n) in old.items():                                     # everything done under cost model 1
        bf.entry(cells[k]).update(state="done", summary={"r": r, "trades": n})
    assert "## Costs" in bf.write_summary(NOW).read_text(encoding="utf-8")           # old cells alone: listed, nothing redone yet
    for k, (r, n) in {("alpha", "1Y"): (-2.0, 100), ("alpha", "3Y"): (-3.0, 300), ("beta", "1Y"): (0.5, 50),
                      ("beta", "3Y"): (4.0, 200)}.items():          # the rerun: alpha turns negative, beta positive
        e = bf.entry(cells[k])
        bf._retire(cells[k], e)
        e.update(state="done", summary={"r": r, "trades": n, "costs_v": 2})
    ch = bf.cost_change(NOW)
    a3 = ch["rows"]["alpha@v1"]["3Y"]
    assert (a3["old_r"], a3["old_n"], a3["new_r"], a3["new_n"], a3["redone"]) == (9.0, 300, -3.0, 300, 1)
    a10 = ch["rows"]["alpha@v1"]["10Y"]
    assert (a10["old_n"], a10["redone"], a10["cells"]) == (800, 0, 1)    # its old result, not run again yet (spare)
    rg = {k: [x[0] for x in v] for k, v in ch["regated"].items()}
    assert rg == {"spare": ["alpha@v1|EURUSD|H1"], "promising": ["beta@v1|EURUSD|H1"], "held": []}
    text = bf.write_summary(NOW).read_text(encoding="utf-8")
    assert "| alpha@v1 | v1 +0.060R/tr n=100 → -0.020R/tr n=100 1/1 | v1 +0.030R/tr n=300 → -0.010R/tr n=300 1/1 |" in text
    assert "1 newly last in the queue (they ran under the old costs), 1 newly promising (they never ran), 0 still held" in text
    assert "- alpha@v1|EURUSD|H1: 3Y +0.030R/tr n=300 → -0.010R/tr n=300" in text
    csv_rows = (tmp_path / "results" / "data" / "costs_change.csv").read_text(encoding="utf-8").splitlines()
    assert "alpha@v1,3Y,1,300,0.03,2,300,-0.01,1,1" in csv_rows                      # the same numbers for the Executor
    assert bf.state["cells"][cells[("alpha", "3Y")].key]["previous"]["sd_r"] is None   # kept from now on

    bf.entry(cells[("alpha", "10Y")]).update(state="failed", attempts=1)     # a failed spare cell retries last
    assert bf.status(cells[("alpha", "10Y")], NOW) == "failed" and bf.queue(NOW)[-1] == cells[("alpha", "10Y")]
    assert not Backfill(mini_repo(tmp_path / "x"), tmp_path / "d2", None, EngineV2()).cost_change(NOW)


def test_the_traders_imports_need_no_lab_only_packages():
    """The Trader's image has no sqlalchemy: its strategy loader imports warmup_plan from here (it broke on 2026-10-01)."""
    import subprocess
    import sys
    code = ("import builtins\nreal = builtins.__import__\n"
            "def imp(n, *a, **k):\n    if n.split('.')[0] in ('sqlalchemy', 'psycopg'):\n        raise ModuleNotFoundError(n)\n"
            "    return real(n, *a, **k)\nbuiltins.__import__ = imp\n"
            "import tradelab.execution.trading, tradelab.node.runtime\nfrom tradelab.research.backfill import warmup_plan\n")
    r = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr[-800:]


def test_live_proof_needs_a_done_10y_with_100_trades_and_its_interval_above_0():
    ok = {"state": "done", "trades": 1687, "mean_r": 0.15, "ci_r": 0.09}
    assert is_proven(ok)
    assert not is_proven({**ok, "state": "running"}) and not is_proven({**ok, "state": "held"})
    assert not is_proven({**ok, "trades": 99})
    assert not is_proven({**ok, "ci_r": 0.16})                       # the interval reaches below 0
    assert not is_proven({**ok, "mean_r": None}) and not is_proven(None)


def test_a_cell_runs_on_the_cached_bars_when_the_source_is_away(tmp_path):
    """2026-10-06: the broker rate-limited the Trader and one 10Y cell's warm-up (before the broker's history)
    paused the whole backtests lane. Backfill periods end before the holdout: their bars are cached long ago."""
    root = mini_repo(tmp_path)
    src = Source()
    bf = Backfill(root, tmp_path / "data", lambda: BarCache(tmp_path / "bars", src), Engine())
    cell = discover(root)[0]
    start, end = period_range(cell.period, NOW)
    BarCache(tmp_path / "bars", src).ensure(cell.symbol, cell.tf, start, end)      # the period's bars are cached
    src.fail = TraderUnreachable("rate limited")                                    # the warm-up gap can't be filled
    assert bf.run_cell(cell, threading.Event(), now=NOW) == "done"
    e = bf.state["cells"][cell.key]
    assert e["state"] == "done" and "ran on the cached bars" in e["cache_only"]


def test_cells_wait_while_their_symbols_history_downloads(tmp_path):
    import json
    import os
    import time
    root = mini_repo(tmp_path)
    (root / "strategies/alpha/v1.tsf.yaml").write_text(
        "meta: {id: alpha, version: 1}\nmarket: {symbols: [EURUSD, US500], timeframes: [H1]}\n")
    (root / "control").mkdir()
    (root / "control/symbols.yaml").write_text("active: [EURUSD, US500]\n")
    now = time.time()
    for sym, ranges in (("EURUSD", [[1451606400, now]]), ("US500", [[now - 200 * 86400, now]])):
        d = tmp_path / "data/bars/icmarkets" / sym / "M1"
        d.mkdir(parents=True)
        (d / "coverage.json").write_text(json.dumps(ranges))
    bf = Backfill(root, tmp_path / "data", None)
    cells = discover(root)
    st = {c.symbol: bf.status(c, NOW) for c in cells if c.period == "1Y"}
    assert st == {"EURUSD": "empty", "US500": "held"}                         # US500 is still downloading
    assert {c.symbol for c in bf.queue(NOW, cells)} == {"EURUSD"}
    old = now - 3 * 86400                                                     # the download stopped days ago
    os.utime(tmp_path / "data/bars/icmarkets/US500/M1/coverage.json", (old, old))
    bf._dl = (-1e18, frozenset())
    assert bf.status(next(c for c in cells if c.symbol == "US500" and c.period == "1Y"), NOW) == "empty"


def test_the_same_trade_on_two_timeframes_counts_once_in_the_grid(tmp_path):
    from tradelab.research.backfill import unique_summaries
    m1 = {"trades": 3, "r": 1.0, "sd_r": 1.0}                                  # R: 1, 1, -1
    m5 = {"trades": 3, "r": 1.0, "sd_r": 1.0}                                  # the same three, plus none new
    log = [("a", 1, 1.0), ("b", 1, 1.0), ("c", 1, -1.0)]
    out = unique_summaries({"x|S|M1|10Y": m1, "x|S|M5|10Y": m5}, {"x|S|M1|10Y": log, "x|S|M5|10Y": list(log)})
    assert set(out) == {"x|S|M5|10Y"}                                          # the later timeframe loses all three
    assert out["x|S|M5|10Y"]["trades"] == 0 and out["x|S|M5|10Y"]["r"] == 0.0
    part = unique_summaries({"k|S|H1|3Y": m1, "k|S|H4|3Y": {"trades": 2, "r": 3.0, "sd_r": 0.5}},
                            {"k|S|H1|3Y": log, "k|S|H4|3Y": [("c", 1, -1.0), ("d", 1, 4.0)]})["k|S|H4|3Y"]
    assert part["trades"] == 1 and part["r"] == 4.0 and part["sd_r"] is None   # one trade left, no SD
    assert unique_summaries({"k|S|H1|3Y": m1, "k|S|H4|3Y": m1}, {"k|S|H1|3Y": log}) == {}   # no log: counted as it is


def test_grid_pools_the_unique_trades_of_two_timeframes(tmp_path):
    root = mini_repo(tmp_path)
    (root / "strategies/alpha/v1.tsf.yaml").write_text(
        "meta: {id: alpha, version: 1}\nmarket: {symbols: [EURUSD], timeframes: [M1, M5]}\n")
    bf = Backfill(root, tmp_path / "data", None, Engine(), results_dir=tmp_path / "results")
    log = [["a", "x", "long", 1.0], ["b", "x", "long", 1.0], ["c", "x", "long", -1.0]]
    for c in (c for c in discover(root) if c.period == "10Y"):
        bf._path(c).parent.mkdir(parents=True, exist_ok=True)
        bf._path(c).write_text(__import__("json").dumps({"trade_fields": ["open", "exit", "side", "r"], "trade_log": log}))
        bf.state["cells"][c.key] = {"state": "done", "summary": {"r": 1.0, "trades": 3, "sd_r": 1.1547, "costs_v": 2}}
    p = bf.grid()["rows"][0]["periods"]["10Y"]
    assert p["trades"] == 3 and p["r"] == 1.0                                  # not 6 and 2.0
