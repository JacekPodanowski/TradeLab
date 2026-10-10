"""What the Lab may take from its machine: cores, RAM and disk, set in .env (owner, 2026-10-10; docs/VPS.md).

The same Lab runs on the owner's PC (`LAB_MODE=local`) and on a VPS shared with a web-hosting project
(`LAB_MODE=vps`), where it must stay inside fixed limits and give way to the other project:

    LAB_MODE      local | vps (default local)
    LAB_CORES     research workers at most (unset: control/bot.yaml research.cores); docker-compose.yml also caps
                  the research container's CPUs at it (`cpus:`), and its low cpu_shares let the other project win
    LAB_RAM_MB    the research container's memory (docker-compose.yml `mem_limit`); the workers are sized to fit
    LAB_DISK_GB   data/ at most: over it, new bars stop being downloaded and the status says so

RAM can't be taken back from a running process, so the number of workers is decided before they start:
    workers = min(cores, (RAM - COORDINATOR_MB) // a worker's size)
where a worker's size is the highest a worker process reached on any of the last PEAK_DAYS days (its VmHWM), +20%,
never under WORKER_MB_MIN. The peaks live in data/research/resources.json. Without LAB_RAM_MB and without a cgroup
memory limit (the PC as it was), the RAM doesn't limit the workers.
"""
from __future__ import annotations

import json
import os
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Iterable, Mapping

UTC = timezone.utc
COORDINATOR_MB = 400          # the research service's own process (planners, scheduler, git, the harvester sync)
WORKER_MB_MIN = 600           # a worker's size until its peaks are measured (a backtest's months, numpy, the engine)
PEAK_MARGIN = 1.2             # room above the highest measured peak
PEAK_DAYS = 7                 # a peak counts this long: one heavy task doesn't shrink the Lab forever
CGROUP_FILES = ("/sys/fs/cgroup/memory.max", "/sys/fs/cgroup/memory/memory.limit_in_bytes")


def env_int(env: Mapping[str, str], key: str) -> int | None:
    v = (env.get(key) or "").strip()
    try:
        n = int(float(v))
    except ValueError:
        return None
    return n if n > 0 else None


def mode(env: Mapping[str, str] | None = None) -> str:
    env = os.environ if env is None else env
    return "vps" if (env.get("LAB_MODE") or "").strip().lower() == "vps" else "local"


def cgroup_ram_mb(files: Iterable[str] = CGROUP_FILES) -> int | None:
    """The container's memory limit in MB, when it has one (`max` or a huge number: none)."""
    for f in files:
        try:
            v = Path(f).read_text().strip()
        except OSError:
            continue
        if v.isdigit() and int(v) < 1 << 50:
            return int(v) // (1 << 20)
        return None
    return None


def ram_mb(env: Mapping[str, str] | None = None, cgroup=cgroup_ram_mb) -> int | None:
    env = os.environ if env is None else env
    return env_int(env, "LAB_RAM_MB") or cgroup()


# ---------------- a worker's size: its measured peaks ----------------
def peaks_path(data: Path) -> Path:
    return data / "research" / "resources.json"


def read_peaks(data: Path) -> dict[str, int]:
    try:
        return {k: int(v) for k, v in (json.loads(peaks_path(data).read_text(encoding="utf-8")).get("peaks") or {}).items()}
    except (OSError, ValueError, AttributeError):
        return {}


def process_peak_mb(pid: int) -> int | None:
    """A process's highest resident memory so far (VmHWM, Linux), in MB."""
    try:
        for line in Path(f"/proc/{pid}/status").read_text().splitlines():
            if line.startswith("VmHWM:"):
                return int(line.split()[1]) // 1024
    except (OSError, ValueError, IndexError):
        return None
    return None


def record_peaks(data: Path, pids: Iterable[int], now: datetime | None = None, peak=process_peak_mb) -> int | None:
    """Today's highest worker peak, kept with the last PEAK_DAYS days'. Returns the new peak (None: nothing read)."""
    now = now or datetime.now(UTC)
    vals = [v for v in (peak(p) for p in pids) if v]
    if not vals:
        return None
    day = now.strftime("%Y-%m-%d")
    peaks = read_peaks(data)
    if max(vals) <= peaks.get(day, 0):
        return peaks[day]
    peaks[day] = max(vals)
    oldest = (now - timedelta(days=PEAK_DAYS - 1)).strftime("%Y-%m-%d")
    peaks = {k: v for k, v in sorted(peaks.items()) if k >= oldest}
    p = peaks_path(data)
    p.parent.mkdir(parents=True, exist_ok=True)
    tmp = p.with_suffix(f".{os.getpid()}.tmp")
    tmp.write_text(json.dumps({"peaks": peaks}, indent=1), encoding="utf-8")
    os.replace(tmp, p)
    return peaks[day]


def worker_mb(data: Path, now: datetime | None = None) -> int:
    now = now or datetime.now(UTC)
    oldest = (now - timedelta(days=PEAK_DAYS - 1)).strftime("%Y-%m-%d")
    recent = [v for k, v in read_peaks(data).items() if k >= oldest]
    return max(WORKER_MB_MIN, int(max(recent, default=0) * PEAK_MARGIN))


def workers(root: Path, data: Path, env: Mapping[str, str] | None = None, now: datetime | None = None,
            cgroup=cgroup_ram_mb) -> dict:
    """How many research workers to run: {workers, cores, ram_mb, worker_mb, why}."""
    env = os.environ if env is None else env
    from .lanes import settings
    cores = env_int(env, "LAB_CORES") or settings(root)["cores"]
    ram = ram_mb(env, cgroup)
    size = worker_mb(data, now)
    n, why = cores, f"{cores} cores"
    if ram is not None:
        fit = max(1, (ram - COORDINATOR_MB) // size)
        if fit < cores:
            n, why = fit, f"{ram} MB fits {fit} workers of ~{size} MB (cores: {cores})"
    return {"workers": n, "cores": cores, "ram_mb": ram, "worker_mb": size, "mode": mode(env), "why": why}


# ---------------- disk ----------------
def dir_size_gb(path: Path) -> float:
    total = 0
    stack = [path]
    while stack:
        try:
            with os.scandir(stack.pop()) as it:
                for e in it:
                    try:
                        if e.is_dir(follow_symlinks=False):
                            stack.append(Path(e.path))
                        elif e.is_file(follow_symlinks=False):
                            total += e.stat(follow_symlinks=False).st_size
                    except OSError:
                        continue
        except OSError:
            continue
    return total / (1 << 30)


def disk(data: Path, env: Mapping[str, str] | None = None, size=None) -> dict:
    """{used_gb, limit_gb, over}: data/ against LAB_DISK_GB (no limit set: never over)."""
    env = os.environ if env is None else env
    limit = env_int(env, "LAB_DISK_GB")
    used = round((size or dir_size_gb)(data), 2)
    return {"used_gb": used, "limit_gb": limit, "over": bool(limit and used >= limit)}
