"""The research lanes' planners (owner, 2026-10-06; docs/CORES.md): what each lane does next, and the one place its
results are written.

A planner lives in the research coordinator (research/worker.py), the single writer of every state file:

    refresh(now)        look at the lane's queue again (after its own results, every minute while it has work,
                        every 5 minutes when it has none, at once when a pull brings new commits)
    next(n)             its next tasks in their order (research/scheduler.Task), without those in flight
    started(task)       a core took it: mark it (a cell `running`, a formation `testing`), add its saved place
    done(task, ...)     its result: written (the cell file, the job's state and answer, the evolver's store, the
                        formation's verdict); returns a short line for the panel
    cancelled(task, checkpoint)   research stopped it: its place is saved (data/research/checkpoints/), and the
                        task goes back to the front of its queue, resuming there
    left, left_work     every task still queued (not only the SHOWN ones, not those in flight) and their work in
                        years of data (Task.weight): the panel's "tasks left" and finish estimate

    backtests   the backfill grid (Backfill.queue): one task per cell, the whole period through backtest()
    formations  one formation test per task (exclusive): formations.run.compute in the worker, apply here
    evolver     one task per backtest unit of the running search's stage; the decisions between stages here
    knowledge   one task per run of a research job (control/jobs/); the weekly calibrator and bar check (exclusive)

Workers only compute: a backtest unit runs evolver/pool._child (the real backtest with the worker's own bar cache).
"""
from __future__ import annotations

import hashlib
import logging
import pickle
from datetime import datetime, timedelta, timezone
from pathlib import Path

from .backfill import MONTHS
from .scheduler import Task

log = logging.getLogger("tradelab.research")
UTC = timezone.utc
WAIT_AFTER_SOURCE_PROBLEM = timedelta(minutes=5)   # a cell whose bars can't come now: to the back, retried after this
SHOWN = 40                                         # tasks a planner keeps ready (far more than there are cores)


def years(start, end) -> float:
    """A backtest's length in years (a task's weight: its time grows with the bars it reads)."""
    a = start if isinstance(start, datetime) else datetime.fromisoformat(str(start))
    b = end if isinstance(end, datetime) else datetime.fromisoformat(str(end))
    return max((b - a).days / 365.25, 1 / 12)


def size(strategy: str, tf: str, weight: float) -> tuple:
    """(family, timeframe, period) of a backtest task: what the memory model learns its need by (research/memory.py)."""
    return (str(strategy).split("@")[0], str(tf), f"{max(1, round(weight))}Y")


def _unit_fn():
    from ..evolver.pool import _child
    return _child


class Planner:
    lane = ""

    def __init__(self, root: Path, data: Path):
        self.root, self.data = Path(root), Path(data)
        self.tasks: list[Task] = []
        self.inflight: dict[str, Task] = {}
        self.why_idle: str | None = None
        self.left, self.left_work = 0, 0.0

    def count(self, weights) -> None:
        """The queue's size: `weights` = one weight per task still queued."""
        w = list(weights)
        self.left, self.left_work = len(w), float(sum(w))

    # ---------------- the scheduler's calls ----------------
    def refresh(self, now: datetime) -> None:
        raise NotImplementedError

    def next(self, n: int = 1) -> list[Task]:
        return [t for t in self.tasks if t.key not in self.inflight][:n]

    def started(self, task: Task) -> None:
        self.inflight[task.key] = task
        if self.left:                                    # counted as running now, until the next refresh counts again
            self.left, self.left_work = self.left - 1, max(self.left_work - task.weight, 0.0)

    def done(self, task: Task, status: str, value, secs: float) -> str | None:
        self._end(task)
        if task.meta.get("ckey"):
            self.drop_checkpoint(task.meta["ckey"])
        return self.record(task, status, value, secs)

    def record(self, task: Task, status: str, value, secs: float) -> str | None:
        raise NotImplementedError

    def cancelled(self, task: Task, checkpoint: dict | None = None) -> None:
        self._end(task)
        if checkpoint is not None and task.meta.get("ckey"):
            self.save_checkpoint(task.meta["ckey"], checkpoint)

    def _end(self, task: Task) -> None:
        self.inflight.pop(task.key, None)
        self.tasks = [t for t in self.tasks if t.key != task.key]

    # ---------------- a stopped task's place ----------------
    def _ckpt(self, ckey: str) -> Path:
        h = hashlib.sha1(ckey.encode()).hexdigest()[:20]
        return self.data / "research" / "checkpoints" / self.lane / f"{h}.pkl"

    def save_checkpoint(self, ckey: str, checkpoint: dict) -> None:
        p = self._ckpt(ckey)
        p.parent.mkdir(parents=True, exist_ok=True)
        tmp = p.with_suffix(".tmp")
        tmp.write_bytes(pickle.dumps({"ckey": ckey, "at": datetime.now(UTC).isoformat(timespec="seconds"),
                                      "checkpoint": checkpoint}))
        tmp.replace(p)

    def checkpoint(self, ckey: str) -> dict | None:
        try:
            rec = pickle.loads(self._ckpt(ckey).read_bytes())
        except (OSError, pickle.UnpicklingError, EOFError, AttributeError, ImportError):
            return None
        return rec.get("checkpoint") if rec.get("ckey") == ckey else None

    def drop_checkpoint(self, ckey: str) -> None:
        self._ckpt(ckey).unlink(missing_ok=True)

    def _resume_unit(self, task: Task) -> None:
        """A backtest unit stopped earlier goes on from its saved month (backtest(resume=...))."""
        ck = self.checkpoint(task.meta["ckey"])
        if ck is not None:
            fn, root, data, job = task.args
            kw = dict(job[5]) if len(job) > 5 else {}
            task.args = (fn, root, data, (*job[:5], {**kw, "resume": ck}))
            task.meta["resumed"] = ck.get("month")


# ---------------- backtests: the backfill grid ----------------
class BackfillPlanner(Planner):
    lane = "backtests"

    def __init__(self, root: Path, data: Path, backfill, fn=None):
        super().__init__(root, data)
        self.bf = backfill
        self.fn = fn                                    # None = the real backtest in the worker
        self.cell_wait: dict[str, datetime] = {}

    def refresh(self, now: datetime) -> None:
        from .backfill import discover
        bf = self.bf
        bf.state = bf._load()                           # the panel's "Run next" writes it
        if bf.engine is None:
            self.tasks, self.why_idle = [], "the backfill waits for the backtest engine"
            self.count([])
            return
        cells = discover(self.root)
        known = list(bf.state.get("known") or [])
        bf.note_new_versions(cells)
        if bf.state.get("known") != known:
            bf.save()
        full = bf.queue(now, cells)
        # a cell waiting for its bars goes to the back: the lane takes the next one at once and retries the waiting
        # ones only when nothing else is left (then at most every WAIT_AFTER_SOURCE_PROBLEM)
        queue = [c for c in full if c.key not in self.cell_wait] or \
                [c for c in full if now >= self.cell_wait[c.key]]
        self.tasks = [self._task(c) for c in queue if c.key not in self.inflight][:SHOWN]
        self.count(MONTHS[c.period] / 12 for c in full if c.key not in self.inflight)
        self.why_idle = None if self.tasks else (
            f"{len(full)} cells wait for their bars (the bar source is away)" if full else "every backfill cell is done")

    def _task(self, c) -> Task:
        spare = self.bf.spare(c)
        return Task(self.lane, c.key, f"backfill {c.row} {c.symbol} {c.tf} {c.period}" + (" (free time)" if spare else ""),
                    _unit_fn(), (), kind="backfill", spare=spare, weight=MONTHS[c.period] / 12,
                    size=size(c.family, c.tf, MONTHS[c.period] / 12), meta={"cell": c})

    def started(self, task: Task) -> None:
        c = task.meta["cell"]
        start, end = self.bf.begin(c)
        task.meta.update(start=start, end=end, ckey=f"{c.key}|{start.isoformat()}|{end.isoformat()}")
        task.args = (self.fn, str(self.root), str(self.data),
                     (str(self.root / c.path), c.symbol, c.tf, start.isoformat(), end.isoformat()))
        self._resume_unit(task)
        super().started(task)

    def record(self, task: Task, status: str, value, secs: float) -> str:
        c = task.meta["cell"]
        got = value if status == "ok" else ("error", value, secs)
        out = self.bf.record(c, task.meta["start"], task.meta["end"], got)
        if out == "waiting":
            self.cell_wait[c.key] = datetime.now(UTC) + WAIT_AFTER_SOURCE_PROBLEM
        else:
            self.cell_wait.pop(c.key, None)
        try:
            self.bf.write_summary()
        except OSError as e:
            log.warning("BACKFILL.md: %s", e)
        return out

    def cancelled(self, task: Task, checkpoint: dict | None = None) -> None:
        super().cancelled(task, checkpoint)
        if "start" in task.meta:
            self.bf.reset(task.meta["cell"], keep_dates=checkpoint is not None)


# ---------------- formations: one test per task, several side by side ----------------
class FormationsPlanner(Planner):
    """Formation tests side by side on any free core (owner, 2026-10-06; they ran one at a time before): each test's
    FDR trial is recorded by its worker, and a test still running counts as never tested (p = 1) in the others' BH
    correction, so parallel tests can only make it stricter; the verdicts, reports and index are written here, one
    at a time. A formation and its written inverse never run together (one rewrites the other). The Formationer's
    lock (data/formations/step.lock: a shell's `tradelab formations step` waits) is held while any test runs."""
    lane = "formations"

    def __init__(self, root: Path, data: Path):
        super().__init__(root, data)
        self.holding = False                             # this planner holds data/formations/step.lock

    def refresh(self, now: datetime) -> None:
        from ..formations import run as frun
        busy = {frun.base_id(k) for k in self.inflight}
        due = [(p, t) for p, t in frun.queue(self.root) if p.stem not in self.inflight]
        self.count([1.0] * len(due))
        lock = frun._lock(self.data)
        if not self.holding and lock.exists() and not frun.lock_stale(lock):
            self.tasks, self.why_idle = [], "a shell's Formationer step holds data/formations/step.lock"
            return
        free = [(p, t) for p, t in due if frun.base_id(p.stem) not in busy]
        self.tasks = [Task(self.lane, p.stem, t, frun.task, (), kind="formations", meta={"path": p})
                      for p, t in free[:SHOWN]]
        self.why_idle = None if self.tasks or self.inflight else (
            "the formations left wait for their inverse's test to end" if due else "every formation has a verdict")

    def started(self, task: Task) -> None:
        from ..formations import run as frun
        if any(frun.base_id(k) == frun.base_id(task.key) for k in self.inflight):
            raise RuntimeError("its original or inverse is being tested")
        if not self.holding:
            if not frun.take_lock(self.data):
                raise RuntimeError("another Formationer step holds the lock")
            self.holding = True
        path = task.meta["path"]
        try:
            task.meta["prev"] = frun.begin(path)
            f = frun.load(path)
            task.meta["ckey"] = f"{f['id']}|{frun.fingerprint(f)}"
            now = datetime.now(UTC)
            task.args = (str(self.root), str(self.data), str(path), now.isoformat(), frun.PERIOD,
                         self.checkpoint(task.meta["ckey"]))
        except Exception:
            self._release()
            raise
        super().started(task)

    def _release(self) -> None:
        """The lock goes once no test of this lane runs any more."""
        from ..formations import run as frun
        if self.holding and not self.inflight:
            frun.release_lock(self.data)
            self.holding = False

    def record(self, task: Task, status: str, value, secs: float) -> str:
        from ..formations import run as frun
        try:
            out = value if status == "ok" else {"kind": "error", "error": str(value)[:300]}
            return frun.apply(self.root, self.data, task.meta["path"], out)
        finally:
            self._release()

    def cancelled(self, task: Task, checkpoint: dict | None = None) -> None:
        from ..formations import run as frun
        super().cancelled(task, checkpoint)
        try:
            if "prev" in task.meta:
                frun.restore(task.meta["path"], task.meta["prev"])
        finally:
            self._release()


# ---------------- evolver: one task per backtest unit ----------------
class EvolverPlanner(Planner):
    lane = "evolver"
    MAX_DECISIONS = 50                     # decisions in one refresh (refused families, known units, stages)

    def __init__(self, root: Path, data: Path, backfill=None, fn=None):
        super().__init__(root, data)
        self.bf = backfill
        self.fn = fn
        self.waiting: str | None = None    # why the evolver waits (the backfill reruns), for the status and EVOLVER.md

    def _evolver(self, now: datetime | None = None):
        from ..evolver.climb import Climber
        return Climber(self.root, self.data, now=now)

    def _waits(self, now: datetime) -> str | None:
        from .backfill import settings
        if self.bf is None or self.bf.engine is None or not settings(self.root)["evolver_waits"]:
            return None
        left = self.bf.rerun_left(now)
        return f"waits for {left} 1Y/3Y backfill cells to run under the current cost model" if left else None

    def report(self) -> None:
        try:
            from ..evolver import report
            report.write(self.root, self.data, self.waiting)
        except Exception as e:                           # noqa: BLE001  a report never stops the lane
            log.warning("EVOLVER.md: %s", e)

    def refresh(self, now: datetime) -> None:
        ev = self._evolver(now)
        if ev.cfg.get("enabled") is False:
            self.tasks, self.why_idle = [], "the evolver is switched off (control/evolution.yaml)"
            return
        waits = self._waits(now)
        if waits != self.waiting:
            self.waiting = waits
            self.report()
        if waits:
            self.tasks, self.why_idle = [], waits
            return
        if not ev.store.lock():
            self.tasks, self.why_idle = [], "a shell's evolver step holds data/evolver/.lock"
            return
        said = []
        try:
            st = ev.store.state()
            for _ in range(self.MAX_DECISIONS):
                units, ended = ev.units(st, set(self.inflight))
                if ended:
                    said.append(ended)
                if units or self.inflight:
                    break
                msg = ev.decide(st)
                if not msg:
                    break
                said.append(msg)
            ev.store.save(st)
        finally:
            ev.store.unlock()
        for m in said:
            log.info("%s", m)
        if said:
            self.report()
        s = st.get("search") or {}
        self.tasks = [Task(self.lane, ev.unit_key(s, u["item"]),
                           f"evolver {s['parent']} {s['stage']}: {u['item'][0]} {u['item'][1]} {u['item'][2]} {u['item'][3]}",
                           _unit_fn(), (self.fn, str(self.root), str(self.data), u["unit"]), kind="evolver",
                           weight=years(u["unit"][3], u["unit"][4]),
                           size=size(s["parent"], u["unit"][2], years(u["unit"][3], u["unit"][4])),
                           meta={"item": u["item"], "key": u["key"], "search": s["id"], "ckey": u["key"]})
                      for u in units][:SHOWN] if s else []
        self.count([years(u["unit"][3], u["unit"][4]) for u in units] if s else [])   # the current stage only
        self.why_idle = None if self.tasks or self.inflight else "no family to search now (each is done for this window)"

    def started(self, task: Task) -> None:
        self._resume_unit(task)
        super().started(task)

    def record(self, task: Task, status: str, value, secs: float) -> str:
        ev = self._evolver()
        for _ in range(50):                              # a shell's step holds the lock for a moment at most
            if ev.store.lock():
                break
            import time
            time.sleep(0.1)
        else:
            return "not recorded: data/evolver/.lock is held (the unit runs again)"
        try:
            st = ev.store.state()
            if (st.get("search") or {}).get("id") != task.meta["search"]:
                return "its search has ended"
            got = value if status == "ok" else ("error", value, secs)
            ended = ev.unit_done(st, task.meta["item"], task.meta["key"], got)
            ev.store.save(st)
        finally:
            ev.store.unlock()
        if ended:
            log.info("%s", ended)
            self.report()
        return ended or got[0]


# ---------------- knowledge: research jobs, the calibrator, the bar check, the baselines ----------------
class KnowledgePlanner(Planner):
    lane = "knowledge"

    def __init__(self, root: Path, data: Path, fn=None):
        super().__init__(root, data)
        self.fn = fn
        self.jobs: dict[str, tuple] = {}                 # stem -> ((hash, month), Job)
        self.waiting_jobs = 0
        self._dl: tuple[float, frozenset] = (-1e18, frozenset())

    def downloading(self) -> frozenset:
        """Symbols whose M1 history is still downloading (formations/widen.py), looked up every 5 minutes: a job run
        on one waits, so it never fetches years of bars through the Trader (which the broker rate-limits)."""
        import time
        t, syms = self._dl
        if time.monotonic() - t > 300:
            try:
                from ..formations.widen import downloading
                from ..symbols import active_symbols
                syms = frozenset(downloading(self.root, self.data)) if active_symbols(self.root) else frozenset()
            except OSError:
                syms = frozenset()
            self._dl = (time.monotonic(), syms)
        return syms

    def refresh(self, now: datetime) -> None:
        from . import baselines, datacheck, jobs
        from ..evidence import calibrate
        tasks, weights = [], []
        if calibrate.due(self.root, self.data, now):     # weekly, short: first, so job runs never starve them
            tasks.append(Task(self.lane, "calibrate", "evidence calibrator (weekly)", calibrate.step,
                              (self.root, self.data), kind="calibrate", exclusive=True, measured=False))
        if datacheck.ready(self.data, now):
            tasks.append(Task(self.lane, "datacheck", "bar data check (weekly)", datacheck.step, (self.root, self.data),
                              kind="datacheck", exclusive=True))
        if baselines.ready(self.data, now):           # weekly: hold and long-only trend rules per symbol (direction 9)
            tasks.append(Task(self.lane, "baselines", "long-term baselines (weekly)", baselines.step,
                              (self.root, self.data), kind="baselines", exclusive=True, weight=3.0))
        tasks += self._discover(now)
        pending = jobs.pending(self.root, self.data)
        self.waiting_jobs = len(pending)
        st = jobs.load_state(self.data)
        for path in pending:
            job = self._job(path, now)
            if job is None:
                continue
            have = (st.get(job.id) or {}).get("runs") or {}
            left = [r for r in job.runs if r.key not in have]
            if not left and not any(t.meta.get("job") == job.id for t in self.inflight.values()):
                log.info("%s", jobs.close_job(self.root, self.data, job))     # every run in already: answer it
                continue
            for r in left:
                key = f"{job.id}|{r.key}"
                if key in self.inflight or r.symbol in self.downloading():     # a downloading symbol's run waits
                    continue
                weights.append(years(r.start, r.end))
                if len(tasks) < SHOWN:                   # the rest only counted (the panel's tasks left)
                    tasks.append(Task(self.lane, key, f"job {job.id}: {r.strategy} {r.variant} {r.symbol} {r.tf} {r.period}",
                                      _unit_fn(), (self.fn, str(self.root), str(self.data), jobs.unit(job, r)),
                                      kind="jobs", weight=weights[-1], size=size(r.strategy, r.tf, weights[-1]),
                                      meta={"job": job.id, "run": r, "ckey": f"{job.hash}|{r.key}"}))
        self.tasks = [t for t in tasks if t.key not in self.inflight][:SHOWN]
        self.count([1.0] * sum(t.kind != "jobs" and t.key not in self.inflight for t in tasks) + weights)
        self.why_idle = None if self.tasks else "every research job is answered; the calibrator, the bar check and the baselines aren't due"

    def _discover(self, now: datetime) -> list[Task]:
        """The formation-discovery scans due (control/discover.yaml; formations/discover.py): one task each, alone in
        the lane (a scan reads ten years of M1 bars); a downloading symbol's scan waits."""
        from ..formations import discover
        try:
            due = discover.due(self.root, self.data, now.date())
        except OSError:
            return []
        return [Task(self.lane, f"discover|{s.id}", f"formation discovery scan {s.symbol} {s.tf}", discover.task,
                     (str(self.root), str(self.data), s.symbol, s.tf, {k: getattr(s, k) for k in discover.PARAMS},
                      now.isoformat()), kind="discover", exclusive=True, weight=10.0)
                for s in due if f"discover|{s.id}" not in self.inflight and s.symbol not in self.downloading()]

    def _job(self, path: Path, now: datetime):
        from . import jobs
        stamp = (jobs.file_hash(path), f"{now:%Y-%m}")
        hit = self.jobs.get(path.stem)
        if hit and hit[0] == stamp:
            return hit[1]
        job, said = jobs.open_job(self.root, self.data, path, now)
        if job is None:
            log.info("%s", said)
            self.jobs.pop(path.stem, None)
            return None
        self.jobs[path.stem] = (stamp, job)
        return job

    def started(self, task: Task) -> None:
        if task.kind == "jobs":
            self._resume_unit(task)
        super().started(task)

    def record(self, task: Task, status: str, value, secs: float) -> str | None:
        from . import jobs
        if task.kind != "jobs":
            return value if status == "ok" else f"failed: {value}"
        hit = self.jobs.get(task.meta["job"])
        if hit is None:
            return "its job file changed meanwhile"
        got = value if status == "ok" else ("error", value, secs)
        return jobs.record(self.root, self.data, hit[1], task.meta["run"], got, secs) or got[0]


def make(root: Path, data: Path, backfill, fn=None) -> dict[str, Planner]:
    """The four planners in lane order (research/lanes.LANES)."""
    return {"backtests": BackfillPlanner(root, data, backfill, fn),
            "formations": FormationsPlanner(root, data),
            "evolver": EvolverPlanner(root, data, backfill, fn),
            "knowledge": KnowledgePlanner(root, data, fn)}
