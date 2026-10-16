"""How much memory each research task needs, and how many tasks fit in the Lab's memory at once (owner, 2026-10-11,
T-116; docs/CORES.md -> Memory: the cores stay, the tasks share the RAM).

The VPS keeps all its cores (LAB_CORES workers, never fewer) and shares its memory (LAB_RAM_MB) between the tasks that
run, as the cores are shared between the lanes. Memory can't be taken back from a running task, so a task starts only
when what it will need fits next to what the running tasks hold:

- **Each task's peak is measured** by its worker: before the task it resets its high-water mark (`reset_peak`,
  /proc/self/clear_refs) and sends the task's own peak (VmHWM) with its result (scheduler.run_task).
- **The model learns** what a task needs from the peaks of earlier tasks like it, the most alike first (`levels`):
  kind + family + timeframe + period, then kind + timeframe + period, kind + timeframe, kind. Its estimate is the
  highest of the last KEEP peaks at the most alike level that has any, +MARGIN; nothing measured yet: DEFAULT_MB.
  A worker that died (out of memory) raises its task's estimate (`died`), so next time it waits for more room.
- **The budget** (`Budget.free`): LAB_RAM_MB - COORDINATOR_MB, less what each running task holds (its estimate, or
  what its worker uses now when that is more) and what each idle worker holds. A heavy task that doesn't fit waits
  with the room reserved for it (the scheduler's `reserved`): it takes the memory of several slots, up to all of them,
  while the other slots run only what ends before it can start or fits beside it (scheduler._backfill_ok).
- **A worker that holds much after a heavy task** (over RECYCLE_MB) is started fresh, so Python's kept heap goes back.
- **Headroom and the guard** (T-162, the VPS's 8 GB are shared with another app): the budget keeps HEADROOM_SHARE of
  LAB_RAM_MB unplanned (a peak above its estimate lands there, not on the cap); a task nothing like it was measured
  yet starts only while no other unmeasured task runs (two unknown heavy tasks together were the OOM kills); and the
  scheduler's guard (`over_guard`) stops the task holding the most before the kernel would kill one at the cap:
  its worker ends, the task goes back to its queue with its need raised to what it really held.

The model lives in data/research/memory.json. Without a RAM limit (the PC) there is no budget: every core runs.
"""
from __future__ import annotations

import json
import os
from pathlib import Path

COORDINATOR_MB = 400          # the research service's own process (planners, scheduler, git, the harvester sync)
DEFAULT_MB = 600              # a task's need until anything like it is measured (a backtest's months, numpy, the engine)
IDLE_MB = 200                 # an idle worker, when its memory can't be read
MARGIN = 1.15                 # room above the highest peak measured for tasks like it
KEEP = 20                     # the peaks kept per level: a heavier task kind is seen soon, an old one ages out
DIED_FACTOR = 1.5             # a task whose worker died needs at least this much more than its estimate said
RECYCLE_MB = 600              # a worker still holding more than this after its task is started fresh
HEADROOM_SHARE = 0.10         # of LAB_RAM_MB never planned: room for a peak above its estimate (T-162)
HEADROOM_MIN_MB = 256
GUARD_SHARE = 0.92            # the workers and the coordinator holding this much of LAB_RAM_MB: the biggest task stops


def _peak_kb(field: str, pid: int | str = "self") -> int | None:
    try:
        for line in Path(f"/proc/{pid}/status").read_text().splitlines():
            if line.startswith(field):
                return int(line.split()[1])
    except (OSError, ValueError, IndexError):
        return None
    return None


def reset_peak() -> bool:
    """This process's high-water mark starts again from what it holds now (Linux 4.0+). False: it can't."""
    try:
        Path("/proc/self/clear_refs").write_text("5")
        return True
    except OSError:
        return False


def own_peak_mb() -> int | None:
    """This process's highest resident memory since the last reset_peak (VmHWM), in MB."""
    kb = _peak_kb("VmHWM:")
    return kb // 1024 if kb else None


def rss_mb(pid: int | None) -> int | None:
    """A process's resident memory now (VmRSS), in MB; None when it can't be read."""
    if not pid:
        return None
    kb = _peak_kb("VmRSS:", pid)
    return kb // 1024 if kb else None


# ---------------- what a task needs ----------------
def levels(task) -> list[str]:
    """The model's keys for a task, the most alike first: kind|family|tf|period, kind|*|tf|period, kind|*|tf|*, kind.
    `Task.size` holds (family, timeframe, period); a task without one has only its kind."""
    kind = task.kind or task.lane
    fam, tf, per = (tuple(str(x) for x in (task.size or ())) + ("", "", ""))[:3]
    out = []
    if fam and tf and per:
        out.append(f"{kind}|{fam}|{tf}|{per}")
    if tf and per:
        out.append(f"{kind}|*|{tf}|{per}")
    if tf:
        out.append(f"{kind}|*|{tf}|*")
    out.append(kind)
    return out


class Model:
    """The peaks of past tasks by level, and the estimate of a task from them (data/research/memory.json)."""

    def __init__(self, data: Path | None = None):
        self.path = Path(data) / "research" / "memory.json" if data is not None else None
        self.peaks: dict[str, list[int]] = {}
        if self.path is not None:
            try:
                raw = json.loads(self.path.read_text(encoding="utf-8")).get("peaks") or {}
                self.peaks = {k: [int(v) for v in vs][-KEEP:] for k, vs in raw.items()}
            except (OSError, ValueError, AttributeError, TypeError):
                self.peaks = {}

    def estimate(self, task) -> int:
        """MB the task will need at its peak: the highest recent peak of the most alike tasks measured, +MARGIN."""
        for k in levels(task):
            if self.peaks.get(k):
                return int(max(self.peaks[k]) * MARGIN)
        return DEFAULT_MB

    def known(self, task) -> bool:
        return any(self.peaks.get(k) for k in levels(task))

    def observe(self, task, peak_mb: int) -> None:
        """A task's measured peak, kept at every level it belongs to."""
        if not peak_mb or peak_mb <= 0:
            return
        for k in levels(task):
            self.peaks[k] = (self.peaks.get(k, []) + [int(peak_mb)])[-KEEP:]
        self.save()

    def died(self, task, cap_mb: int | None = None, seen_mb: int | None = None) -> int:
        """Its worker died (out of memory) or the guard stopped it: the task's own level now needs DIED_FACTOR x its
        estimate, or x what it was seen holding (`seen_mb`) when that is more (at most cap_mb, all the room there is,
        so it can still run alone). Returns the new estimate."""
        need = int(max(self.estimate(task), int((seen_mb or 0) * MARGIN)) * DIED_FACTOR / MARGIN)
        if cap_mb:
            need = min(need, int(cap_mb / MARGIN))
        k = levels(task)[0]
        self.peaks[k] = (self.peaks.get(k, []) + [need])[-KEEP:]
        self.save()
        return self.estimate(task)

    def save(self) -> None:
        if self.path is None:
            return
        try:
            self.path.parent.mkdir(parents=True, exist_ok=True)
            tmp = self.path.with_suffix(f".{os.getpid()}.tmp")
            tmp.write_text(json.dumps({"peaks": self.peaks}, indent=0, sort_keys=True), encoding="utf-8")
            os.replace(tmp, self.path)
        except OSError:
            pass                                             # the estimates still hold in memory


class Budget:
    """The memory the workers may hold together (LAB_RAM_MB - COORDINATOR_MB) and the model of what tasks need.
    `rss(pid)` reads a process's memory now (tests pass a fake); `headroom_mb` defaults to headroom(ram_mb)."""

    def __init__(self, ram_mb: int, model: Model | None = None, rss=rss_mb, headroom_mb: int | None = None):
        self.ram_mb = int(ram_mb)
        self.headroom = headroom(self.ram_mb) if headroom_mb is None else int(headroom_mb)
        self.total = max(self.ram_mb - COORDINATOR_MB - self.headroom, 1)
        self.model = model or Model()
        self.rss = rss

    def need(self, task) -> int:
        """A task's estimate, never above all the room there is (a task bigger than that runs alone, the most we can)."""
        return min(self.model.estimate(task), self.total)

    def held(self, est: int, pid: int | None) -> int:
        """What a running task holds: its estimate, or what its worker uses now when that is more."""
        return max(est, self.rss(pid) or 0)

    def idle(self, pid: int | None) -> int:
        return self.rss(pid) or IDLE_MB

    def free(self, running: list[tuple[int, int | None]], idle: list[int | None]) -> int:
        """MB left for a new task: running = [(estimate, pid)], idle = the idle workers' pids."""
        return self.total - sum(self.held(e, p) for e, p in running) - sum(self.idle(p) for p in idle)

    def coordinator_mb(self) -> int:
        """The research service's own process: what it holds now, at least COORDINATOR_MB."""
        return max(COORDINATOR_MB, self.rss(os.getpid()) or 0)

    def over_guard(self, used_mb: int) -> bool:
        """The research container holds so much (`used_mb`: its workers and the coordinator, measured) that the next
        peak would reach the cap: the scheduler stops the task holding the most."""
        return used_mb >= GUARD_SHARE * self.ram_mb


def headroom(ram_mb: int) -> int:
    """The share of the research memory never planned (HEADROOM_SHARE, at least HEADROOM_MIN_MB)."""
    return max(HEADROOM_MIN_MB, int(ram_mb * HEADROOM_SHARE)) if ram_mb > 0 else 0
