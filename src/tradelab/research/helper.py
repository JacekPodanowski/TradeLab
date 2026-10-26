"""The PC helper (`tradelab research helper`, the `helper` service; owner, 2026-10-10; IDEAS.md I-022, docs/VPS.md
phase 2, docs/CORES.md -> The PC helper): the PC lends its cores to the VPS Lab while it is on.

The VPS coordinator stays the one planner and the one writer of every state file; the helper only computes. Every
SYNC_S it calls the VPS over the private link (research/remote.Link: LAB_VPS_HOST, LAB_HELPER_PORT, LAB_TOKEN):
what it runs (which renews those leases), what ended (the pickled results), how many cores it has free; it gets
new tasks back (a backtest unit: function and arguments) and runs each in one of its own worker processes
(scheduler.Processes, one per core, started when needed and ended when given back).

- **The code**: the helper runs a clean checkout of `main` in its own volume (`Tree`, never the development folder).
  It takes nothing while its src/ differs from the code the VPS plans on: once its tasks have ended it checks out
  the VPS's commit and exits, and Docker starts it on that code. A task naming a repo file whose content differs
  from the VPS's copy is refused and runs on the VPS (remote.files_of).
- **Bars**: the worker's cache reads data/bars on the PC; a missing month comes from the VPS (remote.RemoteBarSource,
  TRADELAB_HELPER=1 in research/worker.make_cache_factory), never from the broker.
- **Levels** (owner, 2026-10-10/11; T-100): gentle while the owner works, nearly all of the PC while they are away.
  Every sync (LOAD_EVERY_S) it reads the PC (`Load`: the CPU the PC uses minus the helper's own over the last
  CPU_WINDOW_S, the RAM that would be free without the helper, and from scripts/pc_load.py the seconds since the
  owner's last key or mouse input, a full-screen program, the camera or microphone in use). `Governor` picks:
  `backoff` (in use: a full-screen program, a video call or RAM under FREE_RAM_MIN_MB -> 0 workers; other programs
  over OTHERS_CPU_MAX % -> BUSY_CORES, 0 too; no new task; for QUIET_S after the last such sample), `away` (no input
  for AWAY_S -> all cores), else `light` (the owner at the PC: HELPER_CORES, default LIGHT_CORES).
  Coming down, the helper doesn't wait for tasks to end: the extra ones save their places at once (Processes.
  cancel_one; their results go back as `done`, cancelled, and resume on the VPS) and one that hasn't within
  SAVE_GRACE_S is given back unfinished; the idle workers then exit, so their memory is freed. Without a fresh
  scripts/pc_load.py load.json it can't see the owner, so it stops (owner, 2026-10-26): its tasks go back to the VPS,
  it logs how to start it (scripts/helper_up.ps1), and the container stays off (restart: no).
  The workers run at the lowest priority Linux has (SCHED_IDLE, scheduler.worker_main) under `nice 19` and
  `cpu_shares: 2` (docker-compose.yml), so the owner's programs win even before a level changes.
- **The VPS owns the controls** (owner, 2026-10-17: the panel runs on the VPS, the PC has no front end): Sleep and
  Full power are written on the VPS (the panel, or `tradelab research sleep|full` on the PC through the helper link,
  remote.Hub.control) in its data/helper/. Every sync answer carries them (`ctl`); the helper mirrors them into its
  own data/helper/ (`apply_ctl`) and acts on those files, so they hold while the link is down.
- **Full power** (owner, 2026-10-10): `tradelab research full --for 3h` (1-12 h) or the panel's button writes
  data/helper/full.json: until then the helper ignores the back-off and uses all its cores; the opposite of Sleep.
- **Sleep** (owner, 2026-10-11; T-102): the panel's Sleep and meditation (zzz), or `tradelab research sleep`,
  write data/helper/sleep.json (until a time, or until ended): the helper takes no new task, its running tasks save
  their places and go back to the VPS (a task that doesn't stop within SLEEP_GRACE_S is given back unfinished:
  `returned`, requeued there without counting a death), and its workers exit so the PC is free. Only the PC sleeps:
  the VPS's research keeps its cores (its own pause is control/research.yaml). Sleep and Full power exclude each
  other: setting one ends the other.
- **What it shows**: data/helper/state.json (mode, cores, load, the link, the tasks it runs), read by the panel and
  `tradelab research full`; the VPS shows the helper in its status (`helper`) and its tasks as PC cores.
"""
from __future__ import annotations

import json
import logging
import os
import signal
import socket
import subprocess
import threading
import time
import uuid
from collections import deque
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Mapping

from . import remote

log = logging.getLogger("tradelab.research")
UTC = timezone.utc
SYNC_S = 2.0                   # a sync with the VPS this often (renews the leases; LEASE_S is far longer)
LOAD_EVERY_S = 2.0             # the PC's load and the owner read this often (scripts/pc_load.py writes every 2 s)
CPU_WINDOW_S = 10.0            # CPU shares over this long (pc_load's `cpu` too): one spike doesn't back off
OTHERS_CPU_MAX = 30.0          # other programs above this % of the PC's CPU: back off
FREE_RAM_MIN_MB = 4096         # under this much RAM free (without the helper's own): back off to 0 workers
QUIET_S = 120                  # back off until this long after the last sample in use
BUSY_CORES = 0                 # workers kept while other programs are busy (owner, 2026-10-11: none, as for a call)
LIGHT_CORES = 2                # the `light` level when HELPER_CORES is empty (owner, 2026-10-11)
AWAY_S = 600                   # no key or mouse input this long: the owner is away (all cores; owner, 2026-10-11)
SAVE_GRACE_S = 20              # coming down: a task that hasn't saved its place by then is given back unfinished
HOST_LOAD_FRESH_S = 90         # data/helper/load.json older than this: measured from /proc instead
FULL_HOURS = (1, 12)           # Full power lasts 1-12 h
TREE_EVERY_S = 60              # a commit the helper can't fetch yet is tried again this often
EXIT_NEW_CODE = 3              # the exit code for "new code checked out: start me again"
SLEEP_GRACE_S = 40             # Sleep: a task that hasn't saved its place by then is given back unfinished
SLEEP_MAX_H = 7 * 24           # a timed Sleep lasts at most a week (no end: until it is ended)
# The helper's modes, the one list the panel, the VPS's status and the CLI share (data/helper/state.json `mode`):
# NOTE Opus 1: "normal" became "light" and "away" (T-100's levels; agreed with Opus 2)
MODES = ("light", "away", "backoff", "full", "sleep", "stopping")
MODE_TEXT = {"light": "working lightly (owner at the PC)", "away": "working (owner away)", "backoff": "backed off",
             "full": "full power", "sleep": "asleep", "stopping": "stopping"}


def helper_dir(data: Path) -> Path:
    return Path(data) / "helper"


def _read_json(p: Path) -> dict | None:
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None


def _write_json(p: Path, obj: dict) -> None:
    p.parent.mkdir(parents=True, exist_ok=True)
    tmp = p.with_suffix(f".{os.getpid()}.tmp")
    tmp.write_text(json.dumps(obj, indent=1, default=str), encoding="utf-8")
    os.replace(tmp, p)


# ---------------- Full power ----------------
def set_full(data: Path, hours: float | None, now: datetime | None = None) -> dict:
    """Full power for `hours` (clamped to 1-12), or off (None / 0). Returns {until} (None = off). Ends a Sleep."""
    now = now or datetime.now(UTC)
    p = helper_dir(data) / "full.json"
    if not hours:
        p.unlink(missing_ok=True)
        return {"until": None}
    (helper_dir(data) / "sleep.json").unlink(missing_ok=True)          # the newer wins
    h = min(max(float(hours), FULL_HOURS[0]), FULL_HOURS[1])
    out = {"until": (now + timedelta(hours=h)).isoformat(timespec="seconds"), "set_at": now.isoformat(timespec="seconds")}
    _write_json(p, out)
    return out


def full_until(data: Path, now: datetime | None = None) -> datetime | None:
    """When Full power ends, None while it is off (or over)."""
    rec = _read_json(helper_dir(data) / "full.json") or {}
    try:
        until = datetime.fromisoformat(rec["until"])
    except (KeyError, TypeError, ValueError):
        return None
    return until if until > (now or datetime.now(UTC)) else None


# ---------------- Sleep (this PC only) ----------------
def set_sleep(data: Path, hours: float | None = None, *, on: bool = True, why: str = "sleep",
              now: datetime | None = None) -> dict | None:
    """Put the helper to sleep for `hours` (None: until ended), or wake it (on=False). `why`: sleep | meditate.
    Ends Full power. Returns the sleep record ({until, why, set_at}; None once awake)."""
    now = now or datetime.now(UTC)
    p = helper_dir(data) / "sleep.json"
    if not on:
        p.unlink(missing_ok=True)
        return None
    until = None
    if hours:
        h = min(max(float(hours), 1 / 60), SLEEP_MAX_H)
        until = (now + timedelta(hours=h)).isoformat(timespec="seconds")
    (helper_dir(data) / "full.json").unlink(missing_ok=True)           # the newer wins
    out = {"until": until, "why": why if why in ("sleep", "meditate") else "sleep",
           "set_at": now.isoformat(timespec="seconds")}
    _write_json(p, out)
    return out


def sleep_state(data: Path, now: datetime | None = None) -> dict | None:
    """The running Sleep ({until (None: until ended), why, set_at}), None while awake (or once its time is over)."""
    rec = _read_json(helper_dir(data) / "sleep.json")
    if not isinstance(rec, dict):
        return None
    if rec.get("until"):
        try:
            if datetime.fromisoformat(rec["until"]) <= (now or datetime.now(UTC)):
                return None
        except (TypeError, ValueError):
            return None
    return rec


def read_state(data: Path) -> dict | None:
    return _read_json(helper_dir(data) / "state.json")


# ---------------- the VPS owns the controls ----------------
CTL_KEYS = ("sleep", "full")


def read_ctl(data: Path) -> dict:
    """The raw Sleep and Full power records ({sleep, full}; None while off) of `data`: the VPS sends its own to the
    helper in every sync answer."""
    return {k: _read_json(helper_dir(data) / f"{k}.json") for k in CTL_KEYS}


def apply_ctl(data: Path, ctl: dict) -> None:
    """Make this machine's Sleep and Full power files the VPS's (owner, 2026-10-17: the panel runs on the VPS, so the
    controls live there; the helper mirrors them and keeps the last ones while the link is down)."""
    for k in CTL_KEYS:
        p, rec = helper_dir(data) / f"{k}.json", ctl.get(k)
        if not isinstance(rec, dict):
            p.unlink(missing_ok=True)
        elif _read_json(p) != rec:
            _write_json(p, rec)


# ---------------- the PC's load ----------------
def _read(p: str) -> str | None:
    try:
        return Path(p).read_text()
    except OSError:
        return None


def sample(data: Path, clock=time.time) -> dict:
    """The raw numbers (Load.measure reads them): the helper's own CPU (µs) and RAM from its cgroup, the PC's load
    from scripts/pc_load.py when fresh, else /proc's (the whole machine Linux sees)."""
    t = clock()
    own_us = None
    s = _read("/sys/fs/cgroup/cpu.stat")
    if s:
        for line in s.splitlines():
            if line.startswith("usage_usec "):
                own_us = int(line.split()[1])
    elif _read("/sys/fs/cgroup/cpuacct/cpuacct.usage"):
        own_us = int(_read("/sys/fs/cgroup/cpuacct/cpuacct.usage").strip()) // 1000
    mem = _read("/sys/fs/cgroup/memory.current") or _read("/sys/fs/cgroup/memory/memory.usage_in_bytes")
    own_mb = int(mem.strip()) // (1 << 20) if mem and mem.strip().isdigit() else 0
    host = _read_json(helper_dir(data) / "load.json")
    if host:
        try:
            age = t - datetime.fromisoformat(host["at"]).timestamp()
        except (KeyError, TypeError, ValueError):
            age = None
        host = host if age is not None and age <= HOST_LOAD_FRESH_S else None
    proc = avail = None
    st = _read("/proc/stat")
    if st and st.startswith("cpu "):
        v = [int(x) for x in st.splitlines()[0].split()[1:]]
        idle = v[3] + (v[4] if len(v) > 4 else 0)
        proc = (sum(v) - idle, sum(v))
    mi = _read("/proc/meminfo")
    if mi:
        for line in mi.splitlines():
            if line.startswith("MemAvailable:"):
                avail = int(line.split()[1]) // 1024
    return {"t": t, "own_us": own_us, "own_mb": own_mb, "host": host, "proc": proc, "avail_mb": avail,
            "cores": os.cpu_count() or 1}


class Load:
    """The PC's load from other programs and the owner's presence: {others_cpu, free_mb, own_cpu, own_mb, idle_s,
    fullscreen, media, over, hard, why, source}. The CPU shares are over the last CPU_WINDOW_S (the same window as
    pc_load's `cpu`, so the helper's own share is subtracted from the time it was used in). `over`: in use now;
    `hard`: in a way that wants every worker gone (full screen, a call, low RAM)."""

    def __init__(self):
        self.hist: deque = deque()

    def measure(self, s: dict) -> dict:
        self.hist.append(s)
        while len(self.hist) > 2 and s["t"] - self.hist[1]["t"] >= CPU_WINDOW_S:
            self.hist.popleft()
        prev = self.hist[0] if len(self.hist) > 1 else None
        host = s.get("host")
        cores = int((host or {}).get("cores") or s.get("cores") or 1)
        dt = s["t"] - prev["t"] if prev else 0
        own = 0.0
        if prev and dt > 0 and s.get("own_us") is not None and prev.get("own_us") is not None:
            own = max(0.0, (s["own_us"] - prev["own_us"]) / 1e6 / dt / cores * 100)
        if host:
            total, free, source = float(host.get("cpu") or 0), float(host.get("free_mb") or 0), "pc_load"
        else:
            total, source = None, "proc"
            if prev and s.get("proc") and prev.get("proc") and s["proc"][1] > prev["proc"][1]:
                total = (s["proc"][0] - prev["proc"][0]) / (s["proc"][1] - prev["proc"][1]) * 100
            free = float(s.get("avail_mb") or 0) if s.get("avail_mb") is not None else None
        others = None if total is None else round(max(0.0, total - own), 1)
        free_wo = None if free is None else round(free + (s.get("own_mb") or 0))
        idle = (host or {}).get("idle_s")
        full_screen, media = bool((host or {}).get("fullscreen")), bool((host or {}).get("media"))
        why, hard = [], False
        if full_screen:
            why.append("a full-screen program is running")
            hard = True
        if media:
            why.append("the camera or microphone is in use")
            hard = True
        if free_wo is not None and free_wo < FREE_RAM_MIN_MB:
            why.append(f"{free_wo / 1024:.1f} GB RAM free (under {FREE_RAM_MIN_MB / 1024:.0f} GB)")
            hard = True
        if others is not None and others > OTHERS_CPU_MAX:
            why.append(f"other programs use {others:.0f}% of the CPU (over {OTHERS_CPU_MAX:.0f}%)")
        return {"others_cpu": others, "free_mb": free_wo, "own_cpu": round(own, 1), "own_mb": s.get("own_mb") or 0,
                "idle_s": None if idle is None else float(idle), "fullscreen": full_screen, "media": media,
                "over": bool(why), "hard": hard, "why": "; ".join(why) or None, "source": source}


class Governor:
    """How many cores the helper offers, by level (MODES): asleep 0; Full power all; `backoff` for QUIET_S after the
    last sample in use (0 workers after a hard one, else BUSY_CORES; no new task); `away` (no input for AWAY_S)
    all; else `light` (the owner at the PC)."""

    def __init__(self, usual: int, most: int):
        self.most = max(1, most)
        self.usual = max(1, min(usual, self.most))    # the `light` level (HELPER_CORES); the VPS's time estimate
        self.busy_at: float | None = None
        self.hard_at: float | None = None
        self.away = False

    def update(self, t: float, load: dict) -> None:
        if load.get("over"):
            self.busy_at = t
            if load.get("hard"):
                self.hard_at = t
        idle = load.get("idle_s")
        self.away = idle is not None and idle >= AWAY_S

    def want(self, t: float, full: bool, asleep: bool = False) -> tuple[int, bool, str]:
        """(cores, new tasks allowed, mode: one of MODES)."""
        if asleep:
            return 0, False, "sleep"
        if full:
            return self.most, True, "full"
        if self.hard_at is not None and t - self.hard_at < QUIET_S:
            return 0, False, "backoff"
        if self.busy_at is not None and t - self.busy_at < QUIET_S:
            return min(BUSY_CORES, self.usual), False, "backoff"
        if self.away:
            return self.most, True, "away"
        return self.usual, True, "light"


# ---------------- the clean checkout of main ----------------
class Tree:
    """The helper's own checkout (its `/repo` volume): fetch, then check out a commit, detached, forced."""

    def __init__(self, root: Path, env: Mapping[str, str] | None = None):
        self.root = Path(root)
        self.env = os.environ if env is None else env

    def _git(self, *args: str, timeout: float = 120) -> subprocess.CompletedProcess:
        from ..gitsync import GitSettings, _env
        return subprocess.run(["git", "-C", str(self.root), *args], capture_output=True, text=True, timeout=timeout,
                              env=_env(GitSettings.from_env(self.env)))

    def ensure_repo(self) -> None:
        """A fresh volume holds the image's copy of the code: it becomes a checkout of HELPER_GIT_URL."""
        if (self.root / ".git").exists():
            return
        url = (self.env.get("HELPER_GIT_URL") or "").strip()
        if not url:
            raise RuntimeError("the helper's tree has no .git and HELPER_GIT_URL is not set (docker-compose.yml)")
        self._git("init", "-q")
        self._git("remote", "add", "origin", url)

    def checkout(self, commit: str) -> bool:
        """Fetch main and check out `commit` (the VPS's); False while it can't be fetched yet (not pushed)."""
        from ..gitsync import GitSettings
        s = GitSettings.from_env(self.env)
        remote_ = "origin" if "://" not in s.remote else s.remote
        p = self._git("fetch", "-q", remote_, s.branch)
        if p.returncode != 0:
            log.warning("helper tree: fetch failed: %s", p.stderr.strip()[:300])
        if self._git("cat-file", "-e", f"{commit}^{{commit}}").returncode != 0:
            return False
        p = self._git("checkout", "-q", "-f", "--detach", commit)
        if p.returncode != 0:
            log.warning("helper tree: checkout %s failed: %s", commit, p.stderr.strip()[:300])
            return False
        return True


# ---------------- the helper ----------------
class Helper:
    def __init__(self, root: Path, data: Path, link, executor=None, tree: Tree | None = None, usual: int | None = None,
                 most: int | None = None, clock=time.time, sampler=None, name: str | None = None, code: dict | None = None):
        from ..codeversion import fingerprint
        from .lanes import settings
        from .scheduler import Processes
        self.root, self.data, self.link, self.clock = Path(root), Path(data), link, clock
        self.ex = executor if executor is not None else Processes(0)       # workers start when a core is used
        self.tree = tree
        most = most or os.cpu_count() or 1
        usual = usual or remote_int("HELPER_CORES") or LIGHT_CORES     # the `light` level
        self.gov = Governor(min(usual, most), most)
        self.load = Load()
        self.sampler = sampler or (lambda: sample(self.data, self.clock))
        self.load_at = -1e18
        self.last_load: dict | None = None
        self.name = name or os.environ.get("HELPER_NAME") or socket.gethostname()
        self.code = code if code is not None else fingerprint(self.root)
        self.boot = uuid.uuid4().hex
        self.slots: dict[int, dict] = {}               # worker n -> {lease, tid, progress, title, since}
        self.started: set[int] = set()                 # worker processes alive (to end the idle ones)
        self.done: list = []
        self.refused: list = []
        self.died: list = []
        self.returned: list = []                       # (lease, why): given back unfinished, requeued on the VPS
        self.asleep_at: float | None = None            # when this Sleep began (SLEEP_GRACE_S counts from it)
        self.tid = 0
        self.vps: dict = {}                            # the VPS's last answer: code, root, data
        self.link_error: str | None = None
        self.synced_at: str | None = None
        self.updating: str | None = None               # the VPS plans on other code: why we take nothing
        self.tree_at = -1e18
        self.exit_code: int | None = None
        self.mode = "light"
        self.cores = self.gov.usual

    # ---------- one cycle ----------
    def step(self) -> bool:
        """One sync with the VPS. False when the helper should exit (new code checked out)."""
        t = self.clock()
        if t - self.load_at >= LOAD_EVERY_S:
            self.load_at = t
            try:
                self.last_load = self.load.measure(self.sampler())
                self.gov.update(t, self.last_load)
            except Exception as e:                                     # noqa: BLE001  a missing file never stops it
                log.warning("helper load: %s", e)
        self._collect()
        now = datetime.fromtimestamp(t, UTC)
        full = full_until(self.data, now) is not None
        asleep = sleep_state(self.data, now) is not None
        if (self.last_load or {}).get("source") != "pc_load":
            # no fresh data/helper/load.json: the owner's presence is unknown, so the helper stops here (its tasks go
            # back to the VPS in run_forever's stop) and the container stays off (restart: no)
            log.error("scripts/pc_load.py is not running (no data/helper/load.json younger than %d s): the helper "
                      "stops. Start it with scripts\\helper_up.ps1 (it starts pc_load.py first)", HOST_LOAD_FRESH_S)
            return False
        self.cores, new_ok, self.mode = self.gov.want(t, full, asleep)
        self._sleep(t, asleep)
        if not asleep:
            self._shed(t)
        free = max(0, self.cores - len(self.slots)) if new_ok and not self.updating else 0
        req = {"name": self.name, "boot": self.boot, "code": self.code, "cores": self.cores, "free": free,
               "usual": self.gov.usual, "most": self.gov.most, "mode": self.mode, "load": self.last_load,
               "why": self.updating or ((self.last_load or {}).get("why") if self.mode == "backoff" else None),
               "running": {s["lease"]: s["progress"] for s in self.slots.values()},
               "done": list(self.done), "refused": list(self.refused), "died": list(self.died),
               "returned": list(self.returned)}
        try:
            out = self.link.call("/helper/sync", req)
        except remote.LinkError as e:
            if self.link_error != str(e):
                log.warning("helper: %s", e)
            self.link_error = str(e)
            self._end_idle()
            self._write_state()
            return True
        self.link_error, self.synced_at = None, datetime.fromtimestamp(t, UTC).isoformat(timespec="seconds")
        self.done, self.refused, self.died = self.done[len(req["done"]):], self.refused[len(req["refused"]):], \
            self.died[len(req["died"]):]
        self.returned = self.returned[len(req["returned"]):]
        self.vps = {k: out.get(k) for k in ("code", "root", "data")}
        if isinstance(out.get("ctl"), dict):                           # an older VPS sends none: local files stay
            apply_ctl(self.data, out["ctl"])
        for lid in out.get("stop") or []:                              # requeued on the VPS meanwhile: dropped here
            for n, s in list(self.slots.items()):
                if s["lease"] == lid:
                    self.ex.restart(n)
                    del self.slots[n]
        if out.get("cancel") or self.asleep_at is not None:
            self.ex.cancel()                                           # the VPS or this PC sleeps: places saved
        else:
            self.ex.resume()
        for task in out.get("tasks") or []:
            self._start(task)
        if not self._code(out.get("code") or {}, t):
            return False
        self._end_idle()
        self._write_state()
        return True

    def _sleep(self, t: float, asleep: bool) -> None:
        """This PC's Sleep: every task saves its place (ex.cancel; its result goes back as `done`, cancelled); one
        still running after SLEEP_GRACE_S is given back unfinished. Awake again: the workers may resume."""
        if not asleep:
            if self.asleep_at is not None:
                self.asleep_at = None
                self.ex.resume()
            return
        if self.asleep_at is None:
            self.asleep_at = t
            self.ex.cancel()
            log.info("helper: asleep (this PC's Sleep): %d task(s) save their places and go back", len(self.slots))
        elif t - self.asleep_at >= SLEEP_GRACE_S:
            for n in list(self.slots):
                self.give_back(n, "the PC helper went to sleep before the task saved its place")

    def _shed(self, t: float) -> None:
        """More tasks than the cores offered now (the owner is back): the least advanced extra ones save their places
        at once (cancel_one: each goes back to the VPS as `done`, cancelled, and resumes there); one that hasn't
        within SAVE_GRACE_S is given back unfinished. Cores up again before it stopped: it carries on."""
        cancel_one, resume_one = getattr(self.ex, "cancel_one", None), getattr(self.ex, "resume_one", None)
        shed = [n for n, s in self.slots.items() if s.get("shed_at") is not None]
        extra = len(self.slots) - self.cores
        if extra > len(shed):
            keep = sorted((n for n in self.slots if n not in shed), key=lambda n: self.slots[n]["since"], reverse=True)
            keep.sort(key=lambda n: self.slots[n]["progress"] or 0.0)        # the least done first, then the newest
            for n in keep[:extra - len(shed)]:
                self.slots[n]["shed_at"] = t
                if cancel_one is not None:
                    cancel_one(n)
            log.info("helper: %s: %d task(s) save their places and go back to the VPS", self.mode, extra - len(shed))
        elif extra < len(shed):
            for n in shed[:len(shed) - max(extra, 0)]:
                self.slots[n]["shed_at"] = None
                if resume_one is not None:
                    resume_one(n)
        for n, s in list(self.slots.items()):
            if s.get("shed_at") is not None and t - s["shed_at"] >= SAVE_GRACE_S:
                self.give_back(n, f"the PC needed its cores ({self.mode}) before the task saved its place")

    def give_back(self, n: int, why: str) -> None:
        """Worker n's task goes back to the VPS unfinished (`returned`: requeued there, not a death) and the worker
        process is killed at once, its memory freed."""
        s = self.slots.pop(n, None)
        if s is None:
            return
        self.returned.append((s["lease"], why))
        kill = getattr(self.ex, "kill", None)
        if kill is not None:
            kill(n)
        else:
            self.ex.end(n)
        self.started.discard(n)

    def _code(self, vps: dict, t: float) -> bool:
        """Follow the VPS's commit: src/ differs -> take nothing, check it out once idle and exit (new code); only
        other files differ -> check it out now (each task's files are checked anyway). False = exit now."""
        commit = vps.get("commit")
        if not commit or commit == self.code.get("commit"):
            self.updating = None
            return True
        if vps.get("src") != self.code.get("src"):
            self.updating = f"the VPS runs other code ({commit}): finishing its tasks, then updating"
            if self.slots:
                return True
        if self.tree is None or t - self.tree_at < TREE_EVERY_S:
            return True
        self.tree_at = t
        if not self.tree.checkout(commit):
            if vps.get("src") != self.code.get("src"):
                self.updating = f"the VPS runs {commit}, which can't be fetched yet"
            return True
        from ..codeversion import fingerprint
        now = fingerprint(self.root)
        if now.get("src") != self.code.get("src"):
            log.info("helper: checked out %s (new code): exiting to start on it", commit)
            self.exit_code = EXIT_NEW_CODE
            return False
        self.code, self.updating = now, None
        return True

    def _start(self, task: dict) -> None:
        lid = task["lease"]
        for rel, h in (task.get("files") or {}).items():
            p = self.root / rel
            try:
                same = p.is_file() and remote.file_hash(p) == h
            except OSError:
                same = False
            if not same:
                self.refused.append((lid, f"{rel} differs from the VPS's copy"))
                return
        free = [n for n in range(1, self.gov.most + 1) if n not in self.slots]
        if not free:
            self.refused.append((lid, "no free core on the PC"))
            return
        n = free[0]
        pairs = [(str(self.vps.get("data") or ""), str(self.data)), (str(self.vps.get("root") or ""), str(self.root))]
        args = remote.remap(task["args"], [(a, b) for a, b in pairs if a])
        self.tid += 1
        self.slots[n] = {"lease": lid, "tid": self.tid, "progress": None, "title": task.get("title") or lid,
                         "since": datetime.fromtimestamp(self.clock(), UTC).isoformat(timespec="seconds")}
        self.started.add(n)
        resume_one = getattr(self.ex, "resume_one", None)
        if resume_one is not None:
            resume_one(n)                                              # a core shed before starts clean
        self.ex.submit(n, self.tid, task["fn"], args)

    def _collect(self) -> None:
        """The workers' progress and results; a dead worker's task is reported (the VPS counts the death)."""
        for msg in self.ex.poll():
            kind, n, tid = msg[0], msg[1], msg[2]
            s = self.slots.get(n)
            if s is None or s["tid"] != tid:
                continue
            if kind == "progress":
                s["progress"] = float(msg[3])
            elif kind == "done":
                self.done.append((s["lease"], msg[3], float(msg[4])))
                del self.slots[n]
        for n, s in list(self.slots.items()):
            if not self.ex.alive(n):
                self.died.append((s["lease"], "its worker on the PC died (out of memory?)"))
                del self.slots[n]
                self.ex.end(n)
                self.started.discard(n)

    def _end_idle(self) -> None:
        """Idle worker processes beyond the cores offered now end (back-off: the PC gets its memory back)."""
        keep = self.cores if not self.link_error else 0
        for n in sorted(self.started - set(self.slots), reverse=True):
            if len(self.started) <= keep:
                break
            self.ex.end(n)
            self.started.discard(n)

    def _write_state(self) -> None:
        full = full_until(self.data)
        try:
            _write_json(helper_dir(self.data) / "state.json", {
                "at": datetime.now(UTC).isoformat(timespec="seconds"), "name": self.name, "mode": self.mode,
                "cores": self.cores, "usual": self.gov.usual, "most": self.gov.most,
                "full_until": full.isoformat(timespec="seconds") if full else None, "load": self.last_load,
                "sleep": sleep_state(self.data),
                "link": {"ok": self.link_error is None, "error": self.link_error, "synced_at": self.synced_at,
                         "vps_commit": (self.vps.get("code") or {}).get("commit")},
                "code": self.code.get("commit"), "updating": self.updating,
                "running": [{"title": s["title"], "progress": s["progress"], "since": s["since"]}
                            for s in self.slots.values()]})
        except OSError as e:
            log.warning("helper state: %s", e)

    # ---------- the service loop ----------
    def stop(self, grace_s: float = 50) -> None:
        """Before exiting: each task saves its place and goes back to the VPS with it (as for Sleep)."""
        self.ex.cancel()
        end = time.monotonic() + grace_s
        while self.slots and time.monotonic() < end:
            time.sleep(1.0)
            self._collect()
        try:                                                           # the results and saved places travel now
            self.link.call("/helper/sync", {"name": self.name, "boot": self.boot, "code": self.code, "cores": 0,
                                             "free": 0, "usual": self.gov.usual, "mode": "stopping", "running": {},
                                             "done": self.done, "refused": self.refused, "died": self.died,
                                             "returned": self.returned})
        except remote.LinkError as e:
            log.warning("helper: the last results didn't reach the VPS (their leases run out there): %s", e)
        self.ex.close()

    def run_forever(self) -> int:
        stop = threading.Event()
        for sig in (signal.SIGTERM, signal.SIGINT):
            try:
                signal.signal(sig, lambda *_: stop.set())
            except ValueError:
                pass
        log.info("PC helper %s: usual %d cores, at most %d; VPS %s", self.name, self.gov.usual, self.gov.most,
                 getattr(self.link, "url", "?"))
        while not stop.is_set():
            try:
                if not self.step():
                    break
            except Exception as e:                                     # noqa: BLE001  the next sync tries again
                log.exception("helper step: %s", e)
            stop.wait(SYNC_S)
        self.stop()
        return self.exit_code or 0


def remote_int(key: str, env: Mapping[str, str] | None = None) -> int | None:
    env = os.environ if env is None else env
    try:
        v = int((env.get(key) or "").strip())
    except ValueError:
        return None
    return v if v > 0 else None


def main(root: Path | None = None, data: Path | None = None) -> int:
    """`tradelab research helper`: the helper's checkout first (a fresh volume), then the loop."""
    from ..paths import data_dir, repo_root
    root, data = root or repo_root(), data or data_dir()
    tree = Tree(root)
    tree.ensure_repo()
    link = remote.Link.from_env()
    return Helper(root, data, link, tree=tree).run_forever()
