"""One scheduler for the research cores (owner, 2026-10-06; docs/CORES.md).

    sched = Scheduler(planners, cores=5, executor=Processes)   # a factory: workers start when research wakes
    sched.set_on(True)
    while ...: sched.step(wait=1.0)          # results in, dead workers out, free cores filled
    sched.status()                           # the panel's Cores card: each core's task now and its next 3

- **Workers**: one long-lived process per core (`research.cores`). A worker belongs to no kind of work: it runs the
  task it is handed (CPU only: a backtest, an event study) and sends the result back. Workers write no state files.
- **Tasks**: every piece of research is a `Task` of one shape, a few minutes at most: a backfill cell, one run of a
  research job, one backtest unit of an evolver search, one formation test, the weekly calibrator or bar check.
- **Planners** (research/planners.py), one per lane, live here in the coordinator: they say what comes next (`next`)
  and record a result (`done`). They are the single writer of every state file, so workers need no locks.
- **The rule**: a free core n (1-4) takes its own lane's next task (lanes.home(n)); only when its lane has none, the
  task of the lane that has waited longest. Cores past 4 always take the longest-waiting task. An `exclusive` task
  (the calibrator, the bar check) runs alone in its lane. A `spare` task (the 5Y/10Y backfill of a track that
  isn't promising) runs only when no lane has another task waiting: the Lab's free time. Tasks are short, so a core lent to another lane comes
  back within one task: no lending, no budget, the limit is simply the number of workers.
- **Sleep** (research OFF: the panel's Sleep, meditation, the schedule; new code): no new task; each running task
  saves its place at its next progress step (research/progress.py: a backtest's engine state after the month it
  reached, a formation's study tracks, the bar check's months) and stops; its planner keeps the place
  (data/research/checkpoints/) and the task resumes there when research wakes. A task that doesn't stop within
  CANCEL_GRACE_S is killed. Then the worker processes end: a sleeping Lab holds no research memory and no CPU.
  Each core keeps showing the task it stopped (`stopped`: the panel greys it with a zzz). A worker that dies (out
  of memory) is started again and its task goes back to its queue; after MAX_DEATHS it is recorded as an error.
- **Tasks left** (`status()["left"]`): every planner counts its whole queue (`left`, `left_work` in years of data,
  Task.weight); the scheduler learns each lane's seconds per year of data from the tasks that end (`rates`, carried
  over a restart by research/worker.py) and estimates when everything queued now is done on all the cores. The
  evolver counts only its current search stage: it searches on by itself after that.
- **Progress**: a worker reports a task's 10% steps (research/progress.py) over the result queue; `status()` holds
  them with a sequence number `seq` that goes up on every change (the panel's live card asks for it every 2 s).
"""
from __future__ import annotations

import logging
import pickle
import queue as queue_mod
import threading
import time
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Callable

from . import lanes, progress

log = logging.getLogger("tradelab.research")
UTC = timezone.utc
CANCEL_GRACE_S = 600           # a stopped task that hasn't saved its place by then is killed with its worker (a
                               # formation test whose FDR trial is recorded finishes its mini-backtests first)
MAX_DEATHS = 3                 # a task whose worker died this often (out of memory) is recorded as an error, not queued
                               # again: a task too big for LAB_RAM_MB would otherwise loop forever (VPS, 2026-10-10)
RATE_KEEP = 0.8                # a lane's seconds per weight: this much of the old value, the rest from the new task
ACTIVE_REFRESH_S = 60          # a planner with work looks at its queue again at least this often
IDLE_REFRESH_S = 300           # a planner with nothing to do looks again after this (owner, 2026-10-06: 5 minutes)


@dataclass
class Task:
    lane: str
    key: str                   # unique in its lane (a cell key, a job run, an evolver unit)
    title: str                 # what the panel shows
    fn: Callable               # a module-level function (pickled by reference): fn(*args) -> a picklable result
    args: tuple = ()
    kind: str = ""             # backfill | jobs | evolver | formations | calibrate | datacheck
    exclusive: bool = False    # runs alone in its lane
    spare: bool = False        # free-time work: taken only when no lane has a task that isn't spare
    weight: float = 1.0        # its work, in years of data for a backtest (the finish estimate)
    measured: bool = True      # reports its progress (False: only its elapsed time is shown)
    meta: dict = field(default_factory=dict)   # the planner's own notes, never sent to a worker


# ---------------- running one task (in a worker, or inline) ----------------
def run_task(n: int, tid: int, fn, args, stop, emit) -> None:
    """Run fn(*args) with progress reported through emit(("progress", n, tid, share)); then emit(("done", n, tid,
    pickled (status, value), seconds)). status: ok | error | cancelled. The result is pickled here, so a result that
    can't travel is an error of this task, never a lost message."""
    progress.begin(lambda x: emit(("progress", n, tid, x)), stop)
    t = time.time()
    try:
        out = ("ok", fn(*args))
    except progress.Cancelled as e:
        out = ("cancelled", e.checkpoint)                    # the place it saved, if it could
    except Exception as e:                                   # noqa: BLE001  the planner records it, the core goes on
        log.exception("research task %s failed", getattr(fn, "__name__", fn))
        out = ("error", f"{type(e).__name__}: {e}"[:300])
    finally:
        progress.end()
    try:
        blob = pickle.dumps(out)
    except Exception as e:                                   # noqa: BLE001
        blob = pickle.dumps(("error", f"the result can't be sent: {type(e).__name__}: {e}"[:300]))
    emit(("done", n, tid, blob, time.time() - t))


def worker_main(n: int, inbox, outbox, stop) -> None:
    """One core's worker process: the tasks it is handed, one after another, until it gets None."""
    logging.basicConfig(level=logging.INFO, format=f"%(asctime)s %(levelname)s [core {n}] %(name)s: %(message)s")
    while True:
        msg = inbox.get()
        if msg is None:
            return
        tid, fn, args = msg
        run_task(n, tid, fn, args, stop, outbox.put)


class Processes:
    """The workers: one process per core, each with its own inbox; one shared outbox for progress and results."""

    def __init__(self, n: int, ctx=None):
        self.ctx = ctx or lanes.context()
        self.outbox = self.ctx.Queue()
        self.stop = self.ctx.Event()
        self.procs: dict[int, tuple] = {}
        for i in range(1, n + 1):
            self._start(i)

    def _start(self, i: int) -> None:
        inbox = self.ctx.Queue()
        p = self.ctx.Process(target=worker_main, args=(i, inbox, self.outbox, self.stop), name=f"research-core{i}",
                             daemon=True)
        p.start()
        self.procs[i] = (p, inbox)

    def submit(self, i: int, tid: int, fn, args) -> None:
        if i not in self.procs:
            self._start(i)
        self.procs[i][1].put((tid, fn, args))

    def alive(self, i: int) -> bool:
        return i in self.procs and self.procs[i][0].is_alive()

    def pids(self) -> list[int]:
        """The live workers' process ids (research/resources.py measures their memory)."""
        return [p.pid for p, _ in self.procs.values() if p.is_alive() and p.pid]

    def restart(self, i: int) -> None:
        """A worker that died, or one killed for a task that didn't stop: a fresh process on that core."""
        p = self.procs.get(i, (None,))[0]
        if p is not None and p.is_alive():
            p.terminate()
            p.join(5)
        self._start(i)

    def poll(self, wait: float = 0.0) -> list:
        out = []
        try:
            out.append(self.outbox.get(timeout=wait) if wait > 0 else self.outbox.get_nowait())
            while True:
                out.append(self.outbox.get_nowait())
        except queue_mod.Empty:
            pass
        return out

    def cancel(self) -> None:
        self.stop.set()

    def resume(self) -> None:
        self.stop.clear()

    def close(self, grace_s: float = 10) -> None:
        for p, inbox in self.procs.values():
            if p.is_alive():
                inbox.put(None)
        end = time.monotonic() + grace_s
        for p, _ in self.procs.values():
            p.join(max(0.0, end - time.monotonic()))
            if p.is_alive():
                p.terminate()
                p.join(5)


class Inline:
    """Tasks run at once in this process (the tests; the same messages as the workers send)."""

    def __init__(self):
        self.msgs: list = []
        self.stop = threading.Event()

    def submit(self, i: int, tid: int, fn, args) -> None:
        run_task(i, tid, fn, args, self.stop, self.msgs.append)

    def alive(self, i: int) -> bool:
        return True

    def pids(self) -> list[int]:
        return []

    def restart(self, i: int) -> None:
        pass

    def poll(self, wait: float = 0.0) -> list:
        out, self.msgs = self.msgs, []
        return out

    def cancel(self) -> None:
        self.stop.set()

    def resume(self) -> None:
        self.stop.clear()

    def close(self, grace_s: float = 0) -> None:
        pass


# ---------------- the scheduler ----------------
@dataclass
class Slot:
    n: int
    home: str | None
    task: Task | None = None
    tid: int = 0
    started: float = 0.0
    started_at: str = ""
    progress: float | None = None
    helping: bool = False
    stopped: dict | None = None   # the task research stopped on this core (shown grey until research wakes)
    last_progress: float | None = None


def msg_progress(slot: Slot, task: Task) -> float | None:
    """The share a stopped task had reached (its last 10% step), None for one that can't measure itself."""
    return slot.last_progress if task.measured else None


def now_iso(t: float | None = None) -> str:
    return datetime.fromtimestamp(time.time() if t is None else t, UTC).isoformat(timespec="seconds")


class Scheduler:
    def __init__(self, planners: dict, cores: int, executor, clock=time.time):
        """`executor`: a factory, executor(cores) -> Processes or Inline, called when research wakes; the workers
        end while it sleeps."""
        self.planners = dict(planners)                       # lane -> planner, in lanes.LANES order
        self.slots = [Slot(i, lanes.home(i)) for i in range(1, max(1, int(cores)) + 1)]
        self.make = executor
        self.ex = None
        self.clock = clock
        self.on = False
        self.paused = True                                   # nothing runs until set_on(True)
        self.cancelled_at: float | None = None
        self.waiting_since: dict[str, float] = {}
        self.refreshed: dict[str, float] = {}
        self.dirty: set[str] = set(self.planners)
        self.seq = 0
        self._tid = 0
        self.last_result: dict | None = None
        self.lane_result: dict[str, dict] = {}
        self.rates: dict[str, float] = {}                    # lane -> seconds per weight (Task.weight), learned
        self.deaths: dict[tuple[str, str], int] = {}          # (lane, key) -> its workers that died, since the start

    # ---------------- what is running ----------------
    def running(self) -> list[Slot]:
        return [s for s in self.slots if s.task is not None]

    def _inflight(self, lane: str) -> list[Task]:
        return [s.task for s in self.slots if s.task is not None and s.task.lane == lane]

    # ---------------- control ----------------
    def set_on(self, on: bool) -> bool:
        """Research ON or OFF (the schedule, the panel's Sleep, meditation). True when it changed."""
        if on == self.on:
            return False
        self.on = on
        if not on and not self.paused:
            self.paused = True
            if self.running() and self.ex is not None:
                self.ex.cancel()                               # each task saves its place, then stops
                self.cancelled_at = self.clock()
        self.seq += 1
        return True

    def kick(self) -> None:
        """New work may have arrived (a pull brought new commits): every planner looks again at the next step."""
        self.dirty |= set(self.planners)

    def stop(self, grace_s: float = CANCEL_GRACE_S) -> None:
        """Before the service exits (new code, SIGTERM): cancel, wait for the tasks to go back, then end the workers."""
        self.set_on(False)
        end = self.clock() + grace_s
        while self.running() and self.clock() < end:
            self.step(wait=0.5)
        for s in self.running():
            self._requeue(s, "the service is stopping")
        self._rest()

    # ---------------- one step ----------------
    def step(self, now: datetime | None = None, wait: float = 0.0) -> bool:
        """Results in, dead workers out, free cores filled. True when anything the panel shows changed."""
        changed = False
        if self.ex is not None:
            for msg in self.ex.poll(wait):
                changed |= self._handle(msg)
            changed |= self._check_dead()
        elif wait > 0:
            time.sleep(min(wait, 1.0))
        if self.paused:
            changed |= self._while_paused()
            if self.paused:
                return self._bump(changed)
        self._refresh(now or datetime.now(UTC))
        changed |= self._fill()
        return self._bump(changed)

    def _bump(self, changed: bool) -> bool:
        if changed:
            self.seq += 1
        return changed

    def _while_paused(self) -> bool:
        if self.running():
            if self.cancelled_at is not None and self.clock() - self.cancelled_at > CANCEL_GRACE_S:
                for s in self.running():                       # didn't stop at a progress step: killed, requeued
                    self._requeue(s, "didn't stop when research paused")
                    self.ex.restart(s.n)
                return True
            return False
        if not self.on:
            if self.ex is not None:                            # asleep: the workers end, their memory is free
                self._rest()
                return True
            return False
        self.paused, self.cancelled_at = False, None           # awake: fresh workers, the stopped tasks resume
        self.ex = self.make(len(self.slots))
        for s in self.slots:
            s.stopped = None
        self.dirty |= set(self.planners)
        return True

    def _rest(self) -> None:
        if self.ex is not None:
            self.ex.close()
            self.ex = None

    def _handle(self, msg) -> bool:
        kind, n, tid = msg[0], msg[1], msg[2]
        slot = self.slots[n - 1] if 1 <= n <= len(self.slots) else None
        if slot is None or slot.task is None or slot.tid != tid:
            return False                                       # a task this scheduler no longer waits for
        if kind == "progress":
            slot.progress = float(msg[3])
            return True
        task, secs = slot.task, float(msg[4])
        status, value = pickle.loads(msg[3])
        self._free(slot)
        planner = self.planners[task.lane]
        if status == "cancelled":
            self._cancelled(planner, task, value)
            slot.stopped = {"title": task.title, "lane": task.lane, "kind": task.kind, "progress": msg_progress(slot, task),
                            "saved": value is not None, "at": now_iso()}
            return True
        try:
            said = planner.done(task, status, value, secs)
        except Exception as e:                                 # noqa: BLE001  a broken record never stops the cores
            log.exception("research %s: recording %s failed", task.lane, task.key)
            said = f"failed to record: {type(e).__name__}: {e}"[:300]
        if status == "ok" and secs > 0 and not task.meta.get("resumed"):
            r, old = secs / max(task.weight, 1e-6), self.rates.get(task.lane)
            self.rates[task.lane] = r if old is None else RATE_KEEP * old + (1 - RATE_KEEP) * r
        res = {"kind": task.kind, "lane": task.lane, "id": task.key, "title": task.title,
               "result": said or status, "at": now_iso(), "seconds": round(secs, 1)}
        if task.kind == "backfill":
            res["cell"] = task.key
        self.last_result = self.lane_result[task.lane] = res
        self.dirty.add(task.lane)
        return True

    def _cancelled(self, planner, task: Task, checkpoint: dict | None = None) -> None:
        try:
            planner.cancelled(task, checkpoint)
        except Exception as e:                                 # noqa: BLE001
            log.exception("research %s: putting %s back failed: %s", task.lane, task.key, e)
        self.dirty.add(task.lane)

    def _requeue(self, slot: Slot, why: str) -> None:
        task = slot.task
        log.warning("research core %d: %s %s goes back to its queue (%s)", slot.n, task.lane, task.title, why)
        self._free(slot)
        self._cancelled(self.planners[task.lane], task)
        if self.paused:
            slot.stopped = {"title": task.title, "lane": task.lane, "kind": task.kind, "progress": None,
                            "saved": False, "at": now_iso()}

    def _give_up(self, slot: Slot, why: str) -> None:
        """The task is recorded as an error with why, so its lane moves on instead of trying it again."""
        task = slot.task
        log.warning("research core %d: %s %s gives up (%s)", slot.n, task.lane, task.title, why)
        self._free(slot)
        self.deaths.pop((task.lane, task.key), None)
        try:
            said = self.planners[task.lane].done(task, "error", why, 0.0)
        except Exception as e:                                 # noqa: BLE001  a broken record never stops the cores
            log.exception("research %s: recording %s failed", task.lane, task.key)
            said = f"failed to record: {type(e).__name__}: {e}"[:300]
        self.last_result = self.lane_result[task.lane] = {
            "kind": task.kind, "lane": task.lane, "id": task.key, "title": task.title, "result": said or why,
            "at": now_iso(), "seconds": 0.0}
        self.dirty.add(task.lane)

    def _free(self, slot: Slot) -> None:
        slot.last_progress = slot.progress
        slot.task, slot.progress, slot.helping, slot.started_at = None, None, False, ""

    def _check_dead(self) -> bool:
        changed = False
        for s in self.slots:
            if self.ex.alive(s.n):
                continue
            if s.task is not None:
                k = (s.task.lane, s.task.key)
                self.deaths[k] = self.deaths.get(k, 0) + 1
                if self.deaths[k] >= MAX_DEATHS:
                    self._give_up(s, f"its worker died {self.deaths[k]} times (out of memory?): too big for this "
                                     "machine's research memory (LAB_RAM_MB)")
                else:
                    self._requeue(s, "its worker died (out of memory?)")
                changed = True
            self.ex.restart(s.n)
        return changed

    def _refresh(self, now: datetime) -> None:
        t = self.clock()
        for lane, p in self.planners.items():
            every = ACTIVE_REFRESH_S if p.tasks else IDLE_REFRESH_S
            if lane not in self.dirty and t - self.refreshed.get(lane, -every) < every:
                continue
            self.dirty.discard(lane)
            self.refreshed[lane] = t
            try:
                p.refresh(now)
            except Exception as e:                             # noqa: BLE001  one broken lane never stops the others
                log.exception("research %s: planning failed: %s", lane, e)
                p.tasks, p.why_idle = [], f"planning failed: {type(e).__name__}: {e}"[:300]

    # ---------------- the rule ----------------
    def available(self, lane: str, n: int = 1) -> list[Task]:
        """The lane's next tasks a free core may take now: none while an exclusive task runs in the lane; an
        exclusive task only once the lane's other tasks have ended, and then alone."""
        p = self.planners.get(lane)
        if p is None:
            return []
        busy = self._inflight(lane)
        if any(t.exclusive for t in busy):
            return []
        out = []
        for t in p.next(max(n, 1) + len(busy)):
            if any(b.key == t.key for b in busy):
                continue
            if t.exclusive:
                if not out and not busy:
                    out = [t]
                break
            out.append(t)
            if len(out) >= n:
                break
        return out

    def _by_wait(self, exclude: str | None = None) -> list[str]:
        """Lanes with tasks waiting, the one that has waited longest first."""
        t = self.clock()
        for lane in self.planners:                             # when did each lane's queue start waiting?
            if self.available(lane):
                self.waiting_since.setdefault(lane, t)
            else:
                self.waiting_since.pop(lane, None)
        order = list(self.planners)
        return sorted((ln for ln in self.waiting_since if ln != exclude),
                      key=lambda ln: (self.waiting_since[ln], order.index(ln)))

    def pick(self, slot: Slot, helping: bool = True) -> tuple[Task | None, bool]:
        """(the task core `slot` takes now, whether it helps another lane); helping=False: only its own lane's. A
        spare task is taken only when no lane has another task waiting (a planner lists its spare tasks last)."""
        own = self.available(slot.home) if slot.home is not None else []
        if own and not own[0].spare:
            return own[0], False
        if not helping:
            return None, False
        lanes_ = self._by_wait(exclude=slot.home)
        for lane in lanes_:
            got = self.available(lane)
            if got and not got[0].spare:
                return got[0], True
        if own:
            return own[0], False
        for lane in lanes_:
            got = self.available(lane)
            if got:
                return got[0], True
        return None, False

    def _fill(self) -> bool:
        """Every free core takes its own lane's task first; only then do the free cores left help the others (so a
        core with an empty lane never takes a task its own lane's core is free to take)."""
        changed = False
        for helping in (False, True):
            changed |= self._fill_pass(helping)
        return changed

    def _fill_pass(self, helping: bool) -> bool:
        changed = False
        for slot in self.slots:
            if slot.task is not None:
                continue
            task, helps = self.pick(slot, helping)
            if task is None:
                continue
            helping_now = helps
            p = self.planners[task.lane]
            try:
                p.started(task)
            except Exception as e:                             # noqa: BLE001  it can't start: the lane plans again
                log.exception("research %s: starting %s failed: %s", task.lane, task.key, e)
                p.tasks = [t for t in p.tasks if t.key != task.key]
                self.dirty.add(task.lane)
                continue
            self._tid += 1
            t = self.clock()
            slot.task, slot.tid, slot.started, slot.started_at = task, self._tid, t, now_iso(t)
            slot.progress, slot.helping = (0.0 if task.measured else None), helping_now
            self.waiting_since[task.lane] = t                  # the lane goes to the back of the line
            changed = True
            self.ex.submit(slot.n, slot.tid, task.fn, task.args)
        return changed

    # ---------------- what the panel shows ----------------
    def next_for(self, slot: Slot, k: int = 3) -> list[dict]:
        """What core `slot` takes next, in order: its lane's queue, or when that is empty the longest-waiting
        lanes' tasks (each with its lane)."""
        if self.paused:
            return []
        if slot.home is not None:
            own = self.available(slot.home, k)
            if own:
                return [{"title": t.title, "lane": t.lane} for t in own]
        out = []
        for lane in self._by_wait(exclude=slot.home):
            out += [{"title": t.title, "lane": t.lane} for t in self.available(lane, k - len(out))]
            if len(out) >= k:
                break
        return out[:k]

    def status(self) -> dict:
        cores = []
        for s in self.slots:
            now = None
            if s.task is not None:
                rate = self.rates.get(s.task.lane)
                now = {"title": s.task.title, "lane": s.task.lane, "kind": s.task.kind, "id": s.task.key,
                       "helping": s.helping, "progress": s.progress, "started_at": s.started_at,
                       "expect_s": round(s.task.weight * rate) if rate else None}   # the panel's smooth progress bar
            cores.append({"n": s.n, "lane": s.home, "now": now, "next": self.next_for(s),
                          "stopped": dict(s.stopped) if s.stopped and now is None else None})
        running = [dict(c["now"]) for c in cores if c["now"]]
        by_lane = {}
        for lane, p in self.planners.items():
            mine = [r for r in running if r["lane"] == lane]
            by_lane[lane] = {"kinds": list(lanes.LANES.get(lane, ())), "running": len(mine),
                             "current_job": mine[0] if mine else None,
                             "queue": [t.title for t in self.available(lane, 3)] if not self.paused else [],
                             "idle_reason": None if mine or p.tasks else p.why_idle,
                             "last_result": self.lane_result.get(lane)}
        return {"seq": self.seq, "cores": cores, "cores_limit": len(self.slots), "cores_in_use": len(running),
                "asleep": self.paused, "workers": self.ex is not None, "left": self.left(),
                "rates": {k: round(v, 2) for k, v in self.rates.items()},
                "jobs_running": running, "lanes": by_lane, "last_result": self.last_result}

    def left(self) -> dict:
        """{tasks, by_lane, eta_s, unknown}: every task still to do (queued and running), and the seconds until all
        are done on all the cores at the learned rates; `unknown` = lanes with work but no rate of their own yet,
        estimated at the other lanes' mean rate (eta_s None while no lane has a rate)."""
        by_lane, work, unknown = {}, 0.0, []
        now = self.clock()
        mean = sum(self.rates.values()) / len(self.rates) if self.rates else None
        for lane, p in self.planners.items():
            run = [s for s in self.slots if s.task is not None and s.task.lane == lane]
            n = int(getattr(p, "left", 0)) + len(run)
            if not n:
                continue
            by_lane[lane] = n
            rate = self.rates.get(lane)
            if rate is None:
                unknown.append(lane)
                if mean is None:
                    continue
                rate = mean
            mine = float(getattr(p, "left_work", 0.0)) * rate
            for s in run:                                    # what a running task still needs
                need = s.task.weight * rate
                done = need * s.progress if s.progress is not None else now - s.started
                mine += max(need - done, 0.0)
            work += mine
        return {"tasks": sum(by_lane.values()), "by_lane": by_lane, "unknown": unknown,
                "eta_s": round(work / max(len(self.slots), 1)) if mean is not None else None}
