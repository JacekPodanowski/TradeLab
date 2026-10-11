"""Runs the ops files that need Docker on the VPS (docs/VPS.md, phase 4; src/tradelab/ops.py).

A cloud agent writes `control/ops/<id>.yaml` (`tradelab ops ask`; the host kinds run here: logs, compose_ps, stats, restart,
git_status, env_keys; the other kinds run inside the research service). Cron runs this every 2 minutes on the VPS, as root, in the repo:

    */2 * * * * cd /opt/tradelab/TradeLab && python3 scripts/lab_ops.py >/dev/null 2>&1

It runs a waiting file once per content and writes results/ops/<id>.md, which the Lab publishes with the other
results. Only when .env says LAB_MODE=vps. Standard library only (ops.py is loaded by its path).
"""
from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load_ops():
    spec = importlib.util.spec_from_file_location("tradelab_ops", ROOT / "src" / "tradelab" / "ops.py")
    mod = importlib.util.module_from_spec(spec)
    sys.modules["tradelab_ops"] = mod                  # dataclass-free, but a module in sys.modules is what importers expect
    spec.loader.exec_module(mod)
    return mod


def env_mode() -> dict:
    """LAB_MODE from .env (the host has no python-dotenv): the one key this script needs."""
    try:
        for line in (ROOT / ".env").read_text(encoding="utf-8").splitlines():
            if line.startswith("LAB_MODE="):
                return {"LAB_MODE": line.split("=", 1)[1].strip().strip("'\"")}
    except OSError:
        pass
    return {}


def main() -> int:
    ops = load_ops()
    if not ops.enabled(env_mode()):
        print("LAB_MODE is not vps: nothing to do")
        return 0
    done = ops.run_pending(ROOT, ROOT / "data", "host", limit=10)
    if done:
        print("answered " + ", ".join(done))
    return 0


if __name__ == "__main__":
    sys.exit(main())
