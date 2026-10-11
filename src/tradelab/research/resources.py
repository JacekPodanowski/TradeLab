"""What the Lab may take from its machine: cores, RAM and disk, set in .env (owner, 2026-10-10; docs/VPS.md).

The same Lab runs on the owner's PC (`LAB_MODE=local`) and on a VPS shared with a web-hosting project
(`LAB_MODE=vps`), where it must stay inside fixed limits and give way to the other project:

    LAB_MODE      local | vps (default local)
    LAB_CORES     research workers at most (unset: control/bot.yaml research.cores); docker-compose.yml also caps
                  the research container's CPUs at it (`cpus:`), and its low cpu_shares let the other project win
    LAB_RAM_MB    the research container's memory (docker-compose.yml `mem_limit`); the tasks share it (research/memory.py)
    LAB_DISK_GB   data/ at most: over it, new bars stop being downloaded and the status says so

The workers are always LAB_CORES (owner, 2026-10-11, T-116: the cores are never cut to save RAM). The RAM is
shared per task instead: a task starts only when its learned memory need fits next to what the running tasks hold,
and a heavy one takes the room of several slots (research/memory.py, the scheduler's budget; docs/CORES.md -> Memory).
Without LAB_RAM_MB and without a cgroup memory limit (the PC), there is no budget.
"""
from __future__ import annotations

import os
from pathlib import Path
from typing import Iterable, Mapping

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


def workers(root: Path, data: Path, env: Mapping[str, str] | None = None, cgroup=cgroup_ram_mb) -> dict:
    """How many research workers to run and the memory they share: {workers, cores, ram_mb, mode, why}."""
    env = os.environ if env is None else env
    from .lanes import settings
    cores = env_int(env, "LAB_CORES") or settings(root)["cores"]
    ram = ram_mb(env, cgroup)
    why = f"{cores} cores" + (f"; the tasks share {ram} MB, a heavy one takes several slots' room" if ram else "")
    return {"workers": cores, "cores": cores, "ram_mb": ram, "mode": mode(env), "why": why}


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
