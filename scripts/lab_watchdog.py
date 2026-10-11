"""The Lab's watchdog (owner, 2026-10-06): a crashed Lab service starts again by itself.

Docker's `restart: unless-stopped` restarts a crashing container, but it gives up after a crash loop and doesn't
pick up again after Docker Desktop was paused: on 2026-10-06 lab-sync crashed 33 times on a broken
control/bot.yaml, then stayed down for 3 hours. **On the VPS** cron runs this every 5 minutes (docs/VPS.md; the PC's
old Windows task "TradeLab Lab watchdog" is disabled: the PC runs only the panel and the helper): every TradeLab container (the Lab's compose project, the Trader included) that has exited **with an
error** is started again with `docker compose up -d <service>`. A container you stopped yourself (`docker stop`,
`docker compose stop`: exit code 0, 137 or 143) is left alone, and nothing happens while Docker Desktop is paused or
stopped. Each restart is a line in data/lab_watchdog.log.

    .venv\\Scripts\\python scripts/lab_watchdog.py              the scheduled run
    .venv\\Scripts\\python scripts/lab_watchdog.py --dry-run    say what it would restart

Every run also writes data/lab/containers.json (each service's state and restart count): results/HEALTH.md shows it
(docs/VPS.md, phase 4: the cloud sees the VPS's containers without a Local agent).
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LOG = ROOT / "data" / "lab_watchdog.log"
NO_WINDOW = 0x08000000 if sys.platform == "win32" else 0          # no console flashing from the scheduled task
STOPPED_BY_HAND = (0, 137, 143)                                  # a clean exit, SIGKILL or SIGTERM from `docker stop`
PROJECTS = {"tradelab": ["docker", "compose", "-f", str(ROOT / "docker-compose.yml")]}   # the Trader is its `trader` service


def run(cmd: list[str], timeout: int = 120) -> subprocess.CompletedProcess:
    return subprocess.run(cmd, capture_output=True, text=True, timeout=timeout, cwd=ROOT, creationflags=NO_WINDOW)


def log(line: str) -> None:
    LOG.parent.mkdir(parents=True, exist_ok=True)
    with LOG.open("a", encoding="utf-8") as f:
        f.write(f"{datetime.now(timezone.utc).isoformat(timespec='seconds')} {line}\n")


def crashed(rows: list[dict]) -> list[str]:
    """The services of `docker compose ps -a` rows that exited with an error (not stopped by hand)."""
    out = []
    for r in rows:
        if r.get("State") == "exited" and int(r.get("ExitCode") or 0) not in STOPPED_BY_HAND:
            out.append(r["Service"])
    return out


def rows(compose: list[str]) -> list[dict] | None:
    p = run([*compose, "ps", "-a", "--format", "json"])
    if p.returncode != 0:
        return None                                              # Docker Desktop paused or not running
    text = p.stdout.strip()
    if not text:
        return []
    if text.startswith("["):
        return json.loads(text)
    return [json.loads(ln) for ln in text.splitlines() if ln.strip()]   # newer compose: one object a line


def restart_counts(ids: list[str]) -> dict[str, int]:
    """{container id (12 chars): RestartCount} from `docker inspect`; {} when it fails."""
    if not ids:
        return {}
    p = run(["docker", "inspect", "--format", "{{.Id}} {{.RestartCount}}", *ids])
    out = {}
    for ln in p.stdout.splitlines() if p.returncode == 0 else []:
        cid, _, n = ln.partition(" ")
        if n.strip().isdigit():
            out[cid[:12]] = int(n)
    return out


def snapshot(rs: list[dict], counts: dict[str, int]) -> dict:
    """{service: {state, status, exit_code, restarts}}: the containers as the cloud sees them in HEALTH.md."""
    return {r["Service"]: {"state": r.get("State"), "status": r.get("Status"), "exit_code": int(r.get("ExitCode") or 0),
                           "restarts": counts.get(str(r.get("ID") or "")[:12])} for r in rs if r.get("Service")}


def write_snapshot(rs: list[dict]) -> None:
    out = ROOT / "data" / "lab" / "containers.json"
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        doc = {"at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
               "services": snapshot(rs, restart_counts([str(r.get("ID")) for r in rs if r.get("ID")]))}
        tmp = out.with_suffix(".tmp")
        tmp.write_text(json.dumps(doc, indent=1), encoding="utf-8")
        tmp.replace(out)
    except Exception as e:                                       # noqa: BLE001  the snapshot never stops the restart job
        log(f"snapshot failed: {e}")


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args(argv)
    for name, compose in PROJECTS.items():
        rs = rows(compose)
        if rs is None:
            print(f"{name}: docker unavailable (paused or stopped): nothing to do")
            continue
        write_snapshot(rs)
        for svc in crashed(rs):
            if a.dry_run:
                print(f"{name}: would start {svc}")
                continue
            p = run([*compose, "up", "-d", "--no-build", svc], timeout=300)
            line = f"{name}/{svc}: crashed, started again" if p.returncode == 0 else \
                f"{name}/{svc}: start failed: {(p.stderr or p.stdout).strip().splitlines()[-1:]}"
            print(line)
            log(line)
    return 0


def record_run(code: int, started: float) -> None:
    """This run's end and exit code in data/lab/cron/lab_watchdog.json, for results/VPS.md (src/tradelab/vpsinfo.py)."""
    try:
        import importlib.util
        spec = importlib.util.spec_from_file_location("tradelab_vpsinfo", ROOT / "src" / "tradelab" / "vpsinfo.py")
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        mod.record_run(ROOT / "data", "lab_watchdog", code, started)
    except Exception:                                            # noqa: BLE001  the record never fails the job
        pass


if __name__ == "__main__":
    t0 = time.time()
    rc = main()
    record_run(rc, t0)
    sys.exit(rc)
