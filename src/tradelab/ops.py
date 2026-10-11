"""Checks on the VPS Lab, asked from the cloud (docs/VPS.md, phase 4; IDEAS.md I-022).

A cloud agent writes `control/ops/<id>.yaml` to `main`: a flat file of `key: value` lines naming one **allowlisted**
kind and its arguments. The VPS Lab runs it once per file content (edit the file to run it again) and publishes
`results/ops/<id>.md`, the way research jobs do. Never arbitrary shell: every command below is a fixed argument
list built from validated values, run without a shell.

    kind: pytest          path: tests/unit/test_gitsync.py   (a file, folder or file::test under tests/)
    kind: research_status                                     `tradelab research status`
    kind: trader_status                                       `tradelab trader status`
    kind: logs            service: research   lines: 50      the last N lines (max 500) of a compose service
    kind: du                                                  `du -sh data/*`
    kind: compose_ps                                          `docker compose ps -a`
    note: free text for whoever reads the answer (optional)

Two runners share this module, each with its own state file so they never write the same one:
- `container` kinds (pytest, research_status, trader_status, du) run in the research service
  (research/worker.py), in a thread; `pytest` waits while research is asleep.
- `host` kinds (logs, compose_ps) need Docker, so `scripts/lab_ops.py` runs them from the VPS's cron.
Only the VPS (LAB_MODE=vps) runs ops files: the PC's Lab never writes results.

Standard library only: the host script loads this file by its path, without the package.
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

UTC = timezone.utc
OPS_DIR = "control/ops"
RESULTS_DIR = "results/ops"
MAX_LINES = 300                  # of an answer: its tail is kept (the end of a pytest run, the newest log lines)
MAX_BYTES = 40_000
MAX_LOG_LINES = 500
TIMEOUT_S = {"pytest": 1800, "research_status": 120, "trader_status": 120, "logs": 120, "du": 600, "compose_ps": 120}
WHERE = {"pytest": "container", "research_status": "container", "trader_status": "container", "du": "container",
         "logs": "host", "compose_ps": "host"}
HEAVY = {"pytest"}               # wait while research is asleep (Sleep / meditation stop the heavy work)
ID_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9_.-]{0,80}$")
PATH_RE = re.compile(r"^tests/[A-Za-z0-9_./-]*(::[A-Za-z0-9_\[\]. -]+)?$")
SERVICE_RE = re.compile(r"^  ([a-z0-9][a-z0-9-]*):\s*(#.*)?$")
SECRET_RE = re.compile(r"(?i)((?:token|secret|password|passwd|api[_-]?key|auth)[A-Za-z0-9_]*\s*[=:]\s*(?:bearer\s+)?)\S+")


class OpsError(ValueError):
    """An ops file the Lab refuses (the answer says why)."""


# ---------------- reading the files ----------------
def parse(text: str) -> dict[str, str]:
    """Flat `key: value` lines (a `#` line is a comment); anything else is refused, so a file can't smuggle more."""
    spec: dict[str, str] = {}
    for n, raw in enumerate(text.splitlines(), 1):
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        key, sep, value = line.partition(":")
        key, value = key.strip(), value.strip()
        if not sep or not re.fullmatch(r"[a-z_]+", key):
            raise OpsError(f"line {n}: expected `key: value`")
        if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
            value = value[1:-1]
        if key in spec:
            raise OpsError(f"line {n}: {key} given twice")
        spec[key] = value
    return spec


def compose_services(root: Path) -> list[str]:
    out, inside = [], False
    try:
        lines = (Path(root) / "docker-compose.yml").read_text(encoding="utf-8").splitlines()
    except OSError:
        return out
    for line in lines:
        if line.startswith("services:"):
            inside = True
        elif inside and line and not line[0].isspace() and not line.startswith("#"):
            break
        elif inside and (m := SERVICE_RE.match(line)):
            out.append(m.group(1))
    return out


def validate(spec: dict[str, str], root: Path) -> tuple[str, list[str]]:
    """(kind, the command) for a spec, or an OpsError. The command is an argument list, never a shell line."""
    kind = spec.get("kind", "")
    if kind not in WHERE:
        raise OpsError(f"kind must be one of {', '.join(sorted(WHERE))}")
    if extra := sorted(set(spec) - {"kind", "note", "path", "service", "lines"}):
        raise OpsError(f"unknown key {', '.join(extra)}")
    need = {"pytest": {"path"}, "logs": {"service", "lines"}}.get(kind, set())
    given = set(spec) - {"kind", "note"}
    if given != need:
        raise OpsError(f"{kind} takes {', '.join(sorted(need)) or 'no arguments'}")
    if kind == "pytest":
        path = spec["path"]
        if not PATH_RE.match(path) or ".." in path or "//" in path:
            raise OpsError("path must be a file, folder or file::test under tests/")
        if not (Path(root) / path.split("::")[0]).exists():
            raise OpsError(f"{path.split('::')[0]} does not exist")
        return kind, [sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", path]
    if kind == "research_status":
        return kind, [sys.executable, "-m", "tradelab.cli", "research", "status"]
    if kind == "trader_status":
        return kind, [sys.executable, "-m", "tradelab.cli", "trader", "status"]
    if kind == "du":
        return kind, ["du", "-sh", *sorted(f"data/{p.name}" for p in (Path(root) / "data").glob("*"))] \
            if (Path(root) / "data").is_dir() else ["du", "-sh", "data"]
    if kind == "logs":
        if spec["service"] not in compose_services(root):
            raise OpsError(f"service must be one of {', '.join(compose_services(root))}")
        if not spec["lines"].isdigit() or not 1 <= int(spec["lines"]) <= MAX_LOG_LINES:
            raise OpsError(f"lines must be 1-{MAX_LOG_LINES}")
        return kind, ["docker", "compose", "logs", "--no-color", "--tail", spec["lines"], spec["service"]]
    return kind, ["docker", "compose", "ps", "-a"]


# ---------------- state: one file per runner ----------------
def state_path(data: Path, where: str) -> Path:
    return Path(data) / "ops" / f"state-{where}.json"


def read_state(data: Path, where: str) -> dict:
    try:
        return json.loads(state_path(data, where).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}


def write_state(data: Path, where: str, state: dict) -> None:
    p = state_path(data, where)
    p.parent.mkdir(parents=True, exist_ok=True)
    tmp = p.with_suffix(f".{os.getpid()}.tmp")
    tmp.write_text(json.dumps(state, indent=1, sort_keys=True), encoding="utf-8")
    os.replace(tmp, p)


def files(root: Path) -> list[tuple[str, str]]:
    """[(id, text)] of control/ops/*.yaml, oldest name first."""
    d = Path(root) / OPS_DIR
    out = []
    for p in sorted(d.glob("*.yaml")) if d.is_dir() else []:
        try:
            out.append((p.stem, p.read_text(encoding="utf-8")))
        except OSError:
            continue
    return out


def sha(text: str) -> str:
    return hashlib.sha1(text.replace("\r\n", "\n").encode()).hexdigest()[:12]


def kind_of(text: str) -> str | None:
    try:
        return parse(text).get("kind")
    except OpsError:
        return None


def pending(root: Path, data: Path, where: str) -> list[tuple[str, str, str]]:
    """[(id, text, sha)] not yet run with this content, for the runner `where` (a file that can't be read as an
    ops file at all is the container runner's, which answers it with a refusal)."""
    state = read_state(data, where)
    out = []
    for oid, text in files(root):
        kind = kind_of(text)
        mine = WHERE.get(kind, "container")
        if mine == where and state.get(oid, {}).get("sha") != sha(text):
            out.append((oid, text, sha(text)))
    return out


# ---------------- running one ----------------
def redact(text: str) -> str:
    return SECRET_RE.sub(r"\1<hidden>", text)


def tail(text: str) -> tuple[str, bool]:
    lines = text.splitlines()
    cut = len(lines) > MAX_LINES
    text = "\n".join(lines[-MAX_LINES:])
    if len(text) > MAX_BYTES:
        text, cut = text[-MAX_BYTES:], True
    return text, cut


def execute(root: Path, oid: str, text: str) -> dict:
    """Run one ops file: {ok, status, seconds, output, kind, spec}. Never raises."""
    t0 = time.time()
    spec: dict = {}
    try:
        if not ID_RE.match(oid):
            raise OpsError("the file name may hold letters, digits, _ . - only")
        spec = parse(text)
        kind, cmd = validate(spec, root)
        env = {**os.environ, "PYTHONIOENCODING": "utf-8"}
        p = subprocess.run(cmd, cwd=root, capture_output=True, text=True, encoding="utf-8", errors="replace",
                           timeout=TIMEOUT_S[kind], env=env)
        out = (p.stdout or "") + (("\n" + p.stderr) if p.stderr.strip() else "")
        return {"ok": p.returncode == 0, "status": f"exit {p.returncode}", "kind": kind, "spec": spec,
                "seconds": round(time.time() - t0), "output": out}
    except OpsError as e:
        return {"ok": False, "status": "refused", "kind": spec.get("kind"), "spec": spec, "seconds": 0, "output": str(e)}
    except subprocess.TimeoutExpired:
        return {"ok": False, "status": "timed out", "kind": spec.get("kind"), "spec": spec,
                "seconds": round(time.time() - t0), "output": f"stopped after {TIMEOUT_S.get(spec.get('kind'))} s"}
    except OSError as e:                                  # docker or du missing in this place
        return {"ok": False, "status": "could not start", "kind": spec.get("kind"), "spec": spec,
                "seconds": round(time.time() - t0), "output": f"{type(e).__name__}: {e}"}


def write_result(root: Path, oid: str, digest: str, res: dict, now: datetime | None = None) -> Path:
    now = now or datetime.now(UTC)
    body, cut = tail(redact(res["output"]))
    spec = res["spec"]
    args = " ".join(f"{k}={v}" for k, v in spec.items() if k not in ("kind", "note"))
    lines = [f"# ops {oid}: {res.get('kind') or '?'}{' ' + args if args else ''}",
             f"{'OK' if res['ok'] else 'FAILED'} ({res['status']}) | ran {now:%Y-%m-%d %H:%M} UTC on the VPS | {res['seconds']} s"
             f" | control/ops/{oid}.yaml @ {digest}"]
    if spec.get("note"):
        lines.append(f"note: {spec['note']}")
    lines += ["", f"```text{' (the last lines)' if cut else ''}", body.rstrip() or "(no output)", "```", ""]
    p = Path(root) / RESULTS_DIR / f"{oid}.md"
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text("\n".join(lines), encoding="utf-8", newline="\n")
    return p


def run_pending(root: Path, data: Path, where: str, asleep: bool = False, limit: int = 1) -> list[str]:
    """Run up to `limit` waiting ops files of this runner and publish their answers. Returns the ids done."""
    done = []
    for oid, text, digest in pending(root, data, where):
        if len(done) >= limit:
            break
        if asleep and kind_of(text) in HEAVY:
            continue
        res = execute(root, oid, text)
        write_result(root, oid, digest, res)
        state = read_state(data, where)
        state[oid] = {"sha": digest, "ok": res["ok"], "finished_at": datetime.now(UTC).isoformat(timespec="seconds")}
        write_state(data, where, {k: v for k, v in state.items() if (Path(root) / OPS_DIR / f"{k}.yaml").exists()})
        done.append(oid)
    return done


def enabled(env=None) -> bool:
    """Only the VPS runs ops files (the PC's Lab never writes results)."""
    env = os.environ if env is None else env
    return (env.get("LAB_MODE") or "").strip().lower() == "vps"
