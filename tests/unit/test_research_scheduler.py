"""One scheduler for the research cores (research/scheduler.py, planners.py, progress.py; owner 2026-10-06,
docs/CORES.md): a core takes its own lane's task first and helps others only when its queue is empty; tasks save
their place when research sleeps and resume there; a sleeping Lab ends its workers."""
import json
import pickle
import threading
import time
from datetime import datetime, timezone

import pytest

from tradelab.market.bar_cache import BarCache
from tradelab.research import jobs as J
from tradelab.research import progress
from tradelab.research.backfill import Backfill, Cell
from tradelab.research.planners import BackfillPlanner, KnowledgePlanner, Planner
from tradelab.research.scheduler import Inline, Scheduler, Task

from .test_backtest import Source, breakout, real_like
from .test_jobs import PERIOD, job_repo

UTC = timezone.utc
NOW = datetime(2026, 9, 29, tzinfo=UTC)
LANES = ("backtests", "formations", "evolver", "knowledge")


def echo(x):
    return x


class Fake(Planner):
    """A lane whose queue is a list of keys; a key starting with '!' is exclusive, with '~' spare."""

    def __init__(self, lane, keys=()):
        super().__init__(".", ".")
        self.lane, self.keys, self.got, self.back = lane, list(keys), [], []

    def refresh(self, now):
        self.tasks = [Task(self.lane, k, f"{self.lane} {k}", echo, (k,), kind=self.lane, exclusive=k.startswith("!"),
                           spare=k.startswith("~"), weight=10.0 if k.endswith("10y") else 1.0)
                      for k in self.keys if k not in self.inflight]
        self.count(t.weight for t in self.tasks)

    def record(self, task, status, value, secs):
        self.keys.remove(task.key)
        self.got.append(value)
        return f"did {value}"

    def cancelled(self, task, checkpoint=None):
        super().cancelled(task, None)
        self.back.append((task.key, checkpoint))


class Manual:
    """Workers the test drives: it decides when a task ends, dies or saves its place."""
    made = []

    def __init__(self, n):
        self.sent, self.msgs, self.dead, self.cancelled, self.closed, self.restarted = [], [], set(), False, False, []
        Manual.made.append(self)

    def submit(self, i, tid, fn, args):
        self.sent.append((i, tid, args))

    def alive(self, i):
        return i not in self.dead

    def restart(self, i):
        self.restarted.append(i)
        self.dead.discard(i)

    def poll(self, wait=0.0):
        out, self.msgs = self.msgs, []
        return out

    def cancel(self):
        self.cancelled = True

    def close(self, grace_s=0):
        self.closed = True

    def end(self, i, status="ok", value=None):
        tid = next(t for n, t, _ in reversed(self.sent) if n == i)
        self.msgs.append(("done", i, tid, pickle.dumps((status, value)), 1.0))


def sched(planners, cores=5, ex=Inline):
    s = Scheduler({p.lane: p for p in planners}, cores, lambda n: ex(n) if ex is Manual else ex())
    s.set_on(True)
    return s


def on_cores(s):
    return [(sl.task.lane, sl.task.key) if sl.task else None for sl in s.slots]


def test_each_core_takes_its_own_lanes_task_and_the_fifth_the_longest_waiting():
    ps = [Fake("backtests", ["b1", "b2", "b3"]), Fake("formations", ["f1"]), Fake("evolver", ["e1"]),
          Fake("knowledge", ["k1", "k2"])]
    s = sched(ps, ex=Manual)
    s.step(NOW)
    assert on_cores(s) == [("backtests", "b1"), ("formations", "f1"), ("evolver", "e1"), ("knowledge", "k1"),
                           ("backtests", "b2")]                                      # all waited as long: lane order
    assert len(s.running()) == 5 and not s.step(NOW)                                 # never more than the workers
    st = s.status()
    assert st["cores_in_use"] == 5 and st["cores"][0]["next"] == [{"title": "backtests b3", "lane": "backtests"}]
    assert st["cores"][4]["now"]["helping"] and not st["cores"][0]["now"]["helping"]


def test_a_core_helps_only_while_its_lane_is_empty_and_comes_back_after_one_task():
    bt, fm = Fake("backtests", ["b1", "b2", "b3", "b4"]), Fake("formations", [])
    s = sched([bt, fm, Fake("evolver"), Fake("knowledge")], cores=2, ex=Manual)
    s.step(NOW)
    assert on_cores(s) == [("backtests", "b1"), ("backtests", "b2")]                 # core 2's lane is empty: helps
    fm.keys = ["f1"]
    s.dirty.add("formations")
    ex = Manual.made[-1]
    ex.end(1, value="b1")                                                            # core 1 ends its task
    s.step(NOW)
    assert on_cores(s) == [("backtests", "b3"), ("backtests", "b2")]                 # core 1 keeps to its own lane
    ex.end(2, value="b2")
    s.step(NOW)
    assert on_cores(s) == [("backtests", "b3"), ("formations", "f1")]                # core 2 is back home
    assert bt.got == ["b1", "b2"] and s.last_result["result"] == "did b2"


def test_an_exclusive_task_runs_alone_in_its_lane():
    kn = Fake("knowledge", ["!cal", "k1", "k2"])
    s = sched([Fake("backtests"), Fake("formations"), Fake("evolver"), kn], cores=5, ex=Manual)
    s.step(NOW)
    assert [x for x in on_cores(s) if x] == [("knowledge", "!cal")]                  # nobody else takes k1 meanwhile
    Manual.made[-1].end(4)
    s.step(NOW)
    assert sorted(x[1] for x in on_cores(s) if x) == ["k1", "k2"]                    # then the runs, on any free core


def test_a_spare_task_runs_only_when_no_lane_has_other_work():
    bt, fm = Fake("backtests", ["~b10y"]), Fake("formations", ["f1", "f2"])
    s = sched([bt, fm, Fake("evolver"), Fake("knowledge")], cores=2, ex=Manual)
    s.step(NOW)
    assert on_cores(s) == [("formations", "f2"), ("formations", "f1")]               # core 1 helps instead of its spare
    ex = Manual.made[-1]
    ex.end(2, value="f1")
    s.step(NOW)
    assert on_cores(s) == [("formations", "f2"), ("backtests", "~b10y")]             # nothing else left: free time
    bt.keys += ["b1"]
    s.dirty.add("backtests")
    ex.end(1, value="f2")
    s.step(NOW)
    assert on_cores(s)[0] == ("backtests", "b1")                                     # a normal task first again


def test_the_tasks_left_and_the_finish_estimate_from_the_learned_rates():
    bt, fm = Fake("backtests", ["b1", "b2", "b3", "b10y"]), Fake("formations", ["f1"])
    t = [1000.0]
    s = Scheduler({p.lane: p for p in (bt, fm, Fake("evolver"), Fake("knowledge"))}, 2, Manual, clock=lambda: t[0])
    s.set_on(True)
    s.step(NOW)
    left = s.status()["left"]
    assert left == {"tasks": 5, "by_lane": {"backtests": 4, "formations": 1}, "unknown": ["backtests", "formations"],
                    "eta_s": None, "eta_vps_s": None, "eta_pc_s": None, "pc_cores": 0}   # no task has ended yet
    ex = Manual.made[-1]
    ex.msgs.append(("done", 1, s.slots[0].tid, pickle.dumps(("ok", "b1")), 60.0))    # 60 s for one year of data
    s.step(NOW)
    left = s.status()["left"]
    assert left["tasks"] == 4 and left["unknown"] == ["formations"] and s.rates == {"backtests": 60.0}
    # b2 just started on core 1 (60 s left), b3 and b10y queued (11 years = 660 s), f1 at the mean pace (60 s):
    # 780 s over 2 cores
    assert left["eta_s"] == 390
    t[0] += 30
    s.slots[0].progress = 0.5
    assert s.status()["left"]["eta_s"] == 375                    # b2 half done; f1 reported no step yet: 60 s


def test_inline_tasks_run_and_their_results_reach_the_planner():
    bt = Fake("backtests", ["b1", "b2"])
    s = sched([bt, Fake("formations"), Fake("evolver"), Fake("knowledge")], cores=2)
    for _ in range(3):
        s.step(NOW)
    assert sorted(bt.got) == ["b1", "b2"] and not s.running() and s.seq > 0


def test_sleep_saves_each_tasks_place_ends_the_workers_and_shows_what_stopped():
    bt = Fake("backtests", ["b1", "b2"])
    s = sched([bt, Fake("formations"), Fake("evolver"), Fake("knowledge")], cores=2, ex=Manual)
    s.step(NOW)
    ex = Manual.made[-1]
    ex.msgs.append(("progress", 1, ex.sent[0][1], 0.4))
    s.step(NOW)
    assert s.status()["cores"][0]["now"]["progress"] == 0.4
    s.set_on(False)
    s.step(NOW)
    assert ex.cancelled                                                              # asked to save and stop
    assert len(s.running()) == 2 and not ex.closed                                   # they're saving: not ended yet
    ex.end(1, "cancelled", {"month": 5})
    ex.end(2, "cancelled", None)
    s.step(NOW)
    assert bt.back == [("b1", {"month": 5}), ("b2", None)] and ex.closed and s.ex is None   # workers ended
    cores = s.status()["cores"]
    assert cores[0]["stopped"]["title"] == "backtests b1" and cores[0]["stopped"]["saved"]
    assert cores[0]["stopped"]["progress"] == 0.4 and cores[0]["next"] == [] and s.status()["asleep"]
    s.set_on(True)
    s.step(NOW)
    assert Manual.made[-1] is not ex and on_cores(s) == [("backtests", "b1"), ("backtests", "b2")]
    assert s.status()["cores"][0]["stopped"] is None                                 # awake: running again


def saving(k):
    """A task that saves its place when stopped (as a backtest does)."""
    raise progress.Cancelled({"at": k})


def test_a_task_stopped_in_a_worker_brings_its_checkpoint_back():
    msgs, stop = [], threading.Event()
    from tradelab.research.scheduler import run_task
    run_task(1, 7, saving, ("m3",), stop, msgs.append)
    assert msgs[-1][:3] == ("done", 1, 7) and pickle.loads(msgs[-1][3]) == ("cancelled", {"at": "m3"})
    run_task(1, 8, echo, ("x",), stop, msgs.append)
    assert pickle.loads(msgs[-1][3]) == ("ok", "x")


def test_a_dead_workers_task_goes_back_to_its_queue():
    bt = Fake("backtests", ["b1"])
    s = sched([bt, Fake("formations"), Fake("evolver"), Fake("knowledge")], cores=1, ex=Manual)
    s.step(NOW)
    ex = Manual.made[-1]
    ex.dead.add(1)
    s.step(NOW)
    assert bt.back == [("b1", None)] and ex.restarted == [1]
    assert on_cores(s) == [("backtests", "b1")]                                      # taken again at once


def test_a_task_whose_worker_keeps_dying_is_recorded_as_an_error():
    bt = Fake("backtests", ["big", "b2"])
    s = sched([bt, Fake("formations"), Fake("evolver"), Fake("knowledge")], cores=1, ex=Manual)
    s.step(NOW)
    ex = Manual.made[-1]
    for _ in range(2):                                                               # dies twice: back to its queue
        assert on_cores(s) == [("backtests", "big")]
        ex.dead.add(1)
        s.step(NOW)
        ex.dead.discard(1)
    assert bt.back == [("big", None), ("big", None)] and bt.got == []
    ex.dead.add(1)                                                                   # the third time: an error
    s.step(NOW)
    ex.dead.discard(1)
    assert len(bt.got) == 1 and "died 3 times" in bt.got[0] and "big" not in bt.keys
    s.step(NOW)
    assert on_cores(s) == [("backtests", "b2")]                                      # the lane moves on


def test_a_planner_that_breaks_never_stops_the_other_lanes():
    class Broken(Fake):
        def refresh(self, now):
            raise RuntimeError("boom")
    s = sched([Broken("backtests", ["x"]), Fake("formations", ["f1"]), Fake("evolver"), Fake("knowledge")], cores=2,
              ex=Manual)
    s.step(NOW)
    assert ("formations", "f1") in on_cores(s) and "planning failed" in s.planners["backtests"].why_idle


# ---------------- progress: 10% steps, the stop point ----------------
def test_progress_reports_exactly_the_10_percent_steps_and_stops_on_request():
    got, stop = [], threading.Event()
    progress.begin(got.append, stop)
    try:
        for i in range(1, 13):
            progress.part(i, 12)
        assert got == [0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0]
        progress.part(2, 4, outer=True)                                              # the task's own loop speaks
        progress.part(12, 12)                                                        # an inner one doesn't
        stop.set()
        with progress.shielded():
            progress.part(1, 2)                                                      # shielded: never stops
        with pytest.raises(progress.Cancelled):
            progress.part(1, 2)
    finally:
        progress.end()
    t = time.perf_counter()
    for i in range(120_000):                                                         # outside a worker: free
        progress.part(i, 120_000)
    assert time.perf_counter() - t < 1.0


@pytest.fixture(scope="module")
def m1():
    return real_like(55, 5)


def test_a_stopped_backtest_resumes_from_its_checkpoint_with_the_same_numbers(tmp_path, m1):
    from tradelab.backtest.run import backtest
    path = breakout(tmp_path, "M15")
    a, b = datetime(2025, 3, 1, tzinfo=UTC), datetime(2026, 3, 1, tzinfo=UTC)
    whole = backtest(path, "EURUSD", "M15", a, b, cache=BarCache(tmp_path / "bars", Source(m1)))
    stop = threading.Event()
    progress.begin(lambda x: x >= 0.6 and stop.set(), stop)
    try:
        with pytest.raises(progress.Cancelled) as e:
            backtest(path, "EURUSD", "M15", a, b, cache=BarCache(tmp_path / "bars", Source(m1)))
    finally:
        progress.end()
    ck = e.value.checkpoint
    assert ck["month"] == 9 and ck["months"] == 12                                   # stopped at the next month
    ck = pickle.loads(pickle.dumps(ck))                                              # it travels and is kept on disk
    again = backtest(path, "EURUSD", "M15", a, b, cache=BarCache(tmp_path / "bars", Source(m1)), resume=ck)
    for k in ("r", "trades", "pf", "max_dd_r", "sd_r", "trades_r", "trade_log", "data_warning", "m1_bars"):
        assert again[k] == whole[k], k


# ---------------- the planners: the same numbers as one at a time ----------------
_CACHE = {}


def real_bt(doc, symbol, tf, a, b, cache=None, **kw):
    """The real backtest with the test's bars (a module-level function, as a worker needs)."""
    from tradelab.backtest.run import backtest
    return backtest(doc, symbol, tf, a, b, cache=_CACHE["cache"], **kw)


def _run(s, steps=60):
    for _ in range(steps):
        s.step(NOW)
        if not s.running() and not any(p.next() for p in s.planners.values()):
            break


def test_a_backfill_cell_through_the_scheduler_gives_the_numbers_of_run_cell(tmp_path, m1):
    from tradelab.backtest.engine import BackfillEngine
    root = tmp_path / "repo"
    (root / "strategies" / "brk").mkdir(parents=True)
    (root / "strategies" / "brk" / "v1.tsf.yaml").write_text(breakout(tmp_path, "M15").read_text())
    _CACHE["cache"] = BarCache(tmp_path / "bars", Source(m1))
    one = Backfill(root, tmp_path / "one", lambda: BarCache(tmp_path / "bars", Source(m1)), BackfillEngine(),
                   results_dir=tmp_path / "r1")
    cell = Cell("brk", 1, "EURUSD", "M15", "1Y", "strategies/brk/v1.tsf.yaml")
    assert one.run_cell(cell, threading.Event(), now=NOW) == "done"
    bf = Backfill(root, tmp_path / "two", None, BackfillEngine(), results_dir=tmp_path / "r2")
    planner = BackfillPlanner(root, tmp_path / "two", bf, fn=real_bt)
    planner.refresh = (lambda orig: (lambda now: orig(NOW)))(planner.refresh)       # the test's date
    bf.begin = (lambda orig: (lambda c, now=None, save=True: orig(c, NOW, save)))(bf.begin)
    s = sched([planner, Fake("formations"), Fake("evolver"), Fake("knowledge")], cores=2)
    _run(s)
    a = json.loads((tmp_path / "one/research/backfill/brk/v1/EURUSD_M15_1Y.json").read_text())
    b = json.loads((tmp_path / "two/research/backfill/brk/v1/EURUSD_M15_1Y.json").read_text())
    for k in ("r", "trades", "pf", "max_dd_r", "sd_r", "trades_r", "trade_log", "start", "end"):
        assert a[k] == b[k], k
    assert bf.state["cells"][cell.key]["state"] == "done" and "batch" not in bf.state["cells"][cell.key]
    assert (tmp_path / "r2" / "BACKFILL.md").exists()


def test_the_backfill_lane_counts_its_whole_queue_in_years_of_data(tmp_path):
    root = tmp_path
    (root / "strategies" / "a").mkdir(parents=True)
    (root / "strategies" / "a" / "v1.tsf.yaml").write_text("meta: {id: a, version: 1}\nmarket: {symbols: [EURUSD], timeframes: [H1]}\n")
    p = BackfillPlanner(root, tmp_path / "data", Backfill(root, tmp_path / "data", None, object()))
    p.refresh(NOW)
    assert (p.left, p.left_work) == (2, 4.0)                  # 1Y and 3Y; 5Y/10Y are held until 3Y is done
    p.started(p.next()[0])
    assert (p.left, p.left_work) == (1, 3.0)


def test_a_stopped_cell_keeps_its_dates_and_resumes(tmp_path):
    root = tmp_path
    (root / "strategies" / "a").mkdir(parents=True)
    (root / "strategies" / "a" / "v1.tsf.yaml").write_text("meta: {id: a, version: 1}\nmarket: {symbols: [EURUSD], timeframes: [H1]}\n")
    bf = Backfill(root, tmp_path / "data", None, object())
    p = BackfillPlanner(root, tmp_path / "data", bf)
    p.refresh(NOW)
    t = p.next()[0]
    p.started(t)
    p.cancelled(t, {"month": 3, "months": 12, "state": {}, "m1_bars": {}, "costs_v": 2})
    e = bf.state["cells"][t.key]
    assert e["state"] == "paused" and e["period_start"] and "batch" not in e
    p.refresh(NOW)
    t2 = p.next()[0]
    assert t2.key == t.key                                                           # first in the queue
    p.started(t2)
    assert t2.args[3][5]["resume"]["month"] == 3 and t2.meta["resumed"] == 3         # goes on from month 3


def test_a_job_through_the_scheduler_gives_the_answer_of_one_at_a_time_and_writes_knowledge(tmp_path, m1):
    _CACHE["cache"] = BarCache(tmp_path / "bars", Source(m1))
    spec = {"job": "sweep", "strategies": ["brk@v1"], "periods": [PERIOD], "params": {"rr": [2.0, 3.0]}}
    one = job_repo(tmp_path / "a", spec)
    assert J.step(one, tmp_path / "a" / "data", _CACHE["cache"], workers=1) == "job j1 done: 3 runs"
    two = job_repo(tmp_path / "b", spec)
    (two / "knowledge").mkdir()
    (two / "knowledge" / "under_test.md").write_text(
        "# Under test\n\n### K-x-001 · Bigger targets pay\n**Rule:** r.\n**Tested by:** job j1\n**Use:** u.\n",
        encoding="utf-8")
    kn = KnowledgePlanner(two, tmp_path / "b" / "data", fn=real_bt)
    s = sched([Fake("backtests"), Fake("formations"), Fake("evolver"), kn], cores=3)
    _run(s)
    a, b = J.load_state(tmp_path / "a" / "data")["j1"], J.load_state(tmp_path / "b" / "data")["j1"]
    assert b["state"] == "done" and a["runs"].keys() == b["runs"].keys()
    assert all(a["runs"][k]["r"] == b["runs"][k]["r"] and a["runs"][k]["trades"] == b["runs"][k]["trades"] for k in a["runs"])
    assert (two / "results" / "jobs" / "j1.md").read_text().split("\n", 1)[1] == \
        (one / "results" / "jobs" / "j1.md").read_text().split("\n", 1)[1]
    text = (two / "knowledge" / "under_test.md").read_text(encoding="utf-8")
    assert "**Tested by:** job j1\n**Result (job j1, " in text and "→ results/jobs/j1.md" in text


def test_an_empty_queue_ends_the_workers_after_a_while_and_new_work_starts_them_again():
    bt = Fake("backtests", ["b1"])
    t = [1000.0]
    s = Scheduler({p.lane: p for p in (bt, Fake("formations"), Fake("evolver"), Fake("knowledge"))}, 2, Manual, clock=lambda: t[0])
    s.set_on(True)
    s.step(NOW)
    ex = Manual.made[-1]
    ex.end(1, value="b1")
    s.step(NOW)
    assert not s.running() and s.ex is ex                                            # idle, but not for long yet
    t[0] += 60
    s.step(NOW)
    assert s.ex is ex
    t[0] += 61
    s.step(NOW)
    assert s.ex is None and ex.closed                                                # idle 2 minutes: no workers held
    bt.keys += ["b2"]
    s.dirty.add("backtests")
    s.step(NOW)
    assert s.ex is not None and s.ex is not ex and len(s.running()) == 1             # new work: workers again
