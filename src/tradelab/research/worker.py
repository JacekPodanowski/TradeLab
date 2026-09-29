"""The research worker (`tradelab research worker`, the Lab's `research` service).

Every 30 s: read control/research.yaml, drop expired one-offs and overrides (committing that file),
work out ON/OFF, and
- ON:  keep one job running. Order: research jobs (control/jobs, not built yet), evolution runs (not
       built yet), then the backfill queue. It never sits idle while there is backfill work.
- OFF: ask the running job to checkpoint and pause; it finishes within 60 s and resumes at the next ON.
It writes data/research/status.json for the panel, the CLI and the BRIEF.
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

from ..market.bar_cache import BarCache, BrokerBarSource, TraderBarSource
from ..paths import data_dir, repo_root
from . import config as rc
from .backfill import Backfill, discover, load_engine
from .schedule import prune, state

log = logging.getLogger("tradelab.research")
UTC = timezone.utc
STOP_GRACE_S = 60
WAIT_AFTER_SOURCE_PROBLEM = timedelta(minutes=5)


def status_path(data: Path) -> Path:
    return data / "research" / "status.json"


def read_status(data: Path) -> dict | None:
    try:
        return json.loads(status_path(data).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None


def make_cache_factory(root: Path, data: Path, env: Mapping[str, str] | None = None):
    """Bars through the active Trader (default) or the Lab's own broker login (LAB_BARS_SOURCE=broker)."""
    env = os.environ if env is None else env

    def factory():
        if env.get("LAB_BARS_SOURCE", "trader").strip().lower() == "broker":
            return BarCache(data / "bars", BrokerBarSource(env.get("BROKER") or None))
        from ..sync.lab import Lab
        lab = Lab(root, data, env)
        client = lab.clients().get(lab.state.get("active", "primary"))
        if client is None or not client.token:
            return None
        return BarCache(data / "bars", TraderBarSource(client, env.get("BROKER", "").strip() or "broker"))
    return factory


class ResearchWorker:
    def __init__(self, root: Path | None = None, data: Path | None = None, backfill: Backfill | None = None,
                 check_s: float = 30.0, commit: bool = True):
        self.root = root or repo_root()
        self.data = data or data_dir()
        self.backfill = backfill or Backfill(self.root, self.data, make_cache_factory(self.root, self.data), load_engine())
        self.check_s = check_s
        self.commit = commit
        self.thread: threading.Thread | None = None
        self.stop_job = threading.Event()
        self.job: dict | None = None
        self.idle_reason: str | None = None
        self.retry_at: datetime | None = None
        self.last_result: dict | None = None
        self._exit = threading.Event()

    # ---------------- one check ----------------
    def tick(self, now: datetime | None = None) -> dict:
        now = now or datetime.now(UTC)
        cfg = rc.load(self.root)
        cfg, changed = prune(cfg, now)
        if changed:
            rc.save(self.root, cfg, "remove expired one-off windows / override", commit=self.commit)
        st = state(cfg, now)
        running = self.thread is not None and self.thread.is_alive()
        if st.on and not running:
            self._start_next(now)
        elif not st.on and running:
            self.pause()
        return self._write_status(cfg, st, now)

    def _start_next(self, now: datetime) -> None:
        if self.retry_at and now < self.retry_at:
            return
        cells = discover(self.root)
        self.backfill.note_new_versions(cells)
        queue = self.backfill.queue(now, cells)
        if not queue:
            self.job = None
            self.idle_reason = ("nothing to do: every backfill cell is done" if self.backfill.engine else
                                "nothing to do: all bars are cached; backfill waits for the backtest engine (README Phase 3)")
            return
        cell = queue[0]
        self.idle_reason = None
        self.stop_job.clear()
        self.job = {"id": cell.key, "title": f"backfill {cell.row} {cell.symbol} {cell.tf} {cell.period}", "kind": "backfill",
                    "progress": 0.0,
                    "started_at": now.isoformat(timespec="seconds")}

        def progress(x: float) -> None:
            if self.job is not None:
                self.job["progress"] = round(x, 3)

        def run() -> None:
            result = self.backfill.run_cell(cell, self.stop_job, progress)
            self.last_result = {"cell": cell.key, "result": result, "at": datetime.now(UTC).isoformat(timespec="seconds")}
            if result in ("no-source", "waiting"):
                self.retry_at = datetime.now(UTC) + WAIT_AFTER_SOURCE_PROBLEM
                self.idle_reason = (self.backfill.state["cells"].get(cell.key) or {}).get("reason")
            try:
                self.backfill.write_summary()
            except OSError as e:
                log.warning("BACKFILL.md: %s", e)
            self.job = None

        self.thread = threading.Thread(target=run, name="research-job", daemon=True)
        self.thread.start()

    def pause(self) -> None:
        """Research turned OFF: the job checkpoints and stops (within STOP_GRACE_S)."""
        self.stop_job.set()
        if self.thread is not None:
            self.thread.join(STOP_GRACE_S)

    def _write_status(self, cfg: dict, st, now: datetime) -> dict:
        prev = read_status(self.data) or {}
        on = "on" if st.on else "off"
        since = prev.get("since") if prev.get("state") == on else now.isoformat(timespec="seconds")
        jobs_waiting = len(list((self.root / "control" / "jobs").glob("*.yaml")))
        out = {**st.as_dict(cfg["timezone"]), "since": since, "timezone": cfg["timezone"],
               "current_job": dict(self.job) if self.job else None,
               "idle_reason": None if self.job else (self.idle_reason if st.on else "research is paused"),
               "last_result": self.last_result, "jobs_waiting": jobs_waiting,
               "jobs_note": "research jobs and evolution runs arrive with README Phase 3" if jobs_waiting else None,
               "updated_at": now.isoformat(timespec="seconds")}
        p = status_path(self.data)
        p.parent.mkdir(parents=True, exist_ok=True)
        tmp = p.with_suffix(".tmp")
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
        log.info("research worker started (checks every %ss)", self.check_s)
        while not self._exit.is_set():
            try:
                self.tick()
            except Exception as e:                       # keep going; the next tick tries again
                log.exception("research tick: %s", e)
            self._exit.wait(self.check_s)
        self.pause()
        log.info("research worker stopped")
