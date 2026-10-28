"""The research service (`tradelab research worker`, the Lab's `research` service): the coordinator.

All research runs on one scheduler over `research.cores` worker processes (docs/CORES.md; research/scheduler.py):
four lanes (backtests, formations, evolver, knowledge; research/lanes.py), each planned here by its planner
(research/planners.py), the single writer of every research state file. Every second the scheduler takes the
results in and hands each free core its next task (its own lane's first). Every `check_s` (30 s) the coordinator:
- reads control/research.yaml, drops expired one-offs and overrides (committing that file), works out ON/OFF;
- ON:  the scheduler runs; the hourly top-up of the bar cache and the stale-data check (research/topup.py);
- OFF (asleep: the panel's Sleep, meditation, the schedule; owner 2026-10-06: research and all heavy work stop and
       the Lab goes light): every running task saves its place and stops (it resumes there on waking), the worker
       processes end, the top-up waits, the WebHarvester's agents are paused (harvester.sync writes its `paused`
       flag), the analyzer's scheduled runs wait (analyzer/service.py), and this loop only looks every `check_s`;
- ON or OFF: the WebHarvester's Lab half (research/harvester.py): topics to its queue, its results to
  research/inbox/free/;
- watches main for new code (codeversion.CodeWatch): every task saves its place, then the service exits and Docker
  starts it on the new code; a pull with new commits makes every lane look at its queue again at once.
It writes data/research/status.json for the panel, the CLI and the BRIEF on every change (`seq` goes up).
"""
from __future__ import annotations

import json
import logging
import os
import signal
import subprocess
import threading
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Mapping

from ..market.bar_cache import BarCache, TraderBarSource
from ..paths import data_dir, repo_root
from . import config as rc
from . import memory, resources, topup
from .backfill import Backfill, load_engine
from .schedule import prune, state

log = logging.getLogger("tradelab.research")
UTC = timezone.utc
CHECK_EVERY = timedelta(minutes=5)        # the stale-data check
DISK_EVERY = timedelta(hours=1)           # data/'s size against LAB_DISK_GB (research/resources.py)
OCCUPANCY_EVERY = timedelta(hours=1)      # how full the cores were, a line in data/research/occupancy.jsonl (T-116)
KNOWLEDGE_EVERY = timedelta(minutes=10)   # every named test's answer into knowledge/ (knowledge.sync_results)


def status_path(data: Path) -> Path:
    return data / "research" / "status.json"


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
    if (env.get("TRADELAB_HELPER") or "").strip() == "1":    # the PC helper: a missing month comes from the VPS
        def helper_factory():
            from .remote import Link, RemoteBarSource
            return BarCache(data / "bars", RemoteBarSource(Link.from_env(env), env.get("BROKER", "").strip() or "broker"))
        return helper_factory

    def factory():
        from ..sync.lab import Lab
        lab = Lab(root, data, env)
        client = lab.clients().get(lab.state.get("active", "primary"))
        if client is None or not client.token:
            return None
        return BarCache(data / "bars", TraderBarSource(client, env.get("BROKER", "").strip() or "broker"))
    return factory


def _inline(n: int):
    from .scheduler import Inline
    return Inline()


class ResearchWorker:
    def __init__(self, root: Path | None = None, data: Path | None = None, backfill: Backfill | None = None,
                 check_s: float = 30.0, commit: bool = True, topup_on: bool = True, executor=None,
                 cores: int | None = None, fn=None, remote=None):
        """`executor`: the workers' factory (scheduler.Processes in the service; tasks inline by default, as in the
        tests); `fn`: the backtest the units run (None = the real one in each worker); `remote`: the PC helper's hub
        (None = one when remote.enabled(): LAB_MODE=vps with a LAB_TOKEN; False = none; or a Hub)."""
        self.root = root or repo_root()
        self.data = data or data_dir()
        self.backfill = backfill or Backfill(self.root, self.data, make_cache_factory(self.root, self.data), load_engine())
        self.check_s = check_s
        self.commit = commit
        self.topup_on = topup_on
        self.executor = executor or _inline
        self.cores = cores
        self.fn = fn
        self.remote = remote
        self.hub = None
        self.sched = None
        self.topup_thread: threading.Thread | None = None
        self.ops_thread: threading.Thread | None = None
        self.tests_thread: threading.Thread | None = None
        self.tests_day = None
        self.checked_at: datetime | None = None
        self.knowledge_at: datetime | None = None
        self.disk_at: datetime | None = None
        self.occupancy_at: datetime | None = None
        self.disk: dict = {}
        self.res: dict = {}
        self.cfg: dict | None = None
        self.st = None
        self.head = ""
        self.run_id = datetime.now(UTC).strftime("%Y%m%d%H%M%S")    # with `seq`: the panel's card version
        self._exit = threading.Event()

    def scheduler(self):
        if self.sched is None:
            from .planners import make
            from .scheduler import Scheduler
            self.res = resources.workers(self.root, self.data)
            n = self.cores or self.res["workers"]
            prev = read_status(self.data) or {}
            hub = self.hub = self._hub(prev)
            ram = self.res.get("ram_mb")                 # the tasks share it (research/memory.py); None: no limit
            budget = memory.Budget(ram, memory.Model(self.data)) if ram else None
            self.sched = Scheduler(make(self.root, self.data, self.backfill, self.fn), n, self.executor, remote=hub,
                                   budget=budget)
            self.sched.rates = {k: float(v) for k, v in (prev.get("rates") or {}).items()}
            self.sched.rates_pc = {k: float(v) for k, v in (prev.get("rates_pc") or {}).items()}
        return self.sched

    def _hub(self, prev: dict):
        """The PC helper's hub (research/remote.py) on the VPS with a LAB_TOKEN; its server starts in run_forever."""
        from . import remote
        if self.remote is False or (self.remote is None and not remote.enabled()):
            return None
        hub = self.remote if self.remote not in (None, True) else remote.Hub(self.root, self.data, remote.env_token())
        hub.known_cores = int((prev.get("helper") or {}).get("known_cores") or 0)
        return hub

    # ---------------- one check (every check_s) ----------------
    def tick(self, now: datetime | None = None) -> dict:
        now = now or datetime.now(UTC)
        cfg = rc.load(self.root)
        cfg, changed = prune(cfg, now)
        if changed:
            rc.save(self.root, cfg, "remove expired one-off windows / override", commit=self.commit)
        st = state(cfg, now)
        self.cfg, self.st = cfg, st
        self._resources(now)
        if self.topup_on:
            if st.on and not self.disk.get("over"):
                self._topup(now)                         # asleep: the cache waits too (a few requests an hour)
            self._harvest(asleep=not st.on)
            self._knowledge(now)
            self._ops(st.on)
            self._nightly_tests(now, st.on)
        sch = self.scheduler()
        if self.hub is not None:                         # the commit the helper must check out follows HEAD
            self.hub.refresh_code()
        sch.set_on(st.on)
        sch.step(now)
        return self._write_status(now)

    def _resources(self, now: datetime) -> None:
        """Hourly: how full the cores were (data/research/occupancy.jsonl) and data/'s size."""
        if self.sched is not None:
            if self.occupancy_at is None:
                self.occupancy_at = now
            elif now - self.occupancy_at >= OCCUPANCY_EVERY:
                self.occupancy_at = now
                occ = self.sched.occupancy(reset=True)
                if occ.get("hours"):
                    try:
                        p = self.data / "research" / "occupancy.jsonl"
                        p.parent.mkdir(parents=True, exist_ok=True)
                        with p.open("a", encoding="utf-8") as f:
                            f.write(json.dumps({"at": now.isoformat(timespec="seconds"), **occ}) + "\n")
                    except OSError as e:
                        log.warning("occupancy: %s", e)
        if self.disk_at is None or now - self.disk_at >= DISK_EVERY:
            self.disk_at = now
            try:
                self.disk = resources.disk(self.data)
            except Exception as e:                       # noqa: BLE001
                log.warning("disk: %s", e)
            if self.disk.get("over"):
                log.warning("data/ holds %.1f GB, over LAB_DISK_GB=%s: no new bars are downloaded",
                            self.disk["used_gb"], self.disk["limit_gb"])

    def pump(self, wait: float = 0.0) -> bool:
        """The scheduler between two checks: results in, free cores filled; the status when anything changed."""
        if self.cfg is None:
            self.tick()
            return True
        changed = self.scheduler().step(wait=wait)
        if changed:
            self._write_status(datetime.now(UTC))
        return changed

    def _knowledge(self, now: datetime) -> None:
        """Every test a knowledge rule names gets its current answer written in (light: files only)."""
        if self.knowledge_at is not None and now - self.knowledge_at < KNOWLEDGE_EVERY:
            return
        self.knowledge_at = now
        try:
            from ..knowledge import sync_results
            done = sync_results(self.root, self.data)
            if done:
                log.info("knowledge: results written for %d tests", len(done))
        except Exception as e:                           # noqa: BLE001  never stops the research loop
            log.warning("knowledge results: %s", e)
        try:                                             # a version profitable in every period: its placebo and
            from .candidates import write_jobs           # cost-stress jobs at once (owner, 2026-10-06)
            write_jobs(self.root)
        except Exception as e:                           # noqa: BLE001  never stops the research loop
            log.warning("candidates: %s", e)
        try:                                             # a better version replaces the older one (CLAUDE.md task F)
            from .candidates import switch_better
            for fam, new, olds in switch_better(self.root, data=self.data)["switched"]:
                log.info("switch: %s v%d replaces %s", fam, new, olds)
        except Exception as e:                           # noqa: BLE001  never stops the research loop
            log.warning("switch: %s", e)
        try:                                             # an inconclusive formation: one copy on more symbols and
            from ..formations.widen import widen_all     # timeframes, tested like any (owner, 2026-10-06)
            widen_all(self.root, self.data)
        except Exception as e:                           # noqa: BLE001  never stops the research loop
            log.warning("formations widen: %s", e)
        try:                                             # the Event Lab part 3: an event study per covered kind and a
            from ..formations import eventlab            # news-avoid job per candidate (docs/EVENTS.md)
            eventlab.file_formations(self.root)
            eventlab.write_avoid_jobs(self.root)
        except Exception as e:                           # noqa: BLE001  never stops the research loop
            log.warning("event lab: %s", e)
        try:                                           # a formation with a good verdict: its strategy, by the
            from ..formations.to_strategy import write_all   # Executor's recipe (owner, 2026-10-09)
            made = write_all(self.root)
            if made:
                log.info("strategies from formations: %s", ", ".join(f"{k} -> {v}" for k, v in made.items()))
        except Exception as e:                           # noqa: BLE001  never stops the research loop
            log.warning("formations to strategies: %s", e)
        try:                                             # years, 3x-slippage 10Y and the 6-month check of the versions
            from .gate import write as gate              # that pass the rules (owner, 2026-10-26): results/GATE.md
            if gate(self.root, self.data, self.backfill, now):
                log.info("gate: results/GATE.md written")
        except Exception as e:                           # noqa: BLE001  never stops the research loop
            log.warning("gate: %s", e)
        try:                                             # what failed leaves the live folders by itself
            from ..archive import auto                   # (owner, 2026-10-09; CLAUDE.md task F)
            done = auto(self.root)["archived"]
            if done:
                log.info("archive: %s", ", ".join(f"{k} {n}" for k, n, _ in done))
        except Exception as e:                           # noqa: BLE001  never stops the research loop
            log.warning("archive: %s", e)

        try:                                             # would the best of every try reach it by luck? Once a
            from .luck import write as luck              # day: results/data/luck.csv, read by COMPARE.md
            if luck(self.root, self.data, now):
                log.info("luck: results/data/luck.csv written")
        except Exception as e:                           # noqa: BLE001  never stops the research loop
            log.warning("luck: %s", e)
        try:                                             # each version against holding its symbol and its random
            from .compare import write as compare        # entries (PLAN.md direction 9 part 2): results/COMPARE.md
            compare(self.root, now)
        except Exception as e:                           # noqa: BLE001  never stops the research loop
            log.warning("compare: %s", e)
        try:                                             # the risk book: who loses together, how to size it
            from .risk import write as risk              # (owner, 2026-10-15): results/RISK.md, once a day
            if risk(self.root, self.data, now):
                log.info("risk: results/RISK.md written")
        except Exception as e:                           # noqa: BLE001  never stops the research loop
            log.warning("risk: %s", e)
        try:                                             # the book's map: daily R streams and who goes together
            from .book import write as book              # (owner-chosen 2026-10-18, PLAN.md direction 11): once a day
            if book(self.root, self.data, now):
                log.info("book: results/BOOK.md written")
        except Exception as e:                           # noqa: BLE001  never stops the research loop
            log.warning("book: %s", e)
        try:                                             # equal-swing sizing: control/sizing.yaml, once a month
            from .sizing import update                   # (owner, 2026-10-12; I-024)
            if update(self.root):
                log.info("sizing: control/sizing.yaml updated")
        except Exception as e:                           # noqa: BLE001  never stops the research loop
            log.warning("sizing: %s", e)
        try:                                             # the crowd's mood: the Fear & Greed indexes, once a day
            from .sentiment import update as mood        # (owner, 2026-10-12; for the Researcher)
            mood(self.root, self.data, now)
        except Exception as e:                           # noqa: BLE001  never stops the research loop
            log.warning("sentiment: %s", e)
        try:                                             # Cboe's volatility indexes (the VIX ...), once a day
            from .vix import update as vix               # (I-029, owner-approved 2026-10-27)
            vix(self.root, self.data, now)
        except Exception as e:                           # noqa: BLE001  never stops the research loop
            log.warning("vix: %s", e)

    def _ops(self, on: bool) -> None:
        """The checks a cloud agent asked for (control/ops/*.yaml, ops.py): the ones that run in this container, in a
        thread of their own (a pytest run takes minutes). Only the VPS runs them."""
        from .. import ops
        if not ops.enabled() or (self.ops_thread is not None and self.ops_thread.is_alive()):
            return
        try:
            waiting = [o for o in ops.pending(self.root, self.data, "container")
                       if on or ops.kind_of(o[1]) not in ops.HEAVY]
        except Exception as e:                           # noqa: BLE001  never stops the research loop
            log.warning("ops: %s", e)
            return
        if waiting:
            self.ops_thread = threading.Thread(target=self._run_ops, args=(not on,), name="ops", daemon=True)
            self.ops_thread.start()

    def _run_ops(self, asleep: bool) -> None:
        from .. import ops
        try:
            done = ops.run_pending(self.root, self.data, "container", asleep=asleep, limit=5)
            if done:
                log.info("ops: answered %s", ", ".join(done))
        except Exception as e:                           # noqa: BLE001
            log.warning("ops: %s", e)

    def _nightly_tests(self, now: datetime, on: bool) -> None:
        """Once a day after 03:00 UTC, while research is awake: the whole suite in a thread of its own, results/TESTS.md
        (research/nightly_tests.py, T-156). Only the VPS runs it."""
        from .. import ops
        from . import nightly_tests
        if not on or not ops.enabled() or (self.tests_thread is not None and self.tests_thread.is_alive()):
            return
        try:
            if self.tests_day == now.date() or not nightly_tests.due(self.root, now):
                return
        except Exception as e:                           # noqa: BLE001  never stops the research loop
            log.warning("nightly tests: %s", e)
            return
        self.tests_day = now.date()                      # one try a day, even when the write fails
        self.tests_thread = threading.Thread(target=self._run_nightly_tests, args=(now,), name="nightly-tests", daemon=True)
        self.tests_thread.start()

    def _run_nightly_tests(self, now: datetime) -> None:
        from . import nightly_tests
        try:
            log.info("nightly tests: %s", nightly_tests.run(self.root, now))
        except Exception as e:                           # noqa: BLE001
            log.warning("nightly tests: %s", e)

    def _harvest(self, asleep: bool = False) -> None:
        try:
            from .harvester import sync
            r = sync(self.root, data=self.data, paused="research is asleep" if asleep else None)
            if r.get("collected") or r.get("queued"):
                log.info("harvester: collected %s, queued %s", r.get("collected"), r.get("queued"))
        except Exception as e:                           # noqa: BLE001  never stops the research loop
            log.warning("harvester sync: %s", e)

    # ---------------- the bar cache stays current while research is on ----------------
    def _topup(self, now: datetime) -> None:
        if self.topup_thread is not None and self.topup_thread.is_alive():
            return
        if topup.due(self.data, now):
            self.checked_at = now
            self.topup_thread = threading.Thread(target=self._run_topup, args=(now,), name="topup", daemon=True)
            self.topup_thread.start()
        elif self.checked_at is None or now - self.checked_at >= CHECK_EVERY:
            self.checked_at = now
            try:
                topup.check(self.root, self.data, now)
            except Exception as e:                       # noqa: BLE001
                log.warning("stale-data check: %s", e)

    def _run_topup(self, now: datetime | None = None) -> None:
        """The top-up up to the tick's `now` (the real clock in the Lab; a test's fixed one), then the stale check."""
        try:
            cache = self.backfill.cache_factory() if self.backfill.cache_factory else None
            if cache is None:
                log.warning("top-up: no bar source (no Trader configured)")
            else:
                res = topup.run(self.root, self.data, cache, now)
                log.info("top-up: %s", ", ".join(f"{s} +{r['added']}" + (" !" if r["error"] else "")
                                                 for s, r in res.items()))
        except topup.Busy as e:                          # a shell's `tradelab research topup` is at it
            log.info("top-up: %s", e)
        except Exception as e:                           # the next hour tries again
            log.exception("top-up: %s", e)
        try:
            topup.check(self.root, self.data, now)
        except Exception as e:                           # noqa: BLE001
            log.warning("stale-data check: %s", e)

    # ---------------- the status ----------------
    def _write_status(self, now: datetime) -> dict:
        prev = read_status(self.data) or {}
        cfg, st = self.cfg, self.st
        on = "on" if st.on else "off"
        since = prev.get("since") if prev.get("state") == on else now.isoformat(timespec="seconds")
        sch = self.scheduler()
        s = sch.status()
        k = sch.planners.get("knowledge")
        e = sch.planners.get("evolver")
        jobs = s["jobs_running"]
        if jobs:
            idle = None
        elif not st.on:
            idle = "research is asleep: the tasks saved their places and the workers stopped" \
                if not s["workers"] else "research is going to sleep: the tasks save their places"
        else:
            idle = "nothing to do: " + "; ".join(f"{lane} {ln['idle_reason']}" for lane, ln in s["lanes"].items()
                                                  if ln.get("idle_reason"))
        tu = topup.read_state(self.data)
        out = {**st.as_dict(cfg["timezone"]), "since": since, "timezone": cfg["timezone"], "run": self.run_id, **s,
               "current_job": jobs[0] if jobs else None, "idle_reason": idle,
               "jobs_waiting": getattr(k, "waiting_jobs", 0), "jobs_note": None,
               "waiting": {"evolver": e.waiting} if e is not None and e.waiting else {},
               "topup": {"last_run": tu.get("last_run"), "stale": sorted(tu.get("stale") or {})},
               "resources": {**self.res, "disk": self.disk},
               "helper": self.hub.status() if self.hub is not None else None,   # the PC helper (research/remote.py)
               "updated_at": now.isoformat(timespec="seconds")}
        p = status_path(self.data)
        p.parent.mkdir(parents=True, exist_ok=True)
        tmp = p.with_suffix(f".{os.getpid()}.tmp")
        tmp.write_text(json.dumps(out, indent=1, default=str), encoding="utf-8")
        os.replace(tmp, p)
        return out

    def _new_commits(self) -> bool:
        """main moved (a pull brought commits: new jobs, strategies, formations): every lane looks again at once."""
        try:
            p = subprocess.run(["git", "-C", str(self.root), "rev-parse", "HEAD"], capture_output=True, text=True,
                               timeout=10)
            head = p.stdout.strip() if p.returncode == 0 else ""
        except (OSError, subprocess.TimeoutExpired):
            return False
        moved = bool(self.head) and head != self.head
        self.head = head or self.head
        return moved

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
        from .scheduler import Processes
        watch = CodeWatch(self.root, self.data, "research")
        try:                                             # new code may change the summary's form: write it now,
            self.backfill.write_summary()                # not only after the next cell (T-43)
        except Exception as e:                           # noqa: BLE001
            log.warning("BACKFILL.md: %s", e)
        if self.executor is _inline:
            self.executor = Processes
        sch = self.scheduler()
        log.info("research started: %d cores, lanes %s (checks every %ss)", len(sch.slots), ", ".join(sch.planners),
                 self.check_s)
        if self.hub is not None:                         # the PC helper's door (docs/VPS.md -> One token)
            from . import remote
            try:
                remote.serve(self.hub, "0.0.0.0", remote.PORT)   # published on LAB_LINK_HOST:LAB_HELPER_PORT
            except Exception as e:                       # noqa: BLE001  the VPS's own cores go on without it
                log.warning("helper link: not started: %s", e)
        next_check = 0.0
        while not self._exit.is_set():
            if time.monotonic() >= next_check:
                try:
                    self.tick()
                except Exception as e:                   # keep going; the next check tries again
                    log.exception("research tick: %s", e)
                next_check = time.monotonic() + self.check_s
                if watch.check() == "code":              # main brought new src/: tasks save, Docker restarts us
                    break
                if self.cores is None:                   # LAB_CORES / research.cores, or the RAM, changed the count
                    res = resources.workers(self.root, self.data)
                    if res["workers"] != sch.local_n:   # the VPS's own workers (the helper's cores come and go)
                        log.info("research workers %d -> %d (%s): every task saves its place, the service restarts",
                                 sch.local_n, res["workers"], res["why"])
                        break                            # Docker starts it again with the new number of workers
                if self._new_commits():
                    sch.kick()
            if sch.ex is not None or sch.running():      # awake (or going to sleep): the cores every second
                try:
                    self.pump(wait=1.0)
                except Exception as e:                   # noqa: BLE001
                    log.exception("research scheduler: %s", e)
                    self._exit.wait(1.0)
            else:                                        # asleep: light, only the next check
                self._exit.wait(max(0.0, next_check - time.monotonic()))
        sch.stop(grace_s=50 if self._exit.is_set() else 600)   # SIGTERM: inside Docker's 60 s; new code: all of it
        try:
            self._write_status(datetime.now(UTC))
        except Exception:                                # noqa: BLE001
            pass
        log.info("research worker stopped")
