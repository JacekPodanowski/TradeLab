"""The VPS's tasks share its memory (research/memory.py, the scheduler's budget; owner 2026-10-11, T-116,
docs/CORES.md -> Memory): every core stays, a task starts when its learned need fits, a heavy task keeps the room of
several slots (up to all) and the others backfill only what doesn't delay it."""
import pickle
from datetime import datetime, timezone

from tradelab.research import memory as M
from tradelab.research.scheduler import Scheduler, Task

from .test_research_scheduler import Fake, Manual, on_cores

UTC = timezone.utc
NOW = datetime(2026, 10, 11, tzinfo=UTC)


def task(kind="backfill", size=("orb", "M1", "10Y"), key="k"):
    return Task("backtests", key, key, print, kind=kind, size=size)


# ---------------- the model: what a task needs ----------------
def test_levels_go_from_the_most_alike_to_the_kind():
    assert M.levels(task()) == ["backfill|orb|M1|10Y", "backfill|*|M1|10Y", "backfill|*|M1|*", "backfill"]
    assert M.levels(task(kind="formations", size=())) == ["formations"]


def test_the_estimate_comes_from_the_most_alike_tasks_measured(tmp_path):
    m = M.Model(tmp_path)
    assert m.estimate(task()) == M.DEFAULT_MB and not m.known(task())
    m.observe(task(size=("orb", "M1", "10Y")), 2000)
    m.observe(task(size=("orb", "M15", "1Y")), 300)
    assert m.estimate(task(size=("orb", "M1", "10Y"))) == int(2000 * M.MARGIN)
    assert m.estimate(task(size=("ema", "M1", "10Y"))) == int(2000 * M.MARGIN)     # another family, same tf+period
    assert m.estimate(task(size=("ema", "M15", "1Y"))) == int(300 * M.MARGIN)      # not the M1 10Y peak
    assert m.estimate(task(size=("ema", "H1", "3Y"))) == int(2000 * M.MARGIN)      # only the kind is known: its max
    assert M.Model(tmp_path).peaks == m.peaks                                      # kept in data/research/memory.json


def test_only_the_last_peaks_count(tmp_path):
    m = M.Model()
    m.observe(task(), 3000)
    for _ in range(M.KEEP):
        m.observe(task(), 500)
    assert m.estimate(task()) == int(500 * M.MARGIN)


def test_a_task_whose_worker_died_needs_more_but_never_more_than_all_the_room():
    m = M.Model()
    m.observe(task(), 1000)
    assert abs(m.died(task()) - 1000 * M.MARGIN * M.DIED_FACTOR) <= 2            # 1.5 x what it was told
    assert m.died(task(), cap_mb=2000) <= 2000


def test_the_budget_counts_running_tasks_at_their_estimate_or_their_use_and_the_idle_workers():
    rss = {1: 900, 2: 100, 3: None}
    b = M.Budget(5632, M.Model(), rss=lambda p: rss.get(p), headroom_mb=0)
    assert b.total == 5632 - M.COORDINATOR_MB
    assert b.free([(600, 1), (1500, 2)], [3, None]) == b.total - 900 - 1500 - 2 * M.IDLE_MB
    assert b.need(task()) == M.DEFAULT_MB


# ---------------- the scheduler with a budget ----------------
class Needs:
    """A model whose estimate is set per task key (default 500 MB); it records what it learns."""

    def __init__(self, needs=None):
        self.needs, self.seen, self.dead, self.unknown = dict(needs or {}), [], [], set()

    def estimate(self, t):
        return self.needs.get(t.key, 500)

    def observe(self, t, mb):
        self.seen.append((t.key, mb))

    def known(self, t):
        return t.key not in self.unknown

    def died(self, t, cap_mb=None, seen_mb=None):
        self.dead.append(t.key)
        self.needs[t.key] = min(int(max(self.estimate(t), seen_mb or 0) * 1.5), cap_mb or 10 ** 9)
        return self.needs[t.key]


class Clock:
    def __init__(self):
        self.t = 1000.0

    def __call__(self):
        return self.t


def build(keys, needs=None, cores=4, ram=5632, rss=None, clock=None, remote=None, headroom=0):
    bt = Fake("backtests", keys)
    others = [Fake("formations"), Fake("evolver"), Fake("knowledge")]
    budget = M.Budget(ram, Needs(needs), rss=rss or (lambda p: None), headroom_mb=headroom)
    s = Scheduler({p.lane: p for p in [bt, *others]}, cores, Manual, clock=clock or Clock(), remote=remote,
                  budget=budget)
    s.set_on(True)
    return s, bt


def test_every_core_runs_while_the_tasks_fit_where_the_peak_rule_gave_one_worker():
    s, _ = build(["a", "b", "c", "d", "e"], needs={k: 900 for k in "abcde"})
    s.step(NOW)
    assert len(s.running()) == 4                                     # 4 x 900 + 400 fits 5632; the old rule: 1
    assert s.reserved is None and s.status()["memory"]["free_mb"] == 5232 - 4 * 900


def test_a_heavy_task_waits_with_its_room_kept_and_takes_all_the_slots():
    s, bt = build(["a", "b", "H", "c", "d"], needs={"H": 4800})
    s.step(NOW)
    assert on_cores(s) == [("backtests", "a"), ("backtests", "b"), None, None]   # c, d would delay H (no rates)
    st = s.status()
    assert st["memory"]["reserved"]["title"] == "backtests H" and st["cores"][2]["held"]["need_mb"] == 4800
    ex = Manual.made[-1]
    ex.end(1, value="a")
    s.step(NOW)
    assert on_cores(s)[0] is None and s.reserved is not None         # b still holds 500: H waits, nothing else starts
    ex.end(2, value="b")
    s.step(NOW)
    assert ("backtests", "H") in on_cores(s) and len(s.running()) == 1   # alone: the idle workers' room too
    assert s.reserved["task"].key == "c"                            # the next waits for H's room
    assert s.status()["cores_local"] == 4 and s.status()["workers"]  # the pool keeps its 4 cores


def test_a_task_bigger_than_all_the_memory_still_runs_alone():
    s, _ = build(["H", "a"], needs={"H": 99999})
    s.step(NOW)
    assert on_cores(s)[0] == ("backtests", "H") and len(s.running()) == 1   # its need is capped at all the room
    assert s.status()["cores"][0]["now"]["need_mb"] == s.budget.total


def test_a_short_task_backfills_while_the_heavy_one_waits_and_a_long_one_doesnt():
    clock = Clock()
    s, bt = build(["a10y", "H"], needs={"a10y": 3000, "H": 4000, "short": 700, "long10y": 700}, clock=clock)
    s.rates = {"backtests": 40.0}                                    # 40 s per year of data
    s.step(NOW)
    assert on_cores(s)[0] == ("backtests", "a10y") and s.reserved["task"].key == "H"
    s.slots[0].started -= 100                                        # a10y (400 s) ends in 300 s: H's room then
    bt.keys += ["short", "long10y"]                                  # 40 s and 400 s
    s.dirty.add("backtests")
    s.step(NOW)
    assert {x[1] for x in on_cores(s) if x} == {"a10y", "short"}   # long10y would delay H: it waits
    assert s.reserved["task"].key == "H"


def test_a_small_task_that_fits_beside_the_heavy_one_starts_at_once():
    s, _ = build(["a", "H", "small"], needs={"a": 3000, "H": 3000, "small": 300})
    s.step(NOW)
    assert {x[1] for x in on_cores(s) if x} == {"a", "small"}      # 5232 - 3000 (H) - 300 leaves room at H's start


def test_a_measured_peak_teaches_the_model_and_a_dead_worker_raises_the_need():
    s, _ = build(["a", "b"], needs={"a": 600, "b": 600})
    s.step(NOW)
    ex = Manual.made[-1]
    tid = s.slots[0].tid
    ex.msgs.append(("done", 1, tid, pickle.dumps(("ok", "a")), 5.0, 812))
    s.step(NOW)
    assert s.budget.model.seen == [("a", 812)]
    ex.dead.add(2)
    s.step(NOW)
    assert s.budget.model.dead == ["b"] and s.budget.model.needs["b"] == 900


def test_the_budget_keeps_headroom_off_the_plan():
    b = M.Budget(5632, M.Model(), rss=lambda p: None)
    assert b.headroom == int(5632 * M.HEADROOM_SHARE) and b.total == 5632 - M.COORDINATOR_MB - b.headroom
    assert M.headroom(1000) == M.HEADROOM_MIN_MB and M.headroom(0) == 0


def test_a_failed_tasks_peak_teaches_the_model_too():
    s, _ = build(["a"])
    s.step(NOW)
    ex = Manual.made[-1]
    ex.msgs.append(("done", 1, s.slots[0].tid, pickle.dumps(("error", "MemoryError")), 5.0, 2100))
    s.step(NOW)
    assert s.budget.model.seen == [("a", 2100)]


def test_two_unmeasured_tasks_never_run_together():
    s, _ = build(["u1", "u2", "k"])
    s.budget.model.unknown |= {"u1", "u2"}
    s.step(NOW)
    assert {x[1] for x in on_cores(s) if x} == {"u1", "k"}         # u2 waits until u1's peak is learned


def test_the_guard_stops_the_biggest_task_before_the_cap():
    rss = {}
    s, _ = build(["a", "b"], rss=lambda p: rss.get(p))
    s.step(NOW)
    ex = Manual.made[-1]
    ex.pid = lambda i: 100 + i
    rss[101], rss[102] = 600, int(M.GUARD_SHARE * 5632)             # b grew far past its 500 MB estimate
    s.step(NOW)
    assert 2 in ex.restarted and s.budget.model.dead == ["b"]
    assert s.budget.model.needs["b"] >= int(M.GUARD_SHARE * 5632)   # it waits for what it really held
    assert all(sl.task is None or sl.task.key != "b" or sl.n != 2 for sl in s.slots)


def test_the_guard_leaves_tasks_alone_under_the_line():
    rss = {}
    s, _ = build(["a", "b"], rss=lambda p: rss.get(p))
    s.step(NOW)
    ex = Manual.made[-1]
    ex.pid = lambda i: 100 + i
    rss[101], rss[102] = 900, 1200
    s.step(NOW)
    assert not ex.restarted and s.budget.model.dead == []


def test_a_worker_holding_much_after_its_task_starts_fresh():
    rss = {}
    s, _ = build(["a"], rss=lambda p: rss.get(p))
    s.step(NOW)
    ex = Manual.made[-1]
    ex.pid = lambda i: 100 + i
    rss[101] = M.RECYCLE_MB + 1
    ex.end(1, value="a")
    s.step(NOW)
    assert 1 in ex.restarted


def test_the_pc_takes_the_task_that_needs_the_most_memory():
    from .test_research_remote import Lane, hello, setup
    bt = Lane("backtests", [("a", "backfill", 1.0), ("H", "backfill", 1.0), ("b", "backfill", 1.0)])
    s, hub, _, _ = setup(local=4, lanes=[bt, Lane("formations"), Lane("evolver"), Lane("knowledge")])
    s.budget = M.Budget(5632, Needs({"a": 3000, "H": 4800, "b": 300}), rss=lambda p: None, headroom_mb=0)
    s.make, s.ex = Manual, None
    s.paused, s.on = True, False
    s.set_on(True)
    hello(hub, free=1, cores=1)
    s.step(NOW)
    pc = [sl for sl in s.slots if sl.remote][0]
    assert pc.task.key == "H" and s.reserved is None                # the heavy one went to the PC: nothing is kept
    s.step(NOW)
    assert {sl.task.key for sl in s.slots if sl.task} == {"a", "H", "b"}


def test_three_cores_work_the_same():
    s, _ = build(["a", "b", "c", "d"], needs={k: 1300 for k in "abcd"}, cores=3, ram=4000)
    s.step(NOW)
    assert len(s.running()) == 2 and s.reserved["task"].key == "c"  # (4000-400) - 2*1300 < 1300
    assert s.status()["cores_local"] == 3


def test_occupancy_counts_busy_cores_and_the_wait():
    clock = Clock()
    s, _ = build(["a", "b"], clock=clock)
    s.step(NOW)                                                      # both start at once: wait 0
    clock.t += 60
    s.step(NOW)
    o = s.occupancy()
    assert o["avg_busy"] == 2.0 and o["idle_while_waiting"] == 0 and o["started"] == 2 and o["wait_mean_s"] == 0
    assert s.occupancy(reset=True)["hours"] == round(60 / 3600, 2) and s.occupancy()["started"] == 0


# ---------------- before and after: a day of the VPS's mix, simulated ----------------
def simulate(cores, budget_mb, tasks, peak_rule=False):
    """tasks: [(arrival_s, seconds, need_mb)] in order. peak_rule: the old rule (workers = budget // max need).
    Returns (mean busy cores while work ran or waited, mean wait in s)."""
    if peak_rule:                                                    # the highest peak +20% sizes every worker
        cores = max(1, min(cores, budget_mb // int(max(n for _, _, n in tasks) * 1.2)))
    keys = [f"t{i}" for i in range(len(tasks))]
    clock = Clock()
    bt = Fake("backtests", [])
    planners = {p.lane: p for p in [bt, Fake("formations"), Fake("evolver"), Fake("knowledge")]}
    budget = None if peak_rule else M.Budget(budget_mb + M.COORDINATOR_MB, Needs(
        {k: n for k, (_, _, n) in zip(keys, tasks)}), rss=lambda p: None, headroom_mb=0)
    s = Scheduler(planners, cores, Manual, clock=clock, budget=budget)
    s.set_on(True)
    s.rates = {"backtests": float(tasks[0][1])}                     # its learned time (every task's weight is 1)
    ends, i, t0 = {}, 0, clock.t
    while i < len(tasks) or s.running() or bt.keys:
        while i < len(tasks) and tasks[i][0] <= clock.t - t0:
            bt.keys.append(keys[i])
            i += 1
        s.dirty.add("backtests")
        ex = Manual.made[-1] if s.ex is not None else None
        for sl in s.slots:
            if sl.task is not None and ends.setdefault(sl.tid, clock.t + tasks[keys.index(sl.task.key)][1]) <= clock.t:
                ex.end(sl.n, value=sl.task.key)
        s.step(NOW)
        clock.t += 10
    o = s.occupancy()
    return o["avg_busy"], o["wait_mean_s"]


def test_the_budget_beats_the_peak_rule_on_a_mix_with_one_heavy_kind():
    # the VPS on 2026-10-10: one kind peaked at 2306 MB (the peak rule: 1 worker of 5632 MB); most tasks are small
    tasks = [(i * 30, 600, 2300 if i % 10 == 0 else 450) for i in range(60)]
    old_busy, old_wait = simulate(4, 5632 - 400, tasks, peak_rule=True)
    new_busy, new_wait = simulate(4, 5632 - 400, tasks)
    assert old_busy <= 1.0 and new_busy > 3 * old_busy * 0.9 and new_wait < old_wait / 3


def test_research_status_sums_the_last_day_of_occupancy(tmp_path):
    import json

    from tradelab.cli import _occupancy_day
    (tmp_path / "research").mkdir()
    rows = [{"hours": 1.0, "slots": 4, "avg_busy": 4.0, "idle_while_waiting": 0.0, "started": 30, "wait_mean_s": 100},
            {"hours": 0.5, "slots": 4, "avg_busy": 1.0, "idle_while_waiting": 3.0, "started": 10, "wait_mean_s": 500},
            {"hours": 0.0, "slots": 4, "avg_busy": None, "started": 0}]
    (tmp_path / "research" / "occupancy.jsonl").write_text("\n".join(json.dumps(r) for r in rows), encoding="utf-8")
    d = _occupancy_day(tmp_path)
    assert d == {"hours": 1.5, "slots": 4, "avg_busy": 3.0, "idle_while_waiting": 1.0, "started": 40, "wait_mean_s": 200}
    assert _occupancy_day(tmp_path / "none") is None
