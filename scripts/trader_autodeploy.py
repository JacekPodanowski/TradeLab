"""The Trader updates itself (owner, 2026-10-06): an hour after each routine run, new code on `main` reaches it.

The Lab pulls `main` within minutes and its workers restart on new code by themselves, but the Trader runs from a
built image: before this, a Trader fix waited for someone to rebuild it by hand (T-53 waited a day). **It runs on the
VPS** (owner, 2026-10-11: the Trader lives there), from cron every hour at :07 (the script itself picks the hours): it acts only at 00:07, 03:07, 08:07, 15:07 and 18:07 UTC, an hour after the routine runs (the Inventor 23:00 and 11:00,
the Developer 02:00 and 14:00, the Keeper 22:00 and 10:00, the Executor 01:00, 07:00, 13:00 and 17:00 UTC; owner, 2026-10-27), so the Trader restarts at most 5 times a day and only after a routine pushed.

    .venv\\Scripts\\python scripts/trader_autodeploy.py            the scheduled run (does nothing outside its hours)
    .venv\\Scripts\\python scripts/trader_autodeploy.py --now      check and deploy now, whatever the hour
    .venv\\Scripts\\python scripts/trader_autodeploy.py --dry-run  say what it would do
    python3 scripts/trader_autodeploy.py --force                   the hard way (owner only, demo): deploy now even with open
                                                                   positions; never from a routine or an ops file

Each run: `git fetch origin main`; the Trader's code fingerprint on origin/main (the git trees of src/, Dockerfile,
pyproject.toml) against the `tradelab.code` label of the image the Trader runs. The same → nothing.
Different → only when the Trader is idle (online, no open position, no pending order; asked through the Lab's
`lab-sync` container, which holds the token): build the image from a clean checkout of origin/main
(data/trader-build, a git worktree: never the working copy, which may hold someone's unfinished work), label it, and
recreate the container: the Trader is the `trader` service of the Lab's docker-compose.yml on the VPS and the PC alike
(`docker compose up -d --no-build trader`; the separate deploy/trader stack is gone since 2026-10-10).
Busy → it waits for the next slot. Strategies and control/ never need this: the Lab sends them as the bundle. Every
run is one line in data/trader_autodeploy.log. Docker must be running. Anywhere but the VPS (LAB_MODE=vps) it
refuses: on the PC it would start a second Trader on the same broker login; `--pc` overrides it for the PC's
emergency Trader only (docs/DOCKER.md). The PC's old Windows task "TradeLab Trader autodeploy" stays disabled.
"""
from __future__ import annotations

import argparse
import os
import shutil
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HOURS_UTC = (0, 3, 8, 15, 18)                  # an hour after the routine runs (CEST, owner 2026-10-18: the Keeper 22:00 and the Inventor 23:00; the Executor 01:00 and the Developer 02:00; the Executor 07:00; the Keeper 10:00 and the Executor 12:00; the Executor 17:00)
CODE_PATHS = ("src", "config", "Dockerfile", "pyproject.toml")   # config/: the image copies it
                                                                                  # (broker symbol maps, costs)
IMAGE = "tradelab-trader:latest"
LABEL = "tradelab.code"
COMPOSE = ["docker", "compose", "-f", str(ROOT / "docker-compose.yml")]     # the Trader is its `trader` service
BUILD_DIR = ROOT / "data" / "trader-build"
LOG = ROOT / "data" / "trader_autodeploy.log"
NO_WINDOW = 0x08000000 if sys.platform == "win32" else 0          # no console flashing from the scheduled task
IDLE_PROBE = ("from tradelab.sync.lab import Lab; t = Lab().check('primary'); s = t.get('status') or {}; "
              "print(int(bool(t.get('online'))), len(s.get('positions') or []), int(s.get('orders') or 0))")


def run(cmd: list[str], cwd: Path = ROOT, timeout: int = 900) -> str:
    out = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, timeout=timeout, creationflags=NO_WINDOW)
    if out.returncode:
        raise RuntimeError(f"{' '.join(cmd[:4])}…: {(out.stderr or out.stdout).strip()[-300:]}")
    return out.stdout.strip()


def lab_mode(env_file: Path = ROOT / ".env", environ=os.environ) -> str:
    """LAB_MODE (local | vps): the environment's, else the .env line (only that key is read)."""
    v = environ.get("LAB_MODE")
    if v is None:
        try:
            for line in env_file.read_text(encoding="utf-8").splitlines():
                if line.strip().startswith("LAB_MODE="):
                    v = line.split("=", 1)[1]
        except OSError:
            v = None
    return "vps" if (v or "").strip().strip('"').lower() == "vps" else "local"


def up_command(mode: str = "") -> list[str]:
    """How the Trader's container is recreated on the new image (the same on the VPS and the PC)."""
    return COMPOSE + ["up", "-d", "--no-build", "trader"]


def due(now: datetime, hours=HOURS_UTC) -> bool:
    """The scheduled slot: the task fires at :07 every hour; act only in the hours after the routine runs."""
    return now.astimezone(timezone.utc).hour in hours


def fingerprint(ref: str = "origin/main") -> str:
    """The Trader's code on `ref`: its trees' ids, so a change anywhere in them (and only there) changes it."""
    ids = []
    for p in CODE_PATHS:
        try:
            ids.append(run(["git", "rev-parse", f"{ref}:{p}"]))
        except RuntimeError:
            ids.append("-")                     # a path that doesn't exist on ref
    return ",".join(i[:12] for i in ids)


def running_code() -> str | None:
    """The fingerprint the image was built from (None: an image built by hand, without the label)."""
    try:
        v = run(["docker", "image", "inspect", IMAGE, "--format", f'{{{{index .Config.Labels "{LABEL}"}}}}'])
    except RuntimeError:
        return None
    return v if v and v != "<no value>" else None


def idle() -> tuple[bool, str]:
    """(may restart now, why): online with no position and no pending order, asked through lab-sync."""
    try:
        online, pos, orders = map(int, run(COMPOSE[:2] + ["exec", "-T", "lab-sync", "python", "-c", IDLE_PROBE],
                                           timeout=120).split()[-3:])
    except (RuntimeError, ValueError, subprocess.TimeoutExpired) as e:
        return False, f"can't ask the Trader ({e})"
    if not online:
        return True, "the Trader is offline: start it on the new code"
    if pos or orders:
        return False, f"busy: {pos} position(s), {orders} pending order(s)"
    return True, "idle"


def decide(new: str, current: str | None, may: bool, why: str) -> tuple[str, str]:
    """("skip" | "wait" | "deploy", reason)."""
    if new == current:
        return "skip", "the Trader runs main's code"
    if not may:
        return "wait", why
    return "deploy", f"new code ({current or 'unlabelled image'} -> {new}); {why}"


def _worktree_ok() -> bool:
    """data/trader-build is still a registered worktree (a `git worktree prune` elsewhere can drop its record and
    leave a .git file pointing at nothing: then every checkout fails, 2026-10-07)."""
    if not (BUILD_DIR / ".git").exists():
        return False
    try:
        run(["git", "rev-parse", "--git-dir"], cwd=BUILD_DIR)
        return True
    except RuntimeError:
        return False


def deploy(fp: str, sha: str) -> None:
    if _worktree_ok():
        run(["git", "checkout", "--detach", "--force", sha], cwd=BUILD_DIR)
    else:
        if BUILD_DIR.exists():                                     # a stale copy: only a build folder, rebuilt below
            shutil.rmtree(BUILD_DIR)
        BUILD_DIR.parent.mkdir(parents=True, exist_ok=True)
        run(["git", "worktree", "prune"])
        run(["git", "worktree", "add", "--detach", "--force", str(BUILD_DIR), sha])
    run(["docker", "build", "-q", "--target", "trader", "--label", f"{LABEL}={fp}", "--label", f"tradelab.commit={sha}",
         "-t", IMAGE, str(BUILD_DIR)], timeout=1800)
    run(up_command(lab_mode()), timeout=300)


def log(line: str) -> None:
    LOG.parent.mkdir(parents=True, exist_ok=True)
    with LOG.open("a", encoding="utf-8") as f:
        f.write(f"{datetime.now(timezone.utc):%Y-%m-%d %H:%M} UTC  {line}\n")
    print(line)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Rebuild and restart the Trader when main changed its code.")
    ap.add_argument("--now", action="store_true", help="check now, whatever the hour")
    ap.add_argument("--dry-run", action="store_true", help="say what it would do, change nothing")
    ap.add_argument("--force", action="store_true",
                    help="the hard way (owner only, demo): deploy now even with open positions or orders; implies --now")
    ap.add_argument("--pc",action="store_true", help="run on a machine that isn't the VPS (the PC's emergency Trader)")
    a = ap.parse_args(argv)
    if lab_mode() != "vps" and not a.pc:
        print("trader_autodeploy runs on the VPS (LAB_MODE=vps), where the Trader lives; here it would start a second "
              "Trader. --pc only for the PC's emergency Trader (docs/DOCKER.md).")
        return 2
    if not (a.now or a.force or a.dry_run or due(datetime.now(timezone.utc))):
        return 0
    try:
        run(["git", "fetch", "-q", "origin", "main"], timeout=300)
        sha = run(["git", "rev-parse", "origin/main"])[:12]
        new, current = fingerprint(), running_code()
        may, why = idle() if new != current else (True, "")
        if a.force and not may:                                 # the owner's hard way: positions stay at the broker
            may, why = True, f"FORCED by the owner ({why})"
        action, reason = decide(new, current, may, why)
        if action == "deploy" and not a.dry_run:
            deploy(new, sha)
            log(f"deployed main {sha}: {reason}")
        else:
            log(f"{'dry run: would ' if a.dry_run else ''}{action} (main {sha}): {reason}")
    except Exception as e:                                      # one line in the log; the next slot tries again
        log(f"error: {type(e).__name__}: {e}")
        return 1
    return 0


def record_run(code: int, started: float) -> None:
    """This run's end and exit code in data/lab/cron/trader_autodeploy.json, for results/VPS.md (src/tradelab/vpsinfo.py)."""
    try:
        import importlib.util
        spec = importlib.util.spec_from_file_location("tradelab_vpsinfo", ROOT / "src" / "tradelab" / "vpsinfo.py")
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        mod.record_run(ROOT / "data", "trader_autodeploy", code, started)
    except Exception:                                            # noqa: BLE001  the record never fails the job
        pass


if __name__ == "__main__":
    t0 = time.time()
    rc = main()
    record_run(rc, t0)
    sys.exit(rc)
