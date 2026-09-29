"""Backfill queue, checkpoints and the bar cache (TODO.md Task 8), with a fake bar source and engine."""
import threading
from datetime import datetime, timedelta, timezone
from pathlib import Path

from tradelab.broker.base import Bar
from tradelab.market.bar_cache import BarCache
from tradelab.research.backfill import NO_ENGINE, Backfill, Cell, discover, period_range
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
    def start(self, path, symbol, tf, start, end):
        return {"months": 0, "bars": 0}

    def run_month(self, state, bars):
        return {"months": state["months"] + 1, "bars": state["bars"] + len(bars)}

    def finish(self, state):
        return {"r": 1.5, "trades": state["months"], "pf": 1.2, "max_dd_r": 2.0}


def mini_repo(tmp_path, versions=(("alpha", 1),)):
    for fam, v in versions:
        d = tmp_path / "strategies" / fam
        d.mkdir(parents=True, exist_ok=True)
        (d / f"v{v}.tsf.yaml").write_text(f"meta: {{id: {fam}, version: {v}}}\nmarket: {{symbols: [EURUSD], timeframes: [H1]}}\n")
    return tmp_path


def test_periods_are_full_months_up_to_the_current_month():
    assert period_range("1M", NOW) == (datetime(2026, 8, 1, tzinfo=UTC), datetime(2026, 9, 1, tzinfo=UTC))
    assert period_range("1Y", NOW) == (datetime(2025, 9, 1, tzinfo=UTC), datetime(2026, 9, 1, tzinfo=UTC))
    assert period_range("5Y", NOW) == (datetime(2021, 9, 1, tzinfo=UTC), datetime(2026, 9, 1, tzinfo=UTC))


def test_the_real_library_makes_a_grid():
    cells = discover(ROOT)
    assert cells and {c.period for c in cells} == {"1M", "1Y", "5Y"}
    assert any(c.row == "london_breakout@v1" and c.symbol == "XAUUSD" and c.tf == "M15" for c in cells)


def test_queue_order_1m_first_then_1y_then_5y_new_versions_jump(tmp_path):
    root = mini_repo(tmp_path, [("alpha", 1), ("beta", 1)])
    bf = Backfill(root, tmp_path / "data", None)
    cells = discover(root)
    bf.note_new_versions(cells)
    q = bf.queue(NOW, cells)
    assert [c.period for c in q] == ["1M", "1M", "1Y", "1Y", "5Y", "5Y"]
    # a new version appears later -> its 1M cell goes first
    root = mini_repo(tmp_path, [("alpha", 2)])
    cells = discover(root)
    bf.note_new_versions(cells)
    q = bf.queue(NOW, cells)
    assert q[0].key == "alpha@v2|EURUSD|H1|1M"
    # done cells leave the queue for good: no re-runs when months or years pass
    for c in cells:
        bf.entry(c).update(state="done", period_end=period_range(c.period, NOW)[1].isoformat())
    assert bf.queue(NOW, cells) == []
    assert bf.queue(datetime(2028, 1, 1, tzinfo=UTC), cells) == []
    bf.prioritize("beta@v1")
    assert bf.state["priority"][0] == "beta@v1"


def test_failed_cell_retried_once_then_waits(tmp_path):
    root = mini_repo(tmp_path)
    bf = Backfill(root, tmp_path / "data", None)
    c = discover(root)[0]
    bf.entry(c).update(state="failed", attempts=1)
    assert c in bf.queue(NOW)
    bf.entry(c).update(attempts=2)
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
    assert bf.state["cells"][cell.key]["period_end"] == "2026-09-01T00:00:00+00:00"   # the dates stayed fixed
    e = bf.state["cells"][cell.key]
    assert e["summary"]["trades"] == 12                                      # 12 months, each run once
    assert (tmp_path / "data/research/backfill/alpha/v1/EURUSD_H1_1Y.json").exists()
    assert "alpha@v1" in bf.write_summary(NOW).read_text()


def test_without_engine_bars_are_cached_and_the_cell_waits(tmp_path):
    root = mini_repo(tmp_path)
    src = Source()
    bf = Backfill(root, tmp_path / "data", lambda: BarCache(tmp_path / "bars", src), None, results_dir=tmp_path / "results")
    cell = next(c for c in discover(root) if c.period == "1M")
    assert bf.run_cell(cell, threading.Event(), now=NOW) == "blocked"
    assert bf.state["cells"][cell.key]["reason"] == NO_ENGINE and cell not in bf.queue(NOW)
    assert BarCache(tmp_path / "bars", src).load("EURUSD", "H1", *period_range("1M", NOW))
    bf.engine = Engine()                                                     # the engine arrives -> queued again
    assert cell in bf.queue(NOW)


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
    a = datetime(2026, 3, 2, tzinfo=UTC)
    cache.ensure("EURUSD", "M15", a, a + timedelta(days=1))
    m1 = cache.load("EURUSD", "M1", a, a + timedelta(days=1))
    m15 = cache.load("EURUSD", "M15", a, a + timedelta(days=1))
    assert len(m1) == 1440 and len(m15) == 96 and cache.load("EURUSD", "D1", a, a + timedelta(days=1))[0].volume == 1440 * 10
    first = m1[:15]
    assert (m15[0].open, m15[0].high, m15[0].low, m15[0].close) == (first[0].open, max(b.high for b in first),
                                                                    min(b.low for b in first), first[-1].close)
    # a bar is returned only when the fetched M1 range covers all of it: nothing past the fetched day
    assert cache.load("EURUSD", "H4", a, a + timedelta(days=2))[-1].time == a + timedelta(hours=20)
    # a start inside a bucket skips the partial bucket
    assert resample(m1, "H1", a + timedelta(minutes=30))[0].time == a + timedelta(hours=1)


def test_worker_runs_when_on_pauses_when_off(tmp_path):
    root = mini_repo(tmp_path)
    (root / "control").mkdir()
    gate = threading.Event()

    class SlowSource(Source):
        def fetch(self, *a):
            gate.wait(5)
            return super().fetch(*a)
    bf = Backfill(root, tmp_path / "data", lambda: BarCache(tmp_path / "bars", SlowSource()), Engine(),
                  results_dir=tmp_path / "results")
    w = ResearchWorker(root, tmp_path / "data", bf, commit=False)
    st = w.tick(NOW)
    assert st["state"] == "on" and st["current_job"]["title"].startswith("backfill alpha@v1 EURUSD H1 1M")
    (root / "control/research.yaml").write_text('timezone: UTC\ndefault: "off"\n')
    gate.set()
    st = w.tick(NOW)
    assert st["state"] == "off" and not w.thread.is_alive()
    assert read_status(tmp_path / "data")["state"] == "off"
    cell_state = bf.state["cells"]["alpha@v1|EURUSD|H1|1M"]["state"]
    assert cell_state in ("paused", "done")
