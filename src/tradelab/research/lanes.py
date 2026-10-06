"""Research in parallel lanes (owner, 2026-10-06): all research moves forward at once, on at most
`research.cores` of the Lab's cores (control/bot.yaml; 5 of 8, the PC stays usable).

    backtests   the backfill grid: strategy backtests on 1Y / 3Y / 5Y / 10Y
    formations  the Formationer: one formation test after another
    evolver     the evolver's search steps
    knowledge   tests of what we know and of our tools: research jobs (filters, placebos, cost stress, sweeps),
                the weekly evidence calibrator and the bar data check

Each lane is its own process running the research worker's rotation over its own kinds (worker.ResearchWorker
with `kinds`), so one lane's long job never holds the others back (before, a 70-run job kept formations waiting
for hours). A lane owns one core while it works; the cores idle lanes leave are spare, and the step that can run
backtests side by side takes them for a batch (research/cores.py, evolver/pool.run). The coordinator (the
`research` service) keeps the schedule file, the hourly top-up, the harvester and data/research/status.json
(every lane's job), restarts a lane that died, and on new code stops them all so Docker restarts it.
"""
from __future__ import annotations

import logging
import multiprocessing as mp
import time
from datetime import datetime, timezone
from pathlib import Path

import yaml

log = logging.getLogger("tradelab.research")
UTC = timezone.utc
LANES: dict[str, tuple[str, ...]] = {
    "backtests": ("backfill",),
    "formations": ("formations",),
    "evolver": ("evolver",),
    "knowledge": ("jobs", "calibrate", "datacheck"),
}
DEFAULTS = {"cores": 5, "lanes": True}
RESTART_AFTER_S = 60                 # a lane that died is started again after this


def settings(root: Path) -> dict:
    """control/bot.yaml `research:` (cores, lanes) over the defaults."""
    try:
        bot = yaml.safe_load((Path(root) / "control" / "bot.yaml").read_text(encoding="utf-8")) or {}
    except (OSError, yaml.YAMLError):
        bot = {}
    out = {**DEFAULTS, **(bot.get("research") or {})}
    out["cores"] = max(1, int(out["cores"]))
    return out


def context():
    """forkserver on Linux (the coordinator has threads: a plain fork can deadlock), spawn elsewhere."""
    return mp.get_context("forkserver" if "forkserver" in mp.get_all_start_methods() else "spawn")


def lane_main(name: str, kinds: tuple, root: str, data: str, budget, exit_evt, check_s: float) -> None:
    """One lane process: the worker's rotation over `kinds` until the coordinator says stop."""
    logging.basicConfig(level=logging.INFO, format=f"%(asctime)s %(levelname)s [{name}] %(name)s: %(message)s")
    from ..evolver import pool
    from . import cores
    from .worker import ResearchWorker
    cores.set_lane(budget, name)
    w = ResearchWorker(Path(root), Path(data), check_s=check_s, commit=False, topup_on=False, kinds=kinds,
                       lane=name, budget=budget)
    log.info("lane %s started: %s", name, ", ".join(kinds))
    while not exit_evt.is_set():
        try:
            w.tick()
        except Exception as e:                       # noqa: BLE001  the next tick tries again
            log.exception("lane %s tick: %s", name, e)
        if w.thread is None or not w.thread.is_alive():
            pool.shutdown()                          # idle: free the side-by-side processes' memory
        exit_evt.wait(check_s)
    w.pause()
    pool.shutdown()
    budget.stop(name)
    log.info("lane %s stopped", name)


class Lanes:
    """The coordinator's side: start, watch, restart and stop the lane processes."""

    def __init__(self, root: Path, data: Path, cores_total: int, check_s: float = 30.0):
        from .cores import CoreBudget
        self.root, self.data, self.check_s = Path(root), Path(data), check_s
        self.ctx = context()
        self.budget = CoreBudget(cores_total, list(LANES), self.ctx)
        self.exit = self.ctx.Event()
        self.procs: dict[str, mp.Process] = {}
        self.died: dict[str, float] = {}

    def _start(self, name: str) -> None:
        p = self.ctx.Process(target=lane_main, name=f"research-{name}", daemon=False,
                             args=(name, LANES[name], str(self.root), str(self.data), self.budget, self.exit,
                                   self.check_s))
        p.start()
        self.procs[name] = p

    def keep_running(self) -> None:
        """Start every lane not running; a lane that died gives its cores back and starts again after a while."""
        self.budget.set_total(settings(self.root)["cores"])
        now = time.monotonic()
        for name in LANES:
            p = self.procs.get(name)
            if p is not None and p.is_alive():
                continue
            if p is not None:                                       # it died: free its cores, wait a little
                log.warning("research lane %s exited (%s); restarting in %ss", name, p.exitcode, RESTART_AFTER_S)
                self.budget.stop(name)
                self.procs.pop(name)
                self.died[name] = now
            if now - self.died.get(name, -RESTART_AFTER_S) >= RESTART_AFTER_S:
                self._start(name)

    def stop(self, grace_s: float = 90) -> None:
        """Every lane checkpoints its step and exits (research OFF is each lane's own business: it pauses)."""
        self.exit.set()
        end = time.monotonic() + grace_s
        for p in self.procs.values():
            p.join(max(0.0, end - time.monotonic()))
        for p in self.procs.values():
            if p.is_alive():
                p.terminate()
                p.join(5)

    def cores(self) -> dict[str, int]:
        return self.budget.snapshot()


def lane_statuses(data: Path) -> dict[str, dict]:
    """{lane: its status file} for the lanes that wrote one."""
    from .worker import lane_status_path, read_json
    return {name: s for name in LANES if (s := read_json(lane_status_path(data, name)))}


def merge_status(base: dict, lanes: dict[str, dict], cores: dict[str, int], total: int) -> dict:
    """The coordinator's status.json: its own fields, every lane's job, and the old single-job fields (the
    panel, the CLI and the BRIEF read `current_job` and `last_result`) from the lanes."""
    jobs = [s["current_job"] for s in lanes.values() if s.get("current_job")]
    results = sorted((s["last_result"] for s in lanes.values() if s.get("last_result")),
                     key=lambda r: r.get("at") or "")
    waiting = {k: v for s in lanes.values() for k, v in (s.get("waiting") or {}).items()}
    out = dict(base)
    out["lanes"] = {name: {"kinds": list(LANES[name]), "cores": cores.get(name, 0),
                           "current_job": (lanes.get(name) or {}).get("current_job"),
                           "last_result": (lanes.get(name) or {}).get("last_result"),
                           "idle_reason": (lanes.get(name) or {}).get("idle_reason")} for name in LANES}
    out["cores"] = {"limit": total, "in_use": sum(cores.values())}
    out["current_job"] = jobs[0] if jobs else None
    out["jobs_running"] = jobs
    out["last_result"] = results[-1] if results else base.get("last_result")
    out["waiting"] = waiting
    if jobs:
        out["idle_reason"] = None
    elif base.get("idle_reason") is None and base.get("state") == "on":
        out["idle_reason"] = "nothing to do: every lane is idle"
    return out


def now_iso() -> str:
    return datetime.now(UTC).isoformat(timespec="seconds")
