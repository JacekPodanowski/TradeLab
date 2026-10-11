"""The PC's load for the helper's back-off (docs/VPS.md phase 2; research/helper.py): every 30 s the whole PC's CPU use
and free RAM go to data/helper/load.json. A container on Docker Desktop sees only Docker's VM, not the owner's other
programs, so this runs on Windows itself (stdlib only: no venv needed), started at logon by a Windows task:

    schtasks /Create /TN "TradeLab PC load" /SC ONLOGON /RL LIMITED /F ^
      /TR "pythonw C:\\Users\\Jacek\\Stuff\\Sprzety\\TradeLab\\scripts\\pc_load.py"

    python scripts/pc_load.py --once      one 30 s sample, printed and written

The helper subtracts its own CPU and RAM (its cgroup) to get the other programs' load. Without a fresh file (over
90 s old) the helper measures from /proc instead.
"""
from __future__ import annotations

import argparse
import ctypes
import json
import os
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "data" / "helper" / "load.json"
EVERY_S = 30


class FILETIME(ctypes.Structure):
    _fields_ = [("lo", ctypes.c_uint32), ("hi", ctypes.c_uint32)]


class MEMORYSTATUSEX(ctypes.Structure):
    _fields_ = [("dwLength", ctypes.c_uint32), ("dwMemoryLoad", ctypes.c_uint32), ("ullTotalPhys", ctypes.c_uint64),
                ("ullAvailPhys", ctypes.c_uint64), ("ullTotalPageFile", ctypes.c_uint64),
                ("ullAvailPageFile", ctypes.c_uint64), ("ullTotalVirtual", ctypes.c_uint64),
                ("ullAvailVirtual", ctypes.c_uint64), ("ullAvailExtendedVirtual", ctypes.c_uint64)]


def cpu_times() -> tuple[int, int]:
    """(busy, total) since boot, in the system's units."""
    if sys.platform == "win32":
        idle, kernel, user = FILETIME(), FILETIME(), FILETIME()
        ctypes.windll.kernel32.GetSystemTimes(ctypes.byref(idle), ctypes.byref(kernel), ctypes.byref(user))
        v = lambda f: (f.hi << 32) | f.lo                                   # noqa: E731
        total = v(kernel) + v(user)                                         # kernel time includes the idle time
        return total - v(idle), total
    vals = [int(x) for x in Path("/proc/stat").read_text().splitlines()[0].split()[1:]]
    idle = vals[3] + (vals[4] if len(vals) > 4 else 0)
    return sum(vals) - idle, sum(vals)


def free_mb() -> int:
    if sys.platform == "win32":
        m = MEMORYSTATUSEX()
        m.dwLength = ctypes.sizeof(MEMORYSTATUSEX)
        ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(m))
        return int(m.ullAvailPhys // (1 << 20))
    for line in Path("/proc/meminfo").read_text().splitlines():
        if line.startswith("MemAvailable:"):
            return int(line.split()[1]) // 1024
    return 0


def one(every_s: float = EVERY_S) -> dict:
    b0, t0 = cpu_times()
    time.sleep(every_s)
    b1, t1 = cpu_times()
    cpu = round((b1 - b0) / (t1 - t0) * 100, 1) if t1 > t0 else 0.0
    rec = {"at": datetime.now(timezone.utc).isoformat(timespec="seconds"), "cpu": cpu, "cores": os.cpu_count() or 1,
           "free_mb": free_mb()}
    OUT.parent.mkdir(parents=True, exist_ok=True)
    tmp = OUT.with_suffix(".tmp")
    tmp.write_text(json.dumps(rec), encoding="utf-8")
    os.replace(tmp, OUT)
    return rec


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--once", action="store_true", help="one sample, printed")
    a = ap.parse_args()
    if a.once:
        print(json.dumps(one()))
        return 0
    while True:
        try:
            one()
        except OSError:                                                     # a locked file: the next sample writes
            time.sleep(5)


if __name__ == "__main__":
    sys.exit(main())
