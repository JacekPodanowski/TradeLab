"""The research worker (`tradelab research worker`, the Lab's `research` service).

Every 30 s: read control/research.yaml, drop expired one-offs and overrides (committing that file),
work out ON/OFF, and
- ON:  keep one step running, in turn (T-07): one backfill cell, one research job (control/jobs, run to its
       end), one evolver step (tradelab.evolver.step), one Formationer step (tradelab.formations.step), and the
       evidence calibrator (tradelab.evidence.calibrate.step: weekly, docs/EVIDENCE.md §6) and the bar data check
       (research/datacheck.py: weekly, results/DATA.md). The
       evolver and the Formationer are imported lazily; a step that returns None had nothing to do and is
       asked again after IDLE_BACKOFF. It never sits idle while any of them has work.
- OFF: ask the running step to checkpoint and pause; it finishes within 60 s and resumes at the next ON.
- ON or OFF: the hourly top-up of the bar cache and the stale-data check (research/topup.py): a few small
  requests an hour, so the cache stays current even through a quiet window.
- ON or OFF: the WebHarvester's Lab half (research/harvester.py): topics to its queue, its results to
  research/inbox/free/.
It writes data/research/status.json for the panel, the CLI and the BRIEF.

Lanes (owner, 2026-10-06; research/lanes.py): as the Lab's service the worker is a coordinator. Four lane
processes each run this same rotation over their own kinds, side by side: strategy backtests (the backfill),
formations, the evolver, and knowledge tests (research jobs, the calibrator, the bar check). Each lane owns one
core while it works; spare cores go to whichever step can use them (research/cores.py), up to `research.cores`.
The coordinator keeps the schedule file, the top-up, the harvester and the status (with every lane's job).
"""
from __future__ import annotations

import json
import logging
import os
import signal
import threading
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Mapping

from ..market.bar_cache import BarCache, TraderBarSource
from ..paths import data_dir, repo_root
from . import config as rc
from . import jobs as research_jobs
from . import topup
from .backfill import Backfill, discover, load_engine, settings as backfill_settings
from .schedule import prune, state

log = logging.getLogger("tradelab.research")
UTC = timezone.utc
STOP_GRACE_S = 60
WAIT_AFTER_SOURCE_PROBLEM = timedelta(minutes=5)
ROTATION = ("backfill", "jobs", "evolver", "formations", "calibrate", "datacheck")   # + the calibrator, the bar check
IDLE_BACKOFF = timedelta(minutes=10)      # a step that had nothing to do is asked again after this
CHECK_EVERY = timedelta(minutes=5)        # the stale-data check


def status_path(data: Path) -> Path:
    return data / "research" / "status.json"


def lane_status_path(data: Path, lane: str) -> Path:
    return data / "research" / "lanes" / f"{lane}.json"


def read_json(p: Path) -> dict | None:
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None


def read_status(data: Path) -> dict | None:
    return read_json(status_path(data))


def make_cache_factory(root: Path, data: Path, env: Mapping[str, str] | None = None):
    """Bars through the active Trader (GET /bars): the Trader holds the one broker token pair, the Lab never
    logs in to the broker itself (docs/BROKER.md -> Who logs in). None while no Trader is configured."""
    env = os.environ if env is None else env

    def factory():
        from ..sync.lab import Lab
        lab = Lab(root, data, env)
        client = lab.clients().get(lab.state.get("active", "primary"))
        if client is None or not client.token:
            return None
        return BarCache(data / "bars", TraderBarSource(client, env.get("BROKER", "").strip() or "broker"))
    return factory


def _optional(name: str):
    """A module that may not be built yet (the evolver, T-06; the Formationer, T-08): None when it isn't."""
    import importlib
    try:
        return importlib.import_module(name)
    except ImportError as e:
        if e.name and name.startswith(e.name):
            return None
        raise


class ResearchWorker:
    def __init__(self, root: Path | None = None, data: Path | None = None, backfill: Backfill | None = None,
                 check_s: float = 30.0, commit: bool = True, topup_on: bool = True, kinds: tuple = ROTATION,
                 lane: str | None = None, budget=None):
        self.root = root or repo_root()
        self.data = data or data_dir()
        self.backfill = backfill or Backfill(self.root, self.data, make_cache_factory(self.root, self.data), load_engine())
        self.check_s = check_s
        self.commit = commit
        self.topup_on = topup_on
        self.thread: threading.Thread | None = None
        self.topup_thread: threading.Thread | None = None
        self.stop_job = threading.Event()
        self.job: dict | None = None
        self.idle_reason: str | None = None
        self.retry_at: datetime | None = None
        self.last_result: dict | None = None
        self.turn = 0                                   # the next kind in ROTATION
        self.backoff: dict[str, datetime] = {}          # kind -> not asked again before
        self.checked_at: datetime | None = None
        self._exit = threading.Event()
        self.waiting: dict[str, str] = {}               # kind -> why it waits (the evolver while the backfill reruns)
        self.kinds = tuple(kinds)                       # this worker's rotation (a lane runs only its own kinds)
        self.lane, self.budget = lane, budget           # in a lane process: its name and the shared core budget
        self.lanes = None                               # the coordinator: research/lanes.Lanes (runs no step itself)

    # ---------------- one check ----------------
    def tick(self, now: datetime | None = None) -> dict:
        now = now or datetime.now(UTC)
        cfg = rc.load(self.root)
        cfg, changed = prune(cfg, now)
        if changed and self.lane is None:                # only the coordinator writes the schedule file
            rc.save(self.root, cfg, "remove expired one-off windows / override", commit=self.commit)
        st = state(cfg, now)
        if self.topup_on:
            self._topup(now)
            self._harvest()
        if self.lanes is not None:                      # the coordinator: the lanes run the steps
            self.lanes.keep_running()
            return self._write_status(cfg, st, now)
        running = self.thread is not None and self.thread.is_alive()
        if st.on and not running:
            self._start_next(now)
        elif not st.on and running:
            self.pause()
        return self._write_status(cfg, st, now)

    def _harvest(self) -> None:
        try:
            from .harvester import sync
            r = sync(self.root, data=self.data)
            if r.get("collected") or r.get("queued"):
                log.info("harvester: collected %s, queued %s", r.get("collected"), r.get("queued"))
        except Exception as e:                           # noqa: BLE001  never stops the research loop
            log.warning("harvester sync: %s", e)

    # ---------------- the bar cache stays current (ON or OFF) ----------------
    def _topup(self, now: datetime) -> None:
        if self.topup_thread is not None and self.topup_thread.is_alive():
            return
        if topup.due(self.data, now):
            self.checked_at = now
            self.topup_thread = threading.Thread(target=self._run_topup, name="topup", daemon=True)
            self.topup_thread.start()
        elif self.checked_at is None or now - self.checked_at >= CHECK_EVERY:
            self.checked_at = now
            try:
                topup.check(self.root, self.data, now)
            except Exception as e:                       # noqa: BLE001
                log.warning("stale-data check: %s", e)

    def _run_topup(self) -> None:
        try:
            cache = self.backfill.cache_factory() if self.backfill.cache_factory else None
            if cache is None:
                log.warning("top-up: no bar source (no Trader configured)")
            else:
                res = topup.run(self.root, self.data, cache)
                log.info("top-up: %s", ", ".join(f"{s} +{r['added']}" + (" !" if r["error"] else "")
                                                 for s, r in res.items()))
        except topup.Busy as e:                          # a shell's `tradelab research topup` is at it
            log.info("top-up: %s", e)
        except Exception as e:                           # the next hour tries again
            log.exception("top-up: %s", e)
        try:
            topup.check(self.root, self.data)
        except Exception as e:                           # noqa: BLE001
            log.warning("stale-data check: %s", e)

    # ---------------- the rotation ----------------
    def _plan(self, kind: str, now: datetime):
        """(title, id, step) when `kind` may have work now, else None. `step()` returns what it did, or None
        when it had nothing to do."""
        if kind in self.backoff and now < self.backoff[kind]:
            return None
        if kind == "backfill":
            if self.retry_at and now < self.retry_at:
                return None
            cells = discover(self.root)
            self.backfill.note_new_versions(cells)
            queue = self.backfill.queue(now, cells)
            if not queue:
                return None
            cell = queue[0]
            workers = int(backfill_settings(self.root)["workers"])
            if workers > 1 and self.backfill.fresh(cell, now):
                batch = [c for c in queue if self.backfill.fresh(c, now)][:workers]

                def run_batch() -> str:
                    got = self.backfill.run_batch(batch, workers)
                    if "waiting" in got.values():
                        self.retry_at = datetime.now(UTC) + WAIT_AFTER_SOURCE_PROBLEM
                    try:
                        self.backfill.write_summary()
                    except OSError as e:
                        log.warning("BACKFILL.md: %s", e)
                    return ", ".join(f"{v} {sum(1 for x in got.values() if x == v)}" for v in sorted(set(got.values())))
                return (f"backfill {len(batch)} cells side by side ({cell.row} {cell.period} …)",
                        "batch:" + cell.key, run_batch)

            def run_cell() -> str:
                result = self.backfill.run_cell(cell, self.stop_job, self._progress)
                if result in ("no-source", "waiting"):
                    self.retry_at = datetime.now(UTC) + WAIT_AFTER_SOURCE_PROBLEM
                    self.idle_reason = (self.backfill.state["cells"].get(cell.key) or {}).get("reason")
                try:
                    self.backfill.write_summary()
                except OSError as e:
                    log.warning("BACKFILL.md: %s", e)
                return result
            return f"backfill {cell.row} {cell.symbol} {cell.tf} {cell.period}", cell.key, run_cell
        if kind == "jobs":
            waiting = research_jobs.pending(self.root, self.data)
            if not waiting:
                return None
            return (f"research job {waiting[0].stem}", waiting[0].stem,
                    lambda: research_jobs.step(self.root, self.data, self._cache(), self.stop_job,
                                               lambda _, x: self._progress(x)))
        if kind == "datacheck":                                     # weekly: bad bars → results/DATA.md (A-13)
            from . import datacheck
            if not datacheck.ready(self.data, now):
                return None
            return "bar data check", "datacheck", lambda: datacheck.step(self.root, self.data, self.stop_job)
        if kind == "calibrate":                                     # NOTE T-19: weekly; None when not due
            from ..evidence import calibrate
            if not calibrate.due(self.root, self.data, now):        # not due: the rotation moves on (and can idle)
                return None
            return "evidence calibrator", "calibrate", lambda: calibrate.step(self.root, self.data, self.stop_job)
        module = _optional(f"tradelab.{kind}")
        if module is None or not hasattr(module, "step"):
            return None
        if kind == "evolver":
            if self.lane is not None and "backfill" not in self.kinds:
                self.backfill.state = self.backfill._load()     # the backtests lane writes it: read it fresh
            if self.backfill.engine is not None and backfill_settings(self.root)["evolver_waits"]:
                left = self.backfill.rerun_left(now)
                if left:                                 # its parents' trades come from these cells: no work twice
                    why = f"waits for {left} 1Y/3Y backfill cells to run under the current cost model"
                    if self.waiting.get("evolver") != why:
                        self.waiting["evolver"] = why
                        self._evolver_report()
                    return None
            if self.waiting.pop("evolver", None):
                self._evolver_report()

            def run_evolver():
                try:
                    return module.step(self.root, self.data, self.stop_job)
                finally:
                    self._evolver_report()
            return "evolver step", "evolver", run_evolver
        return "Formationer step", "formations", lambda: module.step(self.root, self.data, self._cache(), self.stop_job)

    def _start_next(self, now: datetime) -> None:
        plan = kind = None
        for i in range(len(self.kinds)):
            kind = self.kinds[(self.turn + i) % len(self.kinds)]
            try:
                plan = self._plan(kind, now)
            except Exception as e:                       # one broken kind must not stop the others
                log.exception("research %s: %s", kind, e)
                self.backoff[kind] = now + IDLE_BACKOFF
                continue
            if plan is not None:
                break
        if plan is None:
            self.job = None
            if not (self.retry_at and now < self.retry_at):
                if self.lane is not None:
                    self.idle_reason = f"nothing to do: {', '.join(self.kinds)} have no work now"
                else:
                    self.idle_reason = ("nothing to do: every backfill cell is done, no research job waiting, the "
                                        "evolver and the Formationer have nothing to test" if self.backfill.engine else
                                        "nothing to do: all bars are cached; backfill waits for the backtest engine")
            return
        title, jid, step = plan
        self.turn = (self.kinds.index(kind) + 1) % len(self.kinds)
        self.idle_reason = None
        self.stop_job.clear()
        self.job = {"id": jid, "title": title, "kind": kind, "progress": 0.0,
                    "started_at": now.isoformat(timespec="seconds")}

        def run() -> None:
            if self.budget is not None and not self.budget.start(self.lane, self.stop_job):
                self.job = None                          # paused while it waited for a core: nothing ran
                return
            try:
                result = step()
            except Exception as e:                       # a failing step: logged, backed off, the rotation goes on
                log.exception("research %s: %s", kind, e)
                result = f"failed: {type(e).__name__}: {e}"[:300]
                self.backoff[kind] = datetime.now(UTC) + IDLE_BACKOFF
            finally:
                if self.budget is not None:
                    self.budget.stop(self.lane)
            if result is None:
                self.backoff[kind] = datetime.now(UTC) + IDLE_BACKOFF
            else:
                self.last_result = {"kind": kind, ("cell" if kind == "backfill" else "id"): jid, "result": result,
                                    "at": datetime.now(UTC).isoformat(timespec="seconds")}
            self.job = None

        self.thread = threading.Thread(target=run, name="research-job", daemon=True)
        self.thread.start()

    def _evolver_report(self) -> None:
        """results/EVOLVER.md for cloud sessions (T-43); written only when it changed."""
        try:
            from ..evolver import report
            report.write(self.root, self.data, self.waiting.get("evolver"))
        except Exception as e:                           # noqa: BLE001 - a report never stops the rotation
            log.warning("EVOLVER.md: %s", e)

    def _progress(self, x: float) -> None:
        if self.job is not None:
            self.job["progress"] = round(x, 3)

    def _cache(self):
        """The bar cache for jobs and the Formationer: with a source when one is configured, else cache only."""
        cache = self.backfill.cache_factory() if self.backfill.cache_factory else None
        if cache is None:
            from ..backtest.run import default_cache
            cache = default_cache(self.root, self.data)
        return cache

    def pause(self) -> None:
        """Research turned OFF: the job checkpoints and stops (within STOP_GRACE_S)."""
        self.stop_job.set()
        if self.thread is not None:
            self.thread.join(STOP_GRACE_S)

    def _write_status(self, cfg: dict, st, now: datetime) -> dict:
        prev = read_status(self.data) or {}
        on = "on" if st.on else "off"
        since = prev.get("since") if prev.get("state") == on else now.isoformat(timespec="seconds")
        try:
            jobs_waiting = len(research_jobs.pending(self.root, self.data))
        except OSError:
            jobs_waiting = 0
        tu = topup.read_state(self.data)
        out = {**st.as_dict(cfg["timezone"]), "since": since, "timezone": cfg["timezone"],
               "current_job": dict(self.job) if self.job else None,
               "idle_reason": None if self.job else (self.idle_reason if st.on else "research is paused"),
               "last_result": self.last_result, "jobs_waiting": jobs_waiting, "jobs_note": None,
               "waiting": dict(self.waiting),
               "topup": {"last_run": tu.get("last_run"), "stale": sorted(tu.get("stale") or {})},
               "updated_at": now.isoformat(timespec="seconds")}
        if self.lane is not None:
            out["lane"], out["kinds"] = self.lane, list(self.kinds)
        if self.lanes is not None:
            from . import lanes as research_lanes
            out = research_lanes.merge_status(out, research_lanes.lane_statuses(self.data), self.lanes.cores(),
                                              self.lanes.budget.total.value)
        p = status_path(self.data) if self.lane is None else lane_status_path(self.data, self.lane)
        p.parent.mkdir(parents=True, exist_ok=True)
        tmp = p.with_suffix(f".{os.getpid()}.tmp")
        tmp.write_text(json.dumps(out, indent=1), encoding="utf-8")
        os.replace(tmp, p)
        return out

    # ---------------- the service loop ----------------
    def run_forever(self) -> None:
        def stop(*_):
            self._exit.set()
        for sig in (signal.SIGTERM, signal.SIGINT):
            try:
                signal.signal(sig, stop)
            except ValueError:
                pass
        from ..codeversion import CodeWatch
        watch = CodeWatch(self.root, self.data, "research")
        try:                                             # new code may change the summary's form: write it now,
            self.backfill.write_summary()                # not only after the next cell (T-43)
        except Exception as e:                           # noqa: BLE001
            log.warning("BACKFILL.md: %s", e)
        from . import lanes as research_lanes
        lane_cfg = research_lanes.settings(self.root)
        if lane_cfg["lanes"] and self.lane is None:
            self.lanes = research_lanes.Lanes(self.root, self.data, lane_cfg["cores"], self.check_s)
            log.info("research worker started: %d lanes on at most %d cores (checks every %ss)",
                     len(research_lanes.LANES), lane_cfg["cores"], self.check_s)
        else:
            log.info("research worker started (checks every %ss)", self.check_s)
        while not self._exit.is_set():
            try:
                self.tick()
            except Exception as e:                       # keep going; the next tick tries again
                log.exception("research tick: %s", e)
            if watch.check() == "code":                  # main brought new src/: the job checkpoints, Docker restarts us
                break
            self._exit.wait(self.check_s)
        if self.lanes is not None:
            self.lanes.stop()
        self.pause()
        log.info("research worker stopped")
