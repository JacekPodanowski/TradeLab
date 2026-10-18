"""The `analyzer` service: runs on the schedule in control/bot.yaml (UTC).

- BRIEF every `brief_every_hours` at :`brief_minute` (03:45, 07:45 ... 23:45: 15 min after each journal pull,
  15 min before each Executor review)
- everything at `analyze_at` (22:15)
- a run the PC slept through happens once on wake: at start, and whenever the loop notices it missed one
- while research is asleep (the panel's Sleep, meditation; research/schedule.asleep) a due run waits, and runs once
  the Lab wakes (owner, 2026-10-06: Sleep stops all heavy work)
- a due run also waits while the machine hasn't the memory its last run peaked at (+ROOM_MARGIN; MemAvailable in
  /proc/meminfo, the host's: the VPS's 8 GB are shared with another app and the research cores, T-162), at most
  ROOM_WAIT_S, then it runs anyway; each run's own peak is kept in data/analyzer/run.json (`peak_mb`)
"""
from __future__ import annotations

import json
import logging
import os
import threading
from datetime import datetime, timedelta, timezone
from pathlib import Path

from . import load
from .clean import iso, ts

log = logging.getLogger("tradelab.analyzer")
UTC = timezone.utc
ROOM_MARGIN = 1.3              # a run waits for its last peak x this of free memory on the machine
ROOM_DEFAULT_MB = 400          # its need before any run measured one
ROOM_WAIT_S = 2 * 3600         # it waits at most this long for the room, then runs anyway (its reports stay on time)


def mem_available_mb(path: str = "/proc/meminfo") -> int | None:
    """The machine's free memory for a new process (MemAvailable), in MB; None where it can't be read."""
    try:
        for line in Path(path).read_text().splitlines():
            if line.startswith("MemAvailable:"):
                return int(line.split()[1]) // 1024
    except (OSError, ValueError, IndexError):
        return None
    return None


def room_need_mb(data: Path) -> int:
    """What the next run needs free: the last run's peak (run.json `peak_mb`) x ROOM_MARGIN."""
    try:
        peak = json.loads((data / "analyzer" / "run.json").read_text(encoding="utf-8")).get("peak_mb")
    except (OSError, ValueError, AttributeError):
        peak = None
    return int((peak or ROOM_DEFAULT_MB) * ROOM_MARGIN)


def room_ok(data: Path, waited_s: float, available=mem_available_mb) -> bool:
    """May a due run start now? Yes when the machine has its need free, it can't tell, or it waited ROOM_WAIT_S."""
    free = available()
    return free is None or free >= room_need_mb(data) or waited_s >= ROOM_WAIT_S


def slots(sched: dict) -> tuple[list[tuple[int, int]], tuple[int, int]]:
    """(brief times, nightly time) as (hour, minute)."""
    every = int(sched.get("brief_every_hours", 4))
    minute = int(sched.get("brief_minute", 45))
    briefs = [(h, minute) for h in range(24) if (h + 1) % every == 0]
    hh, mm = str(sched.get("analyze_at", "22:15")).split(":")
    return briefs, (int(hh), int(mm))


def last_due(times: list[tuple[int, int]], now: datetime) -> datetime:
    """The most recent scheduled moment at or before `now`."""
    best = None
    for back in (0, 1):
        day = (now - timedelta(days=back)).date()
        for h, mi in times:
            t = datetime(day.year, day.month, day.day, h, mi, tzinfo=UTC)
            if t <= now and (best is None or t > best):
                best = t
    return best


def next_due(times: list[tuple[int, int]], now: datetime) -> datetime:
    return min(datetime(d.year, d.month, d.day, h, mi, tzinfo=UTC)
               for d in (now.date(), (now + timedelta(days=1)).date()) for h, mi in times
               if datetime(d.year, d.month, d.day, h, mi, tzinfo=UTC) > now)


def due(root: Path, data: Path, now: datetime) -> str | None:
    """'nightly', 'brief' or None, from the schedule and the last runs in data/analyzer/run.json."""
    briefs, nightly = slots(load.schedule(root))
    try:
        run = json.loads((data / "analyzer" / "run.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        run = {}
    last_any = ts(run.get("at"))
    last_night = ts(run.get("last_nightly"))
    if last_night is None or last_night < last_due([nightly], now):
        return "nightly"
    if last_any is None or last_any < last_due(briefs, now):
        return "brief"
    return None


def worker(root: Path, data: Path, env=None, stop: threading.Event | None = None, poll_s: float = 30.0,
           watch=None) -> None:
    """`watch` (codeversion.CodeWatch): between two runs, exit when main brought new src/ (Docker restarts it)."""
    from ..idle import idle_wait, release_memory
    from ..sync.labdb import LabDB, db_url
    from .run import run
    env = os.environ if env is None else env
    stop = stop or threading.Event()
    from ..research.schedule import asleep
    db = LabDB(db_url(env, data))
    waiting, room_since = False, None
    while not stop.is_set():
        now = datetime.now(UTC)
        kind = due(root, data, now)
        if kind and asleep(root, now):
            if not waiting:
                log.info("analyzer: the %s run waits while research is asleep", kind)
            waiting, kind = True, None
        elif kind and not room_ok(data, 0 if room_since is None else (now - room_since).total_seconds()):
            if room_since is None:
                room_since = now
                log.info("analyzer: the %s run waits for %d MB free on the machine", kind, room_need_mb(data))
            waiting, kind = True, None
        else:
            waiting, room_since = False, None
        ran = bool(kind)
        if kind:
            try:
                run(root, db.engine, kind=kind, data=data)
            except Exception:                                  # the service must keep its schedule
                log.exception("analyzer run (%s)", kind)
                _mark_failed(data, now, kind)
        briefs, nightly = slots(load.schedule(root))
        nxt = min(next_due(briefs, now), next_due([nightly], now))
        _heartbeat(data, now, nxt)
        if watch is not None and watch.check() == "code":
            return
        if ran:
            release_memory()                                   # a run's frames and caches go back to the OS
        idle = not ran and not waiting                         # nothing due: sleep until the next slot (T-99)
        stop.wait(idle_wait(poll_s, (nxt - now).total_seconds()) if idle else poll_s)


def _heartbeat(data: Path, now: datetime, nxt: datetime) -> None:
    p = data / "analyzer" / "worker.json"
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps({"updated_at": iso(now), "next": iso(nxt)}), encoding="utf-8")


def _mark_failed(data: Path, now: datetime, kind: str) -> None:
    """A failed run counts as done for this slot (no retry loop every 30 s); the panel shows the error."""
    p = data / "analyzer" / "run.json"
    try:
        run = json.loads(p.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        run = {}
    run.update(at=iso(now), kind=kind, error=True, **({"last_nightly": iso(now)} if kind == "nightly" else {}))
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(run), encoding="utf-8")
