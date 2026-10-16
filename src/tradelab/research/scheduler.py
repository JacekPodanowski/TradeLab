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
- **The PC helper** (`remote`: research/remote.Hub, LAB_MODE=vps; docs/CORES.md -> The PC helper): its workers are
  extra cores after the VPS's own (`Slot.remote`, as many as the helper offers now). A remote core belongs to no lane
  and takes the heaviest task it can run alone (`remote.leasable`: a 10Y cell, an evolver unit) once the VPS's own
  cores have taken theirs. A lease the helper stops renewing puts its task back in the queue (not a worker death); a
  task the helper refuses (its files differ) runs on the VPS. Each lane learns its seconds per year of data on each
  machine (`rates`, `rates_pc`), and `left()` estimates the finish both ways: with the PC and on the VPS alone.
"""
from __future__ import annotations

import logging
import os
import pickle
import queue as queue_mod
import threading
import time
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Callable

from ..idle import release_memory
from . import lanes, progress
from . import memory as memory_mod
from . import remote as remote_mod

log = logging.getLogger("tradelab.research")
UTC = timezone.utc
CANCEL_GRACE_S = 600           # a stopped task that hasn't saved its place by then is killed with its worker (a
                               # formation test whose FDR trial is recorded finishes its mini-backtests first)
REMOTE_PICK = 12               # a remote core picks the heaviest of each lane's next this many tasks
PICK_DEPTH = 12                # with a memory budget, a core looks this deep into each lane for a task that fits
MAX_DEATHS = 3                # a task whose worker died this often (out of memory) is recorded as an error, not queued
                               # again: a task too big for LAB_RAM_MB would otherwise loop forever (VPS, 2026-10-10)
RATE_KEEP = 0.8                # a lane's seconds per weight: this much of the old value, the rest from the new task
ACTIVE_REFRESH_S = 60          # a planner with work looks at its queue again at least this often
IDLE_EXIT_S = 120              # nothing running and nothing to take for this long: the workers end, their memory is free (T-99)
IDLE_REFRESH_S = 300           # a planner with nothing to do looks again after this (owner, 2026-10-06: 5 minutes)


@dataclass
class Task:
    lane: str
    key: str                   # unique in its lane (a cell key, a job run, an evolver unit)
    title: str                 # what the panel shows
    fn: Callable               # a module-level function (pickled by reference): fn(*args) -> a picklable result
    args: tuple = ()
    kind: str = ""             # backfill | jobs | evolver | formations | calibrate | datacheck | discover | baselines
    exclusive: bool = False    # runs alone in its lane
    spare: bool = False        # free-time work: taken only when no lane has a task that isn't spare
    weight: float = 1.0        # its work, in years of data for a backtest (the finish estimate)
    measured: bool = True      # reports its progress (False: only its elapsed time is shown)
    size: tuple = ()           # (family, timeframe, period): what the memory model learns it by (research/memory.py)
    meta: dict = field(default_factory=dict)   # the planner's own notes, never sent to a worker


# ---------------- running one task (in a worker, or inline) ----------------
def run_task(n: int, tid: int, fn, args, stop, emit) -> None:
    """Run fn(*args) with progress reported through emit(("progress", n, tid, share)); then emit(("done", n, tid,
    pickled (status, value), seconds, peak MB)). status: ok | error | cancelled. The result is pickled here, so a result
    that can't travel is an error of this task, never a lost message. The peak is the task's own highest memory (its
    worker's high-water mark reset before it; None where it can't be read): the memory model learns from it. The PC
    helper reads only the first five fields."""
    reset = memory_mod.reset_peak()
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
    emit(("done", n, tid, blob, time.time() - t, memory_mod.own_peak_mb() if reset else None))


def worker_main(n: int, inbox, outbox, stop) -> None:
    """One core's worker process: the tasks it is handed, one after another, until it gets None."""
    logging.basicConfig(level=logging.INFO, format=f"%(asctime)s %(levelname)s [core {n}] %(name)s: %(message)s")
    if os.environ.get("TRADELAB_HELPER") == "1":            # the PC helper's workers: the lowest priority Linux has,
        try:                                                 # so the owner's programs win at once (T-100)
            os.sched_setscheduler(0, os.SCHED_IDLE, os.sched_param(0))
        except (AttributeError, OSError):
            pass
    while True:
        msg = inbox.get()
        if msg is None:
            return
        tid, fn, args = msg
        run_task(n, tid, fn, args, stop, outbox.put)


class Processes:
    """The workers: one process per core, each with its own inbox and its own stop event (cancel() sets them all,
    cancel_one(i) one: the PC helper sheds single tasks, T-100); one shared outbox for progress and results."""

    def __init__(self, n: int, ctx=None):
        self.ctx = ctx or lanes.context()
        self.outbox = self.ctx.Queue()
        self.cancelled = False
        self.held: set[int] = set()                          # cores stopped one by one (cancel_one)
        self.stops: dict[int, object] = {}
        self.procs: dict[int, tuple] = {}
        for i in range(1, n + 1):
            self._start(i)

    def _start(self, i: int) -> None:
        inbox, stop = self.ctx.Queue(), self.ctx.Event()
        if self.cancelled or i in self.held:
            stop.set()
        p = self.ctx.Process(target=worker_main, args=(i, inbox, self.outbox, stop), name=f"research-core{i}",
                             daemon=True)
        p.start()
        self.procs[i], self.stops[i] = (p, inbox), stop

    def submit(self, i: int, tid: int, fn, args) -> None:
        if i not in self.procs:
            self._start(i)
        self.procs[i][1].put((tid, fn, args))

    def alive(self, i: int) -> bool:
        return i in self.procs and self.procs[i][0].is_alive()

    def pids(self) -> list[int]:
        """The live workers' process ids."""
        return [p.pid for p, _ in self.procs.values() if p.is_alive() and p.pid]

    def pid(self, i: int) -> int | None:
        """Core i's worker's process id (the memory budget reads its memory), None when it has none."""
        p = self.procs.get(i, (None,))[0]
        return p.pid if p is not None and p.is_alive() else None

    def end(self, i: int) -> None:
        """Core i's worker ends and is forgotten (the PC helper gives a core back); a dead one is only forgotten."""
        p, inbox = self.procs.pop(i, (None, None))
        self.stops.pop(i, None)
        self.held.discard(i)
        if p is not None and p.is_alive():
            inbox.put(None)

    def kill(self, i: int) -> None:
        """Core i's worker is killed now, mid-task, and forgotten (the PC helper gives its task back)."""
        p, _ = self.procs.pop(i, (None, None))
        self.stops.pop(i, None)
        self.held.discard(i)
        if p is not None and p.is_alive():
            p.terminate()
            p.join(5)

    def restart(self, i: int) -> None:
        """A worker that died, or one killed for a task that didn't stop: a fresh process on that core."""
        p = self.procs.get(i, (None,))[0]
        if p is not None and p.is_alive():
            p.terminate()
            p.join(5)
        self.held.discard(i)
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
        self.cancelled = True
        for ev in self.stops.values():
            ev.set()

    def resume(self) -> None:
        self.cancelled = False
        for i, ev in self.stops.items():
            if i not in self.held:
                ev.clear()

    def cancel_one(self, i: int) -> None:
        """Core i's task saves its place and stops (the others go on); its next task starts after resume_one(i)."""
        self.held.add(i)
        if i in self.stops:
            self.stops[i].set()

    def resume_one(self, i: int) -> None:
        self.held.discard(i)
        if i in self.stops and not self.cancelled:
            self.stops[i].clear()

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

    def end(self, i: int) -> None:
        pass

    def kill(self, i: int) -> None:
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
    remote: bool = False          # one of the PC helper's cores (research/remote.py)
    need: int = 0                 # the memory its task was started with (MB, the budget's estimate; 0: no budget)
    seen: int = 0                 # the most its worker was seen holding during the task (MB; the guard reads it)
    known: bool = True            # its task's memory was measured before (False: an unknown task, one at a time)


def msg_progress(slot: Slot, task: Task) -> float | None:
    """The share a stopped task had reached (its last 10% step), None for one that can't measure itself."""
    return slot.last_progress if task.measured else None


def now_iso(t: float | None = None) -> str:
    return datetime.fromtimestamp(time.time() if t is None else t, UTC).isoformat(timespec="seconds")


class Scheduler:
    def __init__(self, planners: dict, cores: int, executor, clock=time.time, remote=None, budget=None):
        """`executor`: a factory, executor(cores) -> Processes or Inline, called when research wakes; the workers
        end while it sleeps. `remote`: the PC helper's hub (research/remote.Hub), or None. `budget`: the memory the
        VPS's tasks share (research/memory.Budget; None: no limit, every free core takes a task)."""
        self.planners = dict(planners)                       # lane -> planner, in lanes.LANES order
        self.local_n = max(1, int(cores))
        self.slots = [Slot(i, lanes.home(i)) for i in range(1, self.local_n + 1)]
        self.remote = remote
        self.local_only: set[tuple[str, str]] = set()        # (lane, key) the helper refused: they run here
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
        self.rates_pc: dict[str, float] = {}                 # the same on the PC helper's cores
        self.idle_since: float | None = None                 # since when nothing runs and nothing waits
        self.deaths: dict[tuple[str, str], int] = {}          # (lane, key) -> its workers that died, since the start
        self.budget = budget
        self.reserved: dict | None = None                    # the heavy task the memory is kept for: {task, need, since}
        self.first_seen: dict[tuple[str, str], float] = {}   # (lane, key) -> when it entered its lane's next tasks
        self._occ_at: float | None = None
        self.occ = self._occ_new()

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
            if self.running() and (self.ex is not None or self.remote is not None):
                if self.ex is not None:
                    self.ex.cancel()                           # each task saves its place, then stops
                if self.remote is not None:
                    self.remote.cancel()                       # the helper's too: their places come back here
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
            if s.remote:
                self.remote.drop(s.n)
        self._rest()

    # ---------------- one step ----------------
    def step(self, now: datetime | None = None, wait: float = 0.0) -> bool:
        """Results in, dead workers out, free cores filled. True when anything the panel shows changed."""
        changed = False
        if self.ex is not None:
            for msg in self.ex.poll(wait):
                changed |= self._handle(msg)
            changed |= self._check_dead()
            changed |= self._guard()
        elif wait > 0:
            time.sleep(min(wait, 1.0))
        if self.remote is not None:
            for msg in self.remote.poll():
                changed |= self._handle(msg)
            changed |= self._check_remote()
        if self.paused:
            changed |= self._sync_remote()                    # asleep: the helper's free cores go
            changed |= self._while_paused()
            if self.paused:
                return self._bump(changed)
        self._refresh(now or datetime.now(UTC))
        changed |= self._sync_remote()
        changed |= self._fill()
        changed |= self._idle_rest()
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
                    if s.remote:
                        self.remote.drop(s.n)
                    elif self.ex is not None:
                        self.ex.restart(s.n)
                return True
            return False
        if not self.on:
            if self.ex is not None:                            # asleep: the workers end, their memory is free
                self._rest()
                return True
            return False
        self.paused, self.cancelled_at = False, None           # awake: fresh workers, the stopped tasks resume
        self.ex = self.make(self.local_n)
        if self.remote is not None:
            self.remote.resume()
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
        if kind == "refused":                                  # the helper's files differ: it runs here instead
            self.local_only.add((slot.task.lane, slot.task.key))
            self._requeue(slot, f"the PC helper refused it: {msg[3]}")
            return True
        if kind == "died":                                     # the helper's worker died, or the helper restarted
            self._died(slot, msg[3])
            return True
        if kind == "returned":                                 # the helper gave it back unfinished (its Sleep)
            self._requeue(slot, f"the PC helper gave it back: {msg[3]}")
            return True
        task, secs = slot.task, float(msg[4])
        status, value = pickle.loads(msg[3])
        self._free(slot)
        if not slot.remote and self.budget is not None:
            peak = msg[5] if len(msg) > 5 else None
            if peak:                                           # a failed or stopped task's peak counts too (T-162)
                self.budget.model.observe(task, int(peak))
            self._recycle(slot)
        planner = self.planners[task.lane]
        if status == "cancelled":
            self._cancelled(planner, task, value)
            if slot.remote and not self.paused:                # the PC helper shed it (T-100): it resumes at once
                return True
            slot.stopped = {"title": task.title, "lane": task.lane, "kind": task.kind, "progress": msg_progress(slot, task),
                            "saved": value is not None, "at": now_iso()}
            return True
        try:
            said = planner.done(task, status, value, secs)
        except Exception as e:                                 # noqa: BLE001  a broken record never stops the cores
            log.exception("research %s: recording %s failed", task.lane, task.key)
            said = f"failed to record: {type(e).__name__}: {e}"[:300]
        if status == "ok" and secs > 0 and not task.meta.get("resumed"):
            rates = self.rates_pc if slot.remote else self.rates
            r, old = secs / max(task.weight, 1e-6), rates.get(task.lane)
            rates[task.lane] = r if old is None else RATE_KEEP * old + (1 - RATE_KEEP) * r
        res = {"kind": task.kind, "lane": task.lane, "id": task.key, "title": task.title,
               "result": said or status, "at": now_iso(), "seconds": round(secs, 1)}
        if task.kind == "backfill":
            res["cell"] = task.key
        if slot.remote:
            res["pc"] = True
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
        slot.task, slot.progress, slot.helping, slot.started_at, slot.need = None, None, False, "", 0
        slot.seen, slot.known = 0, True

    def _pid(self, n: int) -> int | None:
        pid = getattr(self.ex, "pid", None) if self.ex is not None else None
        return pid(n) if pid is not None else None

    def _recycle(self, slot: Slot) -> None:
        """A worker that still holds over RECYCLE_MB after its task (Python keeps its heap) starts fresh, so the
        memory goes back before the next task is sized against it."""
        if self.ex is None:
            return
        held = self.budget.rss(self._pid(slot.n))
        if held and held > memory_mod.RECYCLE_MB:
            log.info("research core %d: its worker holds %d MB after its task: started fresh", slot.n, held)
            self.ex.restart(slot.n)

    def _check_dead(self) -> bool:
        changed = False
        for s in self.slots:
            if s.remote or self.ex.alive(s.n):
                continue
            if s.task is not None:
                self._died(s, "its worker died (out of memory?)")
                changed = True
            self.ex.restart(s.n)
        return changed

    def _died(self, s: Slot, why: str) -> None:
        k = (s.task.lane, s.task.key)
        if self.budget is not None and not s.remote:           # out of memory, likely: it needs more room next time
            need = self.budget.model.died(s.task, self.budget.total, seen_mb=s.seen or None)
            log.warning("research core %d: %s %s now needs ~%d MB", s.n, s.task.lane, s.task.title, need)
        self.deaths[k] = self.deaths.get(k, 0) + 1
        if self.deaths[k] >= MAX_DEATHS:
            self._give_up(s, f"its worker died {self.deaths[k]} times (out of memory?): too big for this "
                             "machine's research memory (LAB_RAM_MB)")
        else:
            self._requeue(s, why)

    def _guard(self) -> bool:
        """The memory guard (T-162): each running task's worker is read; when the workers and the coordinator hold
        GUARD_SHARE of LAB_RAM_MB, the task holding the most is stopped now (its worker ends, the task goes back to its
        queue needing what it held x DIED_FACTOR), before the kernel kills a process at the cap, maybe the
        coordinator itself. It counts as a death (MAX_DEATHS)."""
        if self.budget is None or self.ex is None:
            return False
        used, top = 0, None
        for s in self._local():
            mb = self.budget.rss(self._pid(s.n)) or 0
            used += mb
            if s.task is not None:
                s.seen = max(s.seen, mb)
                if top is None or mb > top[0]:
                    top = (mb, s)
        if top is None or not self.budget.over_guard(used + self.budget.coordinator_mb()):
            return False
        mb, s = top
        log.warning("research core %d: the Lab holds %d MB of %d: %s (%d MB) is stopped to keep the others", s.n,
                    used + self.budget.coordinator_mb(), self.budget.ram_mb, s.task.title, mb)
        self._died(s, f"stopped by the memory guard at {mb} MB")
        self.ex.restart(s.n)
        return True

    def _check_remote(self) -> bool:
        """A remote core whose lease ran out (the PC slept, the link fell): its task goes back to its queue."""
        changed = False
        for s in self.slots:
            if s.remote and s.task is not None and not self.remote.alive(s.n):
                self._requeue(s, "the PC helper stopped renewing its lease")
                self.remote.drop(s.n)
                changed = True
        return changed

    def _sync_remote(self) -> bool:
        """As many remote cores as the helper offers now (none while asleep): new ones at the end, free ones taken
        from the end (a busy one stays until its task ends or its lease runs out)."""
        if self.remote is None:
            return False
        want = 0 if self.paused else self.remote.capacity()
        changed = False
        while sum(s.remote for s in self.slots) < want:
            self.slots.append(Slot(len(self.slots) + 1, None, remote=True))
            changed = True
        while sum(s.remote for s in self.slots) > want and self.slots[-1].remote and self.slots[-1].task is None:
            self.slots.pop()
            changed = True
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
            seen = {(lane, tk.key) for tk in p.tasks}          # a task's wait starts when it enters the next tasks
            for k in [k for k in self.first_seen if k[0] == lane and k not in seen]:
                del self.first_seen[k]
            for k in seen:
                self.first_seen.setdefault(k, t)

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
        spare task is taken only when no lane has another task waiting (a planner lists its spare tasks last). With a
        memory budget: the first task in that order that may start now (`_admit`)."""
        for task, helps in self._candidates(slot, helping):
            if self._admit(slot, task):
                return task, helps
        return None, False

    def _candidates(self, slot: Slot, helping: bool):
        """The tasks core `slot` may take, in the rule's order: its own lane's, then (helping) the longest-waiting
        lanes', then the spare ones. Without a memory budget only each lane's first counts (the first is taken)."""
        if slot.remote:
            if helping:
                t = self._pick_remote()
                if t is not None:
                    yield t, False
            return
        depth = PICK_DEPTH if self.budget is not None else 1
        own = self.available(slot.home, depth) if slot.home is not None else []
        yield from ((t, False) for t in own if not t.spare)
        if not helping:
            return
        lanes_ = self._by_wait(exclude=slot.home)
        for lane in lanes_:
            yield from ((t, True) for t in self.available(lane, depth) if not t.spare)
        yield from ((t, False) for t in own if t.spare)
        for lane in lanes_:
            yield from ((t, True) for t in self.available(lane, depth) if t.spare)

    # ---------------- memory: the tasks share LAB_RAM_MB (research/memory.py) ----------------
    def _local(self) -> list[Slot]:
        return [s for s in self.slots if not s.remote]

    def _free_mb(self, slot: Slot | None = None) -> int:
        """Memory left for a new task on core `slot` (its own idle worker's memory counts as its)."""
        local = self._local()
        running = [(s.need, self._pid(s.n)) for s in local if s.task is not None]
        idle = [self._pid(s.n) for s in local if s.task is None and s is not slot] if self.ex is not None else []
        return self.budget.free(running, idle)

    def _admit(self, slot: Slot, task: Task) -> bool:
        """May `task` start on `slot` now? Always without a budget and on the PC's cores. Otherwise only when its
        memory fits. The first heavy task that doesn't fit is `reserved`: the room is kept for it (it takes several
        slots' memory, up to all of them), and other tasks start only when they don't delay it (`_backfill_ok`)."""
        if self.budget is None or slot.remote:
            return True
        need, free = self.budget.need(task), self._free_mb(slot)
        if need > free and not any(s.task is not None for s in self._local()):
            return True                                        # nothing else runs: it starts alone, the most room there is
        if not self._known(task) and any(not s.known for s in self._local() if s.task is not None):
            return False                                       # one unmeasured task at a time: its peak is learned first
        r = self.reserved
        if r is not None and (r["task"].lane, r["task"].key) == (task.lane, task.key):
            return need <= free
        if need > free:
            if r is None or (r["task"].spare and not task.spare):
                self.reserved = {"task": task, "need": need, "since": self.clock()}
                log.info("research: %s needs ~%d MB, %d MB free: the memory is kept for it", task.title, need, free)
            return False
        return r is None or self._backfill_ok(task, need, free)

    def _known(self, task: Task) -> bool:
        known = getattr(self.budget.model, "known", None)
        return True if known is None else bool(known(task))

    def _expect_s(self, task: Task) -> float | None:
        r = self._rate(task.lane, False)
        if r is None and self.rates:
            r = sum(self.rates.values()) / len(self.rates)
        return task.weight * r if r else None

    def _ends_at(self, s: Slot, now: float) -> float:
        """When a running task is expected to end (inf: unknown)."""
        elapsed = now - s.started
        if s.progress and s.progress >= 0.1:
            total = elapsed / s.progress
        else:
            total = self._expect_s(s.task)
            if total is None:
                return float("inf")
        return max(s.started + total, now + 30)

    def _backfill_ok(self, task: Task, need: int, free: int) -> bool:
        """A task that fits now while a heavy one waits starts only if it doesn't delay the heavy one: it fits beside
        the heavy one once the room for that is free, or it ends before then (EASY backfilling)."""
        r, now = self.reserved, self.clock()
        if r["need"] <= free:
            return False                                       # the heavy task fits now: it goes first
        room, shadow = free, float("inf")
        ends = sorted((self._ends_at(s, now), self.budget.held(s.need, self._pid(s.n)) - memory_mod.IDLE_MB)
                      for s in self._local() if s.task is not None)
        for end, back in ends:                                 # the running tasks end one by one, their room comes back
            room += back
            if room >= r["need"]:
                shadow = end
                break
        if room - r["need"] >= need:                           # it fits beside the heavy one even then
            return True
        dur = self._expect_s(task)
        return shadow != float("inf") and dur is not None and now + dur <= shadow

    def _check_reserved(self) -> None:
        """The heavy task kept for is gone (taken by the PC, planned away): the memory is free for anything again."""
        r = self.reserved
        if r is None:
            return
        t = r["task"]
        if not any(x.key == t.key for x in self.available(t.lane, PICK_DEPTH)):
            self.reserved = None
        else:
            r["need"] = self.budget.need(t)                    # a worker that died raised it

    def _pick_remote(self) -> Task | None:
        """A helper's core: the heaviest task it can run alone (a 10Y cell, an evolver unit) among each lane's next
        ones; a spare task only when no lane has another."""
        best = None
        for lane in self.planners:
            for t in self.available(lane, REMOTE_PICK):
                if not remote_mod.leasable(t) or (t.lane, t.key) in self.local_only:
                    continue
                if best is None or self._heavy(t) < self._heavy(best):
                    best = t
        return best

    def _heavy(self, t: Task) -> tuple:
        """The PC's order: not spare first, then the most memory (the VPS's heavy tasks go to the PC), the most years."""
        return (t.spare, -(self.budget.need(t) if self.budget is not None else 0), -t.weight)

    def _fill(self) -> bool:
        """Every free core takes its own lane's task first; only then do the free cores left help the others (so a
        core with an empty lane never takes a task its own lane's core is free to take)."""
        changed = False
        if self.budget is not None:
            self._check_reserved()
        for helping in (False, True):
            changed |= self._fill_pass(helping)
        self._tick_occ()
        return changed

    def _idle_rest(self) -> bool:
        """Awake with an empty queue for IDLE_EXIT_S: the worker processes end (no idle pool holding memory); the
        next step that has a task starts them again (`_fill_pass`). True when they ended."""
        if self.ex is None or self.paused or self.running() or any(self.available(ln) for ln in self.planners):
            self.idle_since = None
            return False
        if self.idle_since is None:
            self.idle_since = self.clock()
            return False
        if self.clock() - self.idle_since < IDLE_EXIT_S:
            return False
        self.idle_since = None
        self._rest()
        release_memory()
        return True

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
            if self.budget is not None and not slot.remote:
                slot.need, slot.known = self.budget.need(task), self._known(task)
            r = self.reserved
            if r is not None and (r["task"].lane, r["task"].key) == (task.lane, task.key):
                self.reserved = None
            self._occ_started(task, t)
            slot.progress, slot.helping = (0.0 if task.measured else None), helping_now
            self.waiting_since[task.lane] = t                  # the lane goes to the back of the line
            changed = True
            if slot.remote:
                self.remote.submit(slot.n, slot.tid, task.fn, task.args, task.title)
            else:
                if self.ex is None:                            # ended while idle: start the workers again
                    self.ex = self.make(self.local_n)
                self.ex.submit(slot.n, slot.tid, task.fn, task.args)
        return changed

    # ---------------- how full the cores are (T-116: slots busy, queue wait) ----------------
    @staticmethod
    def _occ_new(since: float | None = None) -> dict:
        return {"since": since, "demand_s": 0.0, "busy_s": 0.0, "idle_waiting_s": 0.0, "held_s": 0.0, "waits": []}

    def _tick_occ(self) -> None:
        """While work runs or waits (awake), add up this machine's busy cores, its idle cores while a task waited,
        and the time a heavy task waited for memory."""
        t = self.clock()
        dt, self._occ_at = (t - self._occ_at if self._occ_at is not None else 0.0), t
        if self.occ["since"] is None:
            self.occ["since"] = t
        if dt <= 0 or dt > 60 or self.paused:
            return
        busy = sum(1 for s in self._local() if s.task is not None)
        waiting = any(self.available(ln) for ln in self.planners)
        if not (busy or waiting):
            return
        self.occ["demand_s"] += dt
        self.occ["busy_s"] += busy * dt
        if waiting:
            self.occ["idle_waiting_s"] += (self.local_n - busy) * dt
        if self.reserved is not None:
            self.occ["held_s"] += dt

    def _occ_started(self, task: Task, t: float) -> None:
        since = self.first_seen.pop((task.lane, task.key), None)
        if since is not None:
            self.occ["waits"].append(max(t - since, 0.0))

    def occupancy(self, reset: bool = False) -> dict:
        """{since, hours, slots, avg_busy, idle_while_waiting, held_share, started, wait_mean_s, wait_p90_s}: on
        average how many of this machine's cores ran a task while there was work, how many stood idle while a task
        waited, the share of that time a heavy task waited for memory, and how long a task waited from entering its
        lane's next tasks to its start (on any core). reset=True starts a new window (research/worker.py: hourly)."""
        o, d = self.occ, self.occ["demand_s"]
        w = sorted(o["waits"])
        out = {"since": now_iso(o["since"]) if o["since"] is not None else None,
               "hours": round(d / 3600, 2), "slots": self.local_n,
               "avg_busy": round(o["busy_s"] / d, 2) if d else None,
               "idle_while_waiting": round(o["idle_waiting_s"] / d, 2) if d else None,
               "held_share": round(o["held_s"] / d, 2) if d else None,
               "started": len(w), "wait_mean_s": round(sum(w) / len(w)) if w else None,
               "wait_p90_s": round(w[min(len(w) - 1, int(0.9 * len(w)))]) if w else None}
        if reset:
            self.occ = self._occ_new(self.clock())
        return out

    def memory(self) -> dict | None:
        """The memory the VPS's tasks share (None without a budget): the limit, what's free now, each running task's
        estimate, and the heavy task the memory is kept for."""
        if self.budget is None:
            return None
        r = self.reserved
        return {"ram_mb": self.budget.ram_mb, "budget_mb": self.budget.total, "free_mb": self._free_mb(),
                "running": [{"n": s.n, "title": s.task.title, "need_mb": s.need, "rss_mb": self.budget.rss(self._pid(s.n))}
                            for s in self._local() if s.task is not None],
                "reserved": {"title": r["task"].title, "lane": r["task"].lane, "need_mb": r["need"],
                             "since": now_iso(r["since"])} if r is not None else None}

    # ---------------- what the panel shows ----------------
    def _rate(self, lane: str, pc: bool) -> float | None:
        """A lane's seconds per weight on one core of that machine; the PC's from the VPS's at the lanes' mean ratio
        while the PC has no rate of its own for the lane (None while nothing is known)."""
        if not pc:
            return self.rates.get(lane)
        if lane in self.rates_pc:
            return self.rates_pc[lane]
        v = self.rates.get(lane)
        both = [self.rates_pc[k] / self.rates[k] for k in self.rates_pc if self.rates.get(k)]
        return v * (sum(both) / len(both)) if v is not None and both else v

    def _times(self, task: Task) -> dict:
        """The task's expected seconds on a VPS core and on a PC core (each only once known)."""
        v, p = self._rate(task.lane, False), self._rate(task.lane, True)
        out = {"vps_s": round(task.weight * v)} if v else {}
        if p and self.remote is not None:
            out["pc_s"] = round(task.weight * p)
        return out

    def next_for(self, slot: Slot, k: int = 3) -> list[dict]:
        """What core `slot` takes next, in order: its lane's queue, or when that is empty the longest-waiting
        lanes' tasks (each with its lane); a helper's core: the heaviest it can run."""
        if self.paused:
            return []
        if slot.remote:
            t = self._pick_remote()
            return [{"title": t.title, "lane": t.lane, **self._times(t)}] if t is not None else []
        if slot.home is not None:
            own = self.available(slot.home, k)
            if own:
                return [{"title": t.title, "lane": t.lane, **self._times(t)} for t in own]
        out = []
        for lane in self._by_wait(exclude=slot.home):
            out += [{"title": t.title, "lane": t.lane, **self._times(t)} for t in self.available(lane, k - len(out))]
            if len(out) >= k:
                break
        return out[:k]

    def status(self) -> dict:
        cores = []
        r = self.reserved
        for s in self.slots:
            now = None
            if s.task is not None:
                rate = self._rate(s.task.lane, s.remote)
                now = {"title": s.task.title, "lane": s.task.lane, "kind": s.task.kind, "id": s.task.key,
                       "helping": s.helping, "progress": s.progress, "started_at": s.started_at, "pc": s.remote,
                       "expect_s": round(s.task.weight * rate) if rate else None,   # the panel's smooth progress bar
                       **self._times(s.task)}
                if s.need:
                    now["need_mb"] = s.need
            held = {"title": r["task"].title, "need_mb": r["need"]} \
                if r is not None and now is None and not s.remote and not self.paused else None
            cores.append({"n": s.n, "lane": s.home, "pc": s.remote, "now": now, "next": self.next_for(s),
                          "stopped": dict(s.stopped) if s.stopped and now is None else None,
                          "held": held})                     # idle: its memory is kept for a heavy task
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
                "cores_local": self.local_n, "cores_pc": len(self.slots) - self.local_n,
                "asleep": self.paused, "workers": self.ex is not None, "left": self.left(),
                "rates": {k: round(v, 2) for k, v in self.rates.items()},
                "rates_pc": {k: round(v, 2) for k, v in self.rates_pc.items()},
                "jobs_running": running, "lanes": by_lane, "last_result": self.last_result,
                "memory": self.memory(), "occupancy": self.occupancy()}

    def left(self) -> dict:
        """{tasks, by_lane, eta_s, eta_vps_s, eta_pc_s, pc_cores, unknown}: every task still to do (queued and
        running), and the seconds until all are done at the learned rates: `eta_vps_s` on the VPS's cores alone,
        `eta_pc_s` with the PC helper's usual cores too (None while it was never seen), `eta_s` on the cores there
        are now. `unknown` = lanes with work but no rate of their own yet, estimated at the other lanes' mean rate
        (the times None while no lane has a rate)."""
        by_lane, unknown = {}, []
        vps_work, with_pc, now_s = 0.0, 0.0, 0.0
        now = self.clock()
        mean = sum(self.rates.values()) / len(self.rates) if self.rates else None
        pc_now = sum(s.remote for s in self.slots)
        pc = max(pc_now, int(getattr(self.remote, "known_cores", 0) or 0)) if self.remote is not None else 0
        for lane, p in self.planners.items():
            run = [s for s in self.slots if s.task is not None and s.task.lane == lane]
            n = int(getattr(p, "left", 0)) + len(run)
            if not n:
                continue
            by_lane[lane] = n
            rv = self.rates.get(lane)
            if rv is None:
                unknown.append(lane)
                if mean is None:
                    continue
                rv = mean
            rp = self._rate(lane, True) or rv
            w = float(getattr(p, "left_work", 0.0))          # in weight (years of data)
            for s in run:                                    # what a running task still needs
                r = rp if s.remote else rv
                done = s.task.weight * s.progress if s.progress is not None else (now - s.started) / r
                w += max(s.task.weight - done, 0.0)
            vps_work += w * rv
            with_pc += w / (self.local_n / rv + pc / rp)
            now_s += w / (self.local_n / rv + pc_now / rp)
        known = mean is not None
        return {"tasks": sum(by_lane.values()), "by_lane": by_lane, "unknown": unknown, "pc_cores": pc,
                "eta_s": round(now_s) if known else None,
                "eta_vps_s": round(vps_work / self.local_n) if known else None,
                "eta_pc_s": round(with_pc) if known and pc else None}
