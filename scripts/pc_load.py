"""The PC's load and the owner's presence, for the helper's levels (docs/VPS.md -> The PC helps; research/helper.py):
every 2 s the whole PC's CPU use, free RAM, how long since the last key or mouse input, and whether a full-screen
program or the camera / microphone is in use go to data/helper/load.json. A container on Docker Desktop sees only
Docker's VM, not the owner's programs or input, so this runs on Windows itself (stdlib only: no venv needed), started
at logon by a Windows task in the owner's session (input and windows are per session):

    schtasks /Create /TN "TradeLab PC load" /SC ONLOGON /RL LIMITED /F ^
      /TR "pythonw C:\\Users\\Jacek\\Stuff\\Sprzety\\TradeLab\\scripts\\pc_load.py"

    python scripts/pc_load.py --once      one sample, printed and written

The record: {at, cpu (% over the last ~10 s), cpu_now (the last 2 s), cores, free_mb, idle_s, fullscreen, media};
a value it can't read is null (the helper then decides without it). Nothing names a program: only yes / no.
The helper subtracts its own CPU and RAM (its cgroup) to get the other programs' load. Without a fresh file (over
90 s old) the helper measures Docker's VM from /proc and can't see the owner at all.

"""
from __future__ import annotations

import argparse
import ctypes
import json
import os
import sys
import time
from collections import deque
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "data" / "helper" / "load.json"
EVERY_S = 2                   # a sample this often: the helper backs off within seconds of the owner's return
WINDOW = 5                    # "cpu" is the mean over this many samples (~10 s: one spike doesn't count)
CAPS = ("webcam", "microphone")
CONSENT = r"Software\Microsoft\Windows\CurrentVersion\CapabilityAccessManager\ConsentStore"
QUNS_FULLSCREEN = (2, 3, 4)   # SHQueryUserNotificationState: busy (full-screen app), Direct3D full screen, presentation
DESKTOP = ("Progman", "WorkerW", "Shell_TrayWnd")


class FILETIME(ctypes.Structure):
    _fields_ = [("lo", ctypes.c_uint32), ("hi", ctypes.c_uint32)]


class MEMORYSTATUSEX(ctypes.Structure):
    _fields_ = [("dwLength", ctypes.c_uint32), ("dwMemoryLoad", ctypes.c_uint32), ("ullTotalPhys", ctypes.c_uint64),
                ("ullAvailPhys", ctypes.c_uint64), ("ullTotalPageFile", ctypes.c_uint64),
                ("ullAvailPageFile", ctypes.c_uint64), ("ullTotalVirtual", ctypes.c_uint64),
                ("ullAvailVirtual", ctypes.c_uint64), ("ullAvailExtendedVirtual", ctypes.c_uint64)]


class LASTINPUTINFO(ctypes.Structure):
    _fields_ = [("cbSize", ctypes.c_uint32), ("dwTime", ctypes.c_uint32)]


class RECT(ctypes.Structure):
    _fields_ = [("left", ctypes.c_long), ("top", ctypes.c_long), ("right", ctypes.c_long), ("bottom", ctypes.c_long)]


class MONITORINFO(ctypes.Structure):
    _fields_ = [("cbSize", ctypes.c_uint32), ("rcMonitor", RECT), ("rcWork", RECT), ("dwFlags", ctypes.c_uint32)]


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


def idle_s() -> float | None:
    """Seconds since the owner's last key or mouse input (this session's), None where it can't be read."""
    if sys.platform != "win32":
        return None
    try:
        li = LASTINPUTINFO()
        li.cbSize = ctypes.sizeof(LASTINPUTINFO)
        if not ctypes.windll.user32.GetLastInputInfo(ctypes.byref(li)):
            return None
        return round(((ctypes.windll.kernel32.GetTickCount() - li.dwTime) & 0xFFFFFFFF) / 1000, 1)
    except (OSError, AttributeError):
        return None


def fullscreen() -> bool | None:
    """A full-screen program in front (a game, a full-screen video or presentation), None where it can't be read."""
    if sys.platform != "win32":
        return None
    try:
        state = ctypes.c_int(0)
        if ctypes.windll.shell32.SHQueryUserNotificationState(ctypes.byref(state)) == 0 and state.value in QUNS_FULLSCREEN:
            return True
        user32 = ctypes.windll.user32
        user32.GetForegroundWindow.restype = ctypes.c_void_p
        user32.MonitorFromWindow.restype = ctypes.c_void_p
        user32.MonitorFromWindow.argtypes = [ctypes.c_void_p, ctypes.c_uint32]
        user32.GetWindowRect.argtypes = [ctypes.c_void_p, ctypes.POINTER(RECT)]
        user32.GetMonitorInfoW.argtypes = [ctypes.c_void_p, ctypes.POINTER(MONITORINFO)]
        user32.GetClassNameW.argtypes = [ctypes.c_void_p, ctypes.c_wchar_p, ctypes.c_int]
        hwnd = user32.GetForegroundWindow()
        if not hwnd:
            return False
        cls = ctypes.create_unicode_buffer(64)
        user32.GetClassNameW(hwnd, cls, 64)
        if cls.value in DESKTOP:
            return False
        r, mi = RECT(), MONITORINFO()
        mi.cbSize = ctypes.sizeof(MONITORINFO)
        if not user32.GetWindowRect(hwnd, ctypes.byref(r)):
            return None
        if not user32.GetMonitorInfoW(user32.MonitorFromWindow(hwnd, 2), ctypes.byref(mi)):   # 2: the nearest monitor
            return None
        m = mi.rcMonitor          # full screen covers the monitor exactly; a maximized window overhangs it by its borders
        return (r.left, r.top, r.right, r.bottom) == (m.left, m.top, m.right, m.bottom)
    except (OSError, AttributeError):
        return None


def _in_use(winreg, key, depth: int) -> bool:
    """An app under `key` (or NonPackaged's, one level down) holds the device now: started, never stopped."""
    i = 0
    while True:
        try:
            name = winreg.EnumKey(key, i)
        except OSError:
            return False
        i += 1
        try:
            with winreg.OpenKey(key, name) as sub:
                try:
                    start = winreg.QueryValueEx(sub, "LastUsedTimeStart")[0]
                    stop = winreg.QueryValueEx(sub, "LastUsedTimeStop")[0]
                    if start and not stop:
                        return True
                except OSError:
                    pass
                if depth and _in_use(winreg, sub, depth - 1):
                    return True
        except OSError:
            continue


def media() -> bool | None:
    """The camera or the microphone in use (a video call), from Windows' privacy records; None where unreadable."""
    if sys.platform != "win32":
        return None
    try:
        import winreg
        for cap in CAPS:
            with winreg.OpenKey(winreg.HKEY_CURRENT_USER, f"{CONSENT}\\{cap}") as key:
                if _in_use(winreg, key, 1):
                    return True
        return False
    except OSError:
        return None


class Sampler:
    """The CPU over the last sample and over the last WINDOW samples, from the system's busy / total counters."""

    def __init__(self):
        self.marks: deque = deque([cpu_times()], maxlen=WINDOW + 1)

    def one(self) -> dict:
        self.marks.append(cpu_times())
        (b0, t0), (b1, t1), (bn, tn) = self.marks[0], self.marks[-2], self.marks[-1]
        pct = lambda b, t: round(b / t * 100, 1) if t > 0 else 0.0           # noqa: E731
        return {"at": datetime.now(timezone.utc).isoformat(timespec="seconds"), "cpu": pct(bn - b0, tn - t0),
                "cpu_now": pct(bn - b1, tn - t1), "cores": os.cpu_count() or 1, "free_mb": free_mb(),
                "idle_s": idle_s(), "fullscreen": fullscreen(), "media": media()}


def write(rec: dict, out: Path = OUT) -> None:
    out.parent.mkdir(parents=True, exist_ok=True)
    tmp = out.with_suffix(".tmp")
    tmp.write_text(json.dumps(rec), encoding="utf-8")
    os.replace(tmp, out)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--once", action="store_true", help="one sample, printed")
    a = ap.parse_args()
    s = Sampler()
    if a.once:
        time.sleep(EVERY_S)
        rec = s.one()
        write(rec)
        print(json.dumps(rec))
        return 0
    while True:
        time.sleep(EVERY_S)
        try:
            write(s.one())
        except OSError:                                                     # a locked file: the next sample writes
            pass


if __name__ == "__main__":
    sys.exit(main())
