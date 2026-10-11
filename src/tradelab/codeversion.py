"""The Lab runs the code on main (docs/GITHUB.md §3).

When a pull brings new `src/` (a cloud session merged its work), each Lab worker notices it between two steps
and exits (the dashboard too: `stop_on_new_code`, within a minute); Docker (`restart: unless-stopped`) starts it again on the new code, because the Lab's image installs
the mounted repo in editable mode. A changed `pyproject.toml` needs a new image instead: the worker keeps the
code it has and lab-sync raises `LAB_REBUILD` once. Off with `git.reload_code: false` in control/bot.yaml.

Each worker records the commit it started on in data/lab/code/<name>.json; lab-sync writes them to
results/LAB.md, so a cloud session sees which commit every Lab worker runs. A worker started on the known-good code
(TRADELAB_CODE_PIN, set by its entrypoint while main's code crash-loops: rollback.py) records that commit, marked
pinned, and never exits for new code: the VPS's watchdog restarts it on main once main's code changes.
"""
from __future__ import annotations

import json
import logging
import os
import subprocess
import time
from datetime import datetime, timezone
from pathlib import Path


log = logging.getLogger("tradelab.code")
UTC = timezone.utc
WORKERS = ("lab-sync", "research", "analyzer", "dashboard", "lab-api")


def _rev(root: Path, spec: str) -> str:
    try:
        p = subprocess.run(["git", "-C", str(root), "rev-parse", "--short=12", spec], capture_output=True, text=True,
                           timeout=10)
    except (OSError, subprocess.TimeoutExpired):
        return ""
    return p.stdout.strip() if p.returncode == 0 else ""


def fingerprint(root: Path) -> dict:
    """The commit, and the trees of src/ and pyproject.toml in it ('' outside a git checkout)."""
    return {"commit": _rev(root, "HEAD"), "src": _rev(root, "HEAD:src"), "deps": _rev(root, "HEAD:pyproject.toml")}


def code_commit(root: Path) -> str:
    """The commit of the last change to src/ or pyproject.toml: what a worker runs. HEAD would move with every
    Lab publish and make LAB.md (and the workers) look new every hour."""
    try:
        p = subprocess.run(["git", "-C", str(root), "log", "-1", "--format=%h", "--abbrev=7", "--", "src", "pyproject.toml"],
                           capture_output=True, text=True, timeout=10)
    except (OSError, subprocess.TimeoutExpired):
        return ""
    return p.stdout.strip()[:7] if p.returncode == 0 else ""


def _dir(data: Path) -> Path:
    return Path(data) / "lab" / "code"


class CodeWatch:
    """One per worker process: `check()` says "code" when it should exit for new code, "deps" (once) when the
    image needs a rebuild, else None. It asks git at most every `every_s` seconds."""

    def __init__(self, root: Path, data: Path | None, name: str, every_s: float = 60.0):
        self.root, self.name, self.every_s = Path(root), name, every_s
        self.start = fingerprint(self.root)
        self.checked = time.monotonic()
        self.told_deps = False
        self.pin = os.environ.get("TRADELAB_CODE_PIN", "").strip()[:7]
        if data is not None and self.start["commit"]:
            d = _dir(data)
            rec = {"commit": self.pin or code_commit(self.root), "since": datetime.now(UTC).isoformat(timespec="seconds")}
            try:
                d.mkdir(parents=True, exist_ok=True)
                (d / f"{name}.json").write_text(json.dumps({**rec, "pinned": True} if self.pin else rec), encoding="utf-8")
            except OSError as e:
                log.warning("code version of %s not recorded: %s", name, e)

    def check(self, force: bool = False) -> str | None:
        if not force and time.monotonic() - self.checked < self.every_s:
            return None                       # rate limit first: the config read below is a file read (T-99, T-101)
        from .gitsync import config
        if self.pin or not self.start["src"] or not config(self.root)["reload_code"]:
            return None
        self.checked = time.monotonic()
        now = fingerprint(self.root)
        if not now["src"]:
            return None
        if now["deps"] != self.start["deps"]:
            if self.told_deps:
                return None
            self.told_deps = True
            log.warning("%s: pyproject.toml changed on main; rebuild the Lab image (docker compose up -d --build)", self.name)
            return "deps"
        if now["src"] != self.start["src"]:
            log.info("%s: new code on main (%s -> %s): exiting so Docker restarts it on the new code",
                     self.name, self.start["commit"][:7], now["commit"][:7])
            return "code"
        return None


def stop_on_new_code(server, watch: "CodeWatch", poll_s: float = 30.0) -> None:
    """The dashboard's watcher thread (2026-10-06: the research service restarted on new code and wrote a status
    the old dashboard couldn't read, a 500 until someone restarted it): when `watch` says "code", the uvicorn
    `server` shuts down cleanly and Docker starts the dashboard again on the new code, like the workers."""
    while not server.should_exit:
        if watch.check() == "code":
            server.should_exit = True
            return
        time.sleep(poll_s)


def lab_md(root: Path, data: Path, git_cfg: dict, last_error: str = "", now: datetime | None = None) -> str:
    """results/LAB.md: what the Lab runs, for cloud sessions. Changes only when the code, a setting or an error
    changes (and once a day), so the hourly publish doesn't commit it for nothing."""
    now = now or datetime.now(UTC)
    head = code_commit(root) or "?"
    running = []
    for name in WORKERS:
        try:
            r = json.loads((_dir(data) / f"{name}.json").read_text(encoding="utf-8"))
            mark = (" (pinned: main's code crash-looped, results/ROLLBACK.md)" if r.get("pinned") else
                    "" if r.get("commit") == head else " (older: restarts by itself)" if git_cfg.get("reload_code") else " (older: restart it)")
            running.append(f"{name} {r.get('commit')}{mark}")
        except (OSError, ValueError):
            running.append(f"{name} not started yet")
    onoff = lambda k: "on" if git_cfg.get(k) else "off"     # noqa: E731
    lines = [
        f"# LAB · {now:%Y-%m-%d}",
        "",
        "What the Lab runs, written by lab-sync for cloud sessions (docs/GITHUB.md §3). A cloud session merges into",
        "main; the Lab pulls it within minutes and its workers restart on new src/ by themselves.",
        "",
        f"- **code:** main @ {head} (the last src/ change)",
        f"- **workers:** {' · '.join(running)}",
        f"- **git:** pull {onoff('pull')} (every {git_cfg.get('pull_every_min')} min) · publish {onoff('publish')} "
        f"(every {git_cfg.get('publish_every_min')} min) · reload on new code {onoff('reload_code')}",
        f"- **publishes:** {', '.join(git_cfg.get('publish_paths') or [])}",
        f"- **research CPU:** {cpu_line(root)}",
        f"- **research queue:** {queue_line(data)}",
        f"- **last git error:** {last_error or 'none'}",
        "",
    ]
    return "\n".join(lines)


QUEUE_BANDS = ((0, "under 1 hour"), (3600, "1-3 hours"), (3 * 3600, "3-6 hours"), (6 * 3600, "6-12 hours"),
               (12 * 3600, "12-24 hours"), (24 * 3600, "more than a day"))         # (from seconds, label)


def queue_line(data: Path) -> str:
    """How much research work waits, from the scheduler's own measured speed (data/research/status.json `left`,
    docs/CORES.md), in coarse bands so LAB.md doesn't change at every publish. The agents read it before they
    add work (INVENTOR.md: 12 hours or more = develop instead of building new strategies)."""
    try:
        left = json.loads((Path(data) / "research" / "status.json").read_text(encoding="utf-8")).get("left") or {}
    except (OSError, ValueError):
        return "unknown (no research status yet)"
    eta, tasks = float(left.get("eta_s") or 0), int(left.get("tasks") or 0)
    if not tasks:
        return "empty: the cores are free"
    if left.get("eta_vps_s") is not None and left.get("eta_pc_s") is not None:   # the PC helper (research/remote.py)
        return (f"all done: about {band_of(left['eta_pc_s'])} with the PC, {band_of(left['eta_vps_s'])} VPS only "
                "(at the measured speed)")
    return f"about {band_of(eta)} of work left at the measured speed (all cores)"


def band_of(seconds: float) -> str:
    return [label for limit, label in QUEUE_BANDS if float(seconds or 0) >= limit][-1]


def cpu_line(root: Path) -> str:
    """How much CPU research may use: `research.cores` worker processes, one per core, under one scheduler
    (docs/CORES.md)."""
    from .research.lanes import LANES, settings as lane_settings
    n = lane_settings(root)["cores"]
    total = os.cpu_count() or "?"
    return (f"at most **{n} of the PC's {total} cores** for all research (`research.cores`): {n} workers under one "
            f"scheduler; cores 1-{min(n, len(LANES))} serve their lanes first ({', '.join(list(LANES)[:n])}), the rest "
            "take the task that has waited longest; asleep, the workers end")


def write_lab_md(root: Path, data: Path, git_cfg: dict, last_error: str = "") -> bool:
    """Write results/LAB.md when its content changed. Returns True when written."""
    p = Path(root) / "results" / "LAB.md"
    text = lab_md(root, data, git_cfg, last_error)
    try:
        if p.exists() and p.read_text(encoding="utf-8") == text:
            return False
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text, encoding="utf-8", newline="\n")
        return True
    except OSError as e:
        log.warning("results/LAB.md: %s", e)
        return False
