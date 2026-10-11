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
    kind: stats                                               `docker stats --no-stream`: CPU / memory per container
    kind: restart         service: analyzer                  one Lab service, at most once an hour each; never the
                                                              Trader while it holds positions (or can't be seen)
    kind: research_sleep  for: 3h   reason: why              the VPS's own research pause (control/research.yaml)
    kind: research_wake   reason: why (optional)             ends that pause: research follows its schedule again
    kind: git_status                                          the VPS checkout: branch, ahead / behind, last pull, locks
    kind: env_keys                                            the names in the VPS's .env (never a value)
    kind: bundle                                              the Trader's loaded settings hash vs the Lab's
    note: free text for whoever reads the answer (optional)

Two runners share this module, each with its own state file so they never write the same one:
- `container` kinds (pytest, research_status, trader_status, du, research_sleep, research_wake, bundle) run in the
  research service (research/worker.py), in a thread; `pytest` waits while research is asleep.
- `host` kinds (logs, compose_ps, stats, restart, git_status, env_keys) need Docker, git or the host's .env, so
  `scripts/lab_ops.py` runs them from the VPS's cron.
Only the VPS (LAB_MODE=vps) runs ops files: the PC's Lab never writes results. `tradelab ops ask <kind> --wait`
(opsask.py) writes one, pushes it and prints its answer: the cloud routines' way to look after the VPS (CLAUDE.md →
Managing the VPS).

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
TIMEOUT_S = {"pytest": 1800, "research_status": 120, "trader_status": 120, "logs": 120, "du": 600, "compose_ps": 120,
             "stats": 120, "restart": 300, "research_sleep": 120, "research_wake": 120, "git_status": 120,
             "env_keys": 30, "bundle": 300}
WHERE = {"pytest": "container", "research_status": "container", "trader_status": "container", "du": "container",
         "research_sleep": "container", "research_wake": "container", "bundle": "container",
         "logs": "host", "compose_ps": "host", "stats": "host", "restart": "host", "git_status": "host",
         "env_keys": "host"}
# the keys each kind takes: required, optional (`note` is always optional)
KEYS = {"pytest": ({"path"}, set()), "logs": ({"service", "lines"}, set()), "restart": ({"service"}, set()),
        "research_sleep": ({"for", "reason"}, set()), "research_wake": (set(), {"reason"})}
HEAVY = {"pytest"}               # wait while research is asleep (Sleep / meditation stop the heavy work)
RESTARTABLE = ("analyzer", "autoheal", "db", "harvester", "lab-api", "lab-sync", "research", "trader")
RESTART_EVERY_S = 3600           # one restart of a service an hour at most
TRADER_FRESH_S = 300             # the Trader's status (data/lab/traders.json) older than this: can't see its positions
SLEEP_MAX_H = 24                 # research_sleep: 1 minute to 24 h
DURATION_RE = re.compile(r"^(\d{1,4})\s*(m|min|h)$")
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
    known = set().union(*(a | b for a, b in KEYS.values()))
    if extra := sorted(set(spec) - {"kind", "note"} - known):
        raise OpsError(f"unknown key {', '.join(extra)}")
    need, may = KEYS.get(kind, (set(), set()))
    given = set(spec) - {"kind", "note"}
    if not need <= given or given - need - may:
        takes = ", ".join(sorted(need) + [f"{k} (optional)" for k in sorted(may)])
        raise OpsError(f"{kind} takes {takes or 'no arguments'}")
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
    if kind == "stats":
        return kind, ["docker", "stats", "--no-stream", "--format",
                      "table {{.Name}}\t{{.CPUPerc}}\t{{.MemUsage}}\t{{.MemPerc}}\t{{.PIDs}}"]
    if kind == "restart":
        ok = [s for s in RESTARTABLE if s in compose_services(root)]
        if spec["service"] not in ok:
            raise OpsError(f"service must be one of {', '.join(ok)}")
        return kind, ["docker", "compose", "restart", spec["service"]]
    if kind == "research_sleep":
        sleep_seconds(spec["for"])
        if not spec["reason"].strip():
            raise OpsError("reason: say why the VPS's research sleeps")
        return kind, []
    if kind in ("research_wake", "git_status", "env_keys", "bundle"):
        return kind, []
    return kind, ["docker", "compose", "ps", "-a"]


def sleep_seconds(text: str) -> int:
    """`for:` of research_sleep: 30m, 90 min, 3h (1 minute to SLEEP_MAX_H hours)."""
    m = DURATION_RE.match(text.strip().lower())
    if not m:
        raise OpsError("for must be like 30m or 3h")
    secs = int(m.group(1)) * (3600 if m.group(2) == "h" else 60)
    if not 60 <= secs <= SLEEP_MAX_H * 3600:
        raise OpsError(f"for must be 1 minute to {SLEEP_MAX_H} h")
    return secs


# ---------------- kinds that are not one command ----------------
def _git(root: Path, *args: str) -> str:
    p = subprocess.run(["git", "-c", "safe.directory=*", "-C", str(root), *args], capture_output=True, text=True,
                       encoding="utf-8", errors="replace", timeout=60)
    return (p.stdout or p.stderr).strip()


def git_status(root: Path, now: float | None = None) -> tuple[bool, str]:
    """The VPS checkout: branch and ahead / behind origin (as of its last fetch), the last pull, the newest commits,
    local changes, and any git lock file with its age (CLAUDE.md: a stale lock blocks the Lab's commits)."""
    now = now or time.time()
    root = Path(root)
    gitdir = root / ".git"
    head = _git(root, "status", "-sb", "--untracked-files=no")
    lines = [head.splitlines()[0] if head else "?"]
    counts = _git(root, "rev-list", "--left-right", "--count", "HEAD...@{upstream}").split()
    if len(counts) == 2:
        lines.append(f"ahead {counts[0]}, behind {counts[1]} (as of the last fetch)")
    fh = gitdir / "FETCH_HEAD"
    if fh.exists():
        lines.append(f"last fetch / pull: {round((now - fh.stat().st_mtime) / 60)} min ago")
    lines += ["", "newest commits:", _git(root, "log", "-5", "--format=%h %ci %s")]
    changed = _git(root, "status", "--porcelain", "--untracked-files=no")
    lines += ["", "changed files (tracked):", changed or "(none)"]
    locks = [(p, now - p.stat().st_mtime) for p in sorted(gitdir.glob("*.lock")) + sorted(gitdir.glob("refs/**/*.lock"))]
    lines += ["", "lock files: " + (", ".join(f"{p.relative_to(gitdir)} ({age / 60:.0f} min old)" for p, age in locks)
                                   if locks else "none")]
    stale = [p for p, age in locks if age > 300]
    return not stale, "\n".join(lines)


def env_keys(root: Path) -> tuple[bool, str]:
    """The names in the VPS's .env and .env.vps, each `set` or `empty`: never a value."""
    out = []
    for name in (".env", ".env.vps"):
        p = Path(root) / name
        if not p.exists():
            out.append(f"{name}: missing")
            continue
        keys = []
        for line in p.read_text(encoding="utf-8", errors="replace").splitlines():
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            k, _, v = line.partition("=")
            k = k.strip().removeprefix("export ").strip()
            if re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", k):
                keys.append(f"{k} ({'set' if v.strip().strip(chr(34) + chr(39)) else 'empty'})")
        out.append(f"{name}: {len(keys)} keys")
        out += [f"  {k}" for k in sorted(keys)]
    return True, "\n".join(out)


def trader_guard(data: Path, now: float | None = None) -> str | None:
    """Why the Trader may not be restarted now (None: it may): it holds positions or orders, or its status
    (data/lab/traders.json, lab-sync's every minute) is too old to say."""
    now = now or time.time()
    try:
        st = json.loads((Path(data) / "lab" / "traders.json").read_text(encoding="utf-8"))
        tr = st["traders"][st.get("active") or "primary"]
    except (OSError, ValueError, KeyError, TypeError):
        return "the Trader's status (data/lab/traders.json) can't be read: its positions are unknown"
    try:
        age = now - datetime.fromisoformat(str(tr.get("last_ok"))).timestamp()
    except (TypeError, ValueError):
        age = None
    if not tr.get("online") or age is None or age > TRADER_FRESH_S:
        return "the Trader's status is not fresh (offline or lab-sync not reporting): its positions are unknown"
    s = tr.get("status") or {}
    pos, orders = s.get("positions"), s.get("orders")
    n = len(pos) if isinstance(pos, list) else int(pos or 0) if str(pos or 0).isdigit() else 1
    k = len(orders) if isinstance(orders, list) else int(orders or 0) if str(orders or 0).isdigit() else 1
    if n or k:
        return f"the Trader holds {n} position(s) and {k} order(s): restart it only when it is flat"
    return None


def restart(root: Path, data: Path, spec: dict, run, now: float | None = None) -> tuple[bool, str, str]:
    """(ok, status, output) of `restart`: the hourly limit, the Trader guard, then `docker compose restart`."""
    now = now or time.time()
    service = spec["service"]
    p = Path(data) / "ops" / "restarts.json"
    try:
        last = json.loads(p.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        last = {}
    if now - float(last.get(service) or 0) < RESTART_EVERY_S:
        ago = round((now - float(last[service])) / 60)
        return False, "refused", f"{service} was restarted {ago} min ago: at most once an hour"
    if service == "trader" and (why := trader_guard(data, now)):
        return False, "refused", why
    code, out = run(["docker", "compose", "restart", service])
    if code == 0:
        last[service] = now
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps(last), encoding="utf-8")
    return code == 0, f"exit {code}", out or f"restarted {service}"


def research_pause(root: Path, oid: str, spec: dict, on: bool) -> tuple[bool, str]:
    """research_sleep / research_wake: the VPS's own pause in control/research.yaml, committed with the reason."""
    from datetime import timedelta
    from .research import config as rc                     # the container runner has the package
    cfg = rc.load(root)
    reason = (spec.get("reason") or "").strip()[:120]
    if on:
        cfg = rc.clear_override(cfg)
        msg = f"follow the schedule again (ops {oid}{': ' + reason if reason else ''})"
    else:
        until = datetime.now(UTC) + timedelta(seconds=sleep_seconds(spec["for"]))
        cfg = rc.set_override(cfg, "off", until)
        msg = f"pause from the cloud until {until:%Y-%m-%d %H:%M} UTC (ops {oid}: {reason})"
    commit = rc.save(root, cfg, msg)
    return True, f"{msg}; commit {commit or '(not committed)'}; override now: {cfg.get('override')}"


def bundle_check(root: Path, data: Path) -> tuple[bool, str]:
    """The Lab's bundle (what lab-sync would push) against the one the Trader runs and the one waiting on it."""
    from .sync.lab import Lab                              # the container runner has the package
    lab = Lab(root, data, os.environ)
    mine = lab.bundle()["sha256"]
    st = lab.summary()
    lines, ok = [f"Lab's bundle: {mine[:12]}"], True
    for role, tr in (st.get("traders") or {}).items():
        b = (tr.get("status") or {}).get("bundle") or {}
        applied, pending = (b.get("applied") or {}).get("sha256"), b.get("pending")
        same = mine in (applied, pending)
        ok &= same or role != st.get("active")
        lines.append(f"{role}{' (active)' if role == st.get('active') else ''}: applied {str(applied)[:12]}"
                     f"{' at ' + str((b.get('applied') or {}).get('applied_at')) if applied else ''}, pending "
                     f"{str(pending)[:12] if pending else 'none'}, status at {tr.get('last_ok')} → "
                     + ("the same" if same else "DIFFERENT: lab-sync pushes it within minutes, or `tradelab trader push`"))
    return ok, "\n".join(lines)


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
# CLAUDE.md, Never: no account numbers or money amounts in anything that leaves the repo (the answers are published)
MONEY_RE = re.compile(r"(?i)\b(account|login|equity|balance|free margin|margin|profit|pnl)(\s*[=:]?\s*)-?\d[\d,.]*")


def redact(text: str) -> str:
    return MONEY_RE.sub(r"\1\2<hidden>", SECRET_RE.sub(r"\1<hidden>", text))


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

        def run(cmd: list[str]) -> tuple[int, str]:
            p = subprocess.run(cmd, cwd=root, capture_output=True, text=True, encoding="utf-8", errors="replace",
                               timeout=TIMEOUT_S[kind], env=env)
            return p.returncode, (p.stdout or "") + (("\n" + p.stderr) if p.stderr.strip() else "")

        def done(ok: bool, out: str, status: str | None = None) -> dict:
            return {"ok": ok, "status": status or ("ok" if ok else "problem found"), "kind": kind, "spec": spec,
                    "seconds": round(time.time() - t0), "output": out}

        data = Path(root) / "data"
        if kind == "restart":
            ok, status, out = restart(root, data, spec, run)
            return done(ok, out, status)
        if kind == "git_status":
            return done(*git_status(root))
        if kind == "env_keys":
            return done(*env_keys(root))
        if kind in ("research_sleep", "research_wake"):
            return done(*research_pause(root, oid, spec, on=kind == "research_wake"))
        if kind == "bundle":
            return done(*bundle_check(root, data))
        code, out = run(cmd)
        return done(code == 0, out, f"exit {code}")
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
