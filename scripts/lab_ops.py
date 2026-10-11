"""Runs the ops files that need Docker on the VPS (docs/VPS.md, phase 4; src/tradelab/ops.py) and keeps
results/ERRORS.md (src/tradelab/errorlog.py) and results/VPS.md (src/tradelab/vpsinfo.py: one look at the VPS).

A cloud agent writes `control/ops/<id>.yaml` (`tradelab ops ask`; the host kinds run here: logs, compose_ps, stats, restart,
git_status, env_keys, auth_status, rebuild, deployed; the other kinds run inside the research service). Cron runs this every minute on the VPS, as root, in the repo:

    * * * * * cd /opt/tradelab/TradeLab && python3 scripts/lab_ops.py >/dev/null 2>&1

It runs a waiting file once per content and writes results/ops/<id>.md, which lab-sync publishes within a
minute (gitsync.fast). Only when .env says LAB_MODE=vps. Standard library only (ops.py is loaded by its path).
"""
from __future__ import annotations

import importlib.util
import os
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load(name: str, file: str):
    """A standard-library-only module of the package, loaded by its path (the host has no package installed)."""
    spec = importlib.util.spec_from_file_location(name, ROOT / "src" / "tradelab" / file)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod                            # a module in sys.modules is what importers expect
    spec.loader.exec_module(mod)
    return mod


def load_ops():
    return load("tradelab_ops", "ops.py")


def env_mode() -> dict:
    """LAB_MODE from .env (the host has no python-dotenv): the one key this script needs."""
    try:
        for line in (ROOT / ".env").read_text(encoding="utf-8").splitlines():
            if line.startswith("LAB_MODE="):
                return {"LAB_MODE": line.split("=", 1)[1].strip().strip("'\"")}
    except OSError:
        pass
    return {}


def lock():
    """An exclusive lock on data/ops/lab_ops.lock, so a long `rebuild` is not started twice by the next cron run (the
    file object is returned and kept open for the run). None: another run holds it. No fcntl (Windows): no lock."""
    try:
        import fcntl
    except ImportError:
        return open(os.devnull)
    path = ROOT / "data" / "ops" / "lab_ops.lock"
    path.parent.mkdir(parents=True, exist_ok=True)
    f = open(path, "w")
    try:
        fcntl.flock(f, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError:
        f.close()
        return None
    return f


def main() -> int:
    started = time.time()
    code = run()
    try:                                               # the cron job's last run, for results/VPS.md (T-108)
        load("tradelab_vpsinfo", "vpsinfo.py").record_run(ROOT / "data", "lab_ops", code, started)
    except Exception:
        pass
    return code


def run() -> int:
    held = lock()
    if held is None:
        print("another lab_ops run is still working")
        return 0
    ops = load_ops()
    if not ops.enabled(env_mode()):
        print("LAB_MODE is not vps: nothing to do")
        return 0
    done = ops.run_pending(ROOT, ROOT / "data", "host", limit=10)
    if done:
        print("answered " + ", ".join(done))
    try:                                               # results/ERRORS.md: rewritten when older than 10 minutes (T-110)
        errorlog = load("tradelab_errorlog", "errorlog.py")
        if errorlog.write(ROOT):
            print("wrote results/ERRORS.md")
    except Exception as e:                             # never lets the error list stop the ops files
        errorlog = None
        print(f"ERRORS.md not written: {type(e).__name__}: {e}")
    try:                                               # results/VPS.md, after ERRORS.md (it reads its newest lines; T-108)
        secrets = errorlog.env_values(ROOT) if errorlog else []
        mask = (lambda t: errorlog.mask(t, secrets)) if errorlog else None
        if load("tradelab_vpsinfo", "vpsinfo.py").write(ROOT, mask=mask):
            print("wrote results/VPS.md")
    except Exception as e:                             # never lets the snapshot stop the ops files
        print(f"VPS.md not written: {type(e).__name__}: {e}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
