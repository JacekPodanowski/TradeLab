"""The Lab runs the code on main (docs/GITHUB.md §3).

When a pull brings new `src/` (a cloud session merged its work), each Lab worker notices it between two steps
and exits; Docker (`restart: unless-stopped`) starts it again on the new code, because the Lab's image installs
the mounted repo in editable mode. A changed `pyproject.toml` needs a new image instead: the worker keeps the
code it has and lab-sync raises `LAB_REBUILD` once. Off with `git.reload_code: false` in control/bot.yaml.

Each worker records the commit it started on in data/lab/code/<name>.json; lab-sync writes them to
results/LAB.md, so a cloud session sees which commit every Lab worker runs.
"""
from __future__ import annotations

import json
import logging
import os
import subprocess
import time
from datetime import datetime, timezone
from pathlib import Path

import yaml

log = logging.getLogger("tradelab.code")
UTC = timezone.utc
WORKERS = ("lab-sync", "research", "analyzer")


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
        if data is not None and self.start["commit"]:
            d = _dir(data)
            try:
                d.mkdir(parents=True, exist_ok=True)
                (d / f"{name}.json").write_text(json.dumps({"commit": code_commit(self.root),
                                                            "since": datetime.now(UTC).isoformat(timespec="seconds")}),
                                                encoding="utf-8")
            except OSError as e:
                log.warning("code version of %s not recorded: %s", name, e)

    def check(self, force: bool = False) -> str | None:
        from .gitsync import config
        if not self.start["src"] or not config(self.root)["reload_code"]:
            return None
        if not force and time.monotonic() - self.checked < self.every_s:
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


def lab_md(root: Path, data: Path, git_cfg: dict, last_error: str = "", now: datetime | None = None) -> str:
    """results/LAB.md: what the Lab runs, for cloud sessions. Changes only when the code, a setting or an error
    changes (and once a day), so the hourly publish doesn't commit it for nothing."""
    now = now or datetime.now(UTC)
    head = code_commit(root) or "?"
    running = []
    for name in WORKERS:
        try:
            r = json.loads((_dir(data) / f"{name}.json").read_text(encoding="utf-8"))
            mark = "" if r.get("commit") == head else " (older: restarts by itself)" if git_cfg.get("reload_code") else " (older: restart it)"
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
        f"- **last git error:** {last_error or 'none'}",
        "",
    ]
    return "\n".join(lines)


def cpu_line(root: Path) -> str:
    """How much CPU research may use: the lanes' shared limit (`research.cores`), and what one step may take of the
    spare cores (`backfill.workers`, `parallel.workers`)."""
    from .research.backfill import settings
    from .research.lanes import LANES, settings as lane_settings
    try:
        evo = yaml.safe_load((Path(root) / "control" / "evolution.yaml").read_text(encoding="utf-8")) or {}
    except (OSError, yaml.YAMLError):
        evo = {}
    par = (evo.get("parallel") or {}).get("workers", 1)
    ls = lane_settings(root)
    total = os.cpu_count() or "?"
    if not ls["lanes"]:
        return f"one step at a time, up to {settings(root)['workers']} backtests side by side · the PC has {total} cores"
    return (f"at most **{ls['cores']} of the PC's {total} cores** for all research (`research.cores`): "
            f"{len(LANES)} lanes at once ({', '.join(LANES)}), 1 core each while working; idle lanes' cores go to a "
            f"step that can use them (a backfill batch or job up to {settings(root)['workers']}, the evolver up to {par})")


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
