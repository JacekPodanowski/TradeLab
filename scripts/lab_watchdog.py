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

Every run also writes data/lab/containers.json (each service's state, restart count and health): results/HEALTH.md
shows it (docs/VPS.md, phase 4: the cloud sees the VPS's containers without a Local agent). Then it looks for bad
code (T-109, src/tradelab/rollback.py): a Lab service crash-looping on new code puts the Lab on the known-good
commit until main is fixed (results/ROLLBACK.md); only on the VPS (LAB_MODE=vps).
"""
from __future__ import annotations

import argparse
import importlib.util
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
    return {cid: n for cid, (n, _) in inspect(ids).items()}


def inspect(ids: list[str]) -> dict[str, tuple[int, str]]:
    """{container id (12 chars): (RestartCount, health: healthy | unhealthy | starting | '')}; {} when it fails."""
    if not ids:
        return {}
    p = run(["docker", "inspect", "--format", "{{.Id}} {{.RestartCount}} {{if .State.Health}}{{.State.Health.Status}}{{end}}", *ids])
    out = {}
    for ln in p.stdout.splitlines() if p.returncode == 0 else []:
        cid, n, health = (ln.split(" ", 2) + ["", ""])[:3]
        if n.strip().isdigit():
            out[cid[:12]] = (int(n), health.strip())
    return out


def snapshot(rs: list[dict], counts: dict) -> dict:
    """{service: {state, status, exit_code, restarts, health}}: the containers as the cloud sees them in HEALTH.md.
    `counts`: {id: RestartCount} or {id: (RestartCount, health)}."""
    out = {}
    for r in rs:
        if r.get("Service"):
            c = counts.get(str(r.get("ID") or "")[:12])
            n, health = c if isinstance(c, tuple) else (c, "")
            out[r["Service"]] = {"state": r.get("State"), "status": r.get("Status"), "exit_code": int(r.get("ExitCode") or 0),
                                 "restarts": n, "health": health}
    return out


def write_snapshot(rs: list[dict]) -> dict:
    """Write data/lab/containers.json; returns its services ({} when it failed)."""
    out = ROOT / "data" / "lab" / "containers.json"
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        doc = {"at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
               "services": snapshot(rs, inspect([str(r.get("ID")) for r in rs if r.get("ID")]))}
        tmp = out.with_suffix(".tmp")
        tmp.write_text(json.dumps(doc, indent=1), encoding="utf-8")
        tmp.replace(out)
        return doc["services"]
    except Exception as e:                                       # noqa: BLE001  the snapshot never stops the restart job
        log(f"snapshot failed: {e}")
        return {}


def load(name: str, file: str):
    """A standard-library-only module of the package, by its path (the host has no package installed)."""
    spec = importlib.util.spec_from_file_location(name, ROOT / "src" / "tradelab" / file)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


def lab_mode() -> str:
    try:
        for line in (ROOT / ".env").read_text(encoding="utf-8").splitlines():
            if line.startswith("LAB_MODE="):
                return line.split("=", 1)[1].strip().strip("'\"").lower()
    except OSError:
        pass
    return ""


def rollback(services: dict, compose: list[str]) -> None:
    """The way back from bad code (src/tradelab/rollback.py): one sample, one decision, a line when it acts."""
    if lab_mode() != "vps" or not services:
        return
    try:
        rb = load("tradelab_rollback", "rollback.py")
        redact = load("tradelab_ops", "ops.py").redact

        def docker(cmd: list[str]) -> tuple[int, str]:
            p = run([*compose, *cmd[2:]] if cmd[:2] == ["docker", "compose"] else cmd, timeout=600)
            return p.returncode, (p.stdout or "") + (p.stderr or "")
        action, why = rb.Rollback(ROOT, docker, redact).tick(services)
        if action != "none":
            print(f"rollback: {action}: {why}")
            log(f"rollback: {action}: {why}")
    except Exception as e:                                       # noqa: BLE001  never stops the restart job
        log(f"rollback check failed: {type(e).__name__}: {e}")


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args(argv)
    for name, compose in PROJECTS.items():
        rs = rows(compose)
        if rs is None:
            print(f"{name}: docker unavailable (paused or stopped): nothing to do")
            continue
        services = write_snapshot(rs)
        if not a.dry_run:
            rollback(services, compose)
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
