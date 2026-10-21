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
    kind: broker_symbols                                      the symbol names the broker offers, asked of the Trader
                                                              (its /symbols; never a token or account)
    kind: spreads_on | spreads_off                            the spread logger's switch on the Trader (POST /quotes; no restart)
    kind: auth_status                                         does each outside login of the VPS work (never a value)
    kind: harvester_rerun topic: <id> (optional)              the failed harvester topics (or that one) run again, the free-limit wait ends
    kind: harvester_ping                                      a hello to the harvester's free model: does it answer pong?
    kind: rebuild         service: research                  `docker compose up -d --build` of a Lab service whose image
                                                              is out of date; once an hour each; never the Trader or db
    kind: deployed        commit: 1a2b3c4                    does every Lab service (and the Trader) run that commit or
                                                              newer; waits up to DEPLOY_WAIT_S for the Lab, else says
                                                              which service is behind and why
    note: free text for whoever reads the answer (optional)

Two runners share this module, each with its own state file so they never write the same one:
- `container` kinds (pytest, research_status, trader_status, du, research_sleep, research_wake, bundle, broker_symbols, spreads_on, spreads_off) run in the
  research service (research/worker.py), in a thread; `pytest` waits while research is asleep.
- `host` kinds (logs, compose_ps, stats, restart, git_status, env_keys, auth_status, harvester_ping, harvester_rerun, rebuild, deployed) need Docker, git or
  the host's .env, so `scripts/lab_ops.py` runs them from the VPS's cron (every minute).
A kind may hold its answer (`deployed` while a Lab service is still restarting on the new code): the file stays
pending and is looked at again by the next run, at most DEPLOY_WAIT_S from the first look.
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
import urllib.error
import urllib.request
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
             "env_keys": 30, "bundle": 300, "broker_symbols": 120, "spreads_on": 120, "spreads_off": 120, "auth_status": 180, "rebuild": 1800, "deployed": 120,
             "harvester_ping": 180, "harvester_rerun": 60}
WHERE = {"pytest": "container", "research_status": "container", "trader_status": "container", "du": "container",
         "research_sleep": "container", "research_wake": "container", "bundle": "container", "broker_symbols": "container",
         "spreads_on": "container", "spreads_off": "container",
         "logs": "host", "compose_ps": "host", "stats": "host", "restart": "host", "git_status": "host",
         "env_keys": "host", "auth_status": "host", "rebuild": "host", "deployed": "host", "harvester_ping": "host",
         "harvester_rerun": "host"}
# the keys each kind takes: required, optional (`note` is always optional)
KEYS = {"pytest": ({"path"}, set()), "logs": ({"service", "lines"}, set()), "restart": ({"service"}, set()),
        "research_sleep": ({"for", "reason"}, set()), "research_wake": (set(), {"reason"}),
        "rebuild": ({"service"}, set()), "deployed": ({"commit"}, set()), "harvester_rerun": (set(), {"topic"})}
HEAVY = {"pytest"}               # wait while research is asleep (Sleep / meditation stop the heavy work)
RESTARTABLE = ("analyzer", "autoheal", "db", "harvester", "lab-api", "lab-sync", "research", "trader")
RESTART_EVERY_S = 3600           # one restart of a service an hour at most
REBUILDABLE = ("research", "analyzer", "lab-sync", "lab-api", "harvester")   # never the trader, never db
REBUILD_EVERY_S = 3600
BUILD_INPUTS = ("Dockerfile", "pyproject.toml", "requirements.txt")           # an image is out of date when one changed after it was built
BUILD_TAIL = 30
LAB_SERVICES = ("lab-sync", "research", "analyzer", "lab-api")   # the services that run main's src/ (codeversion.py)
DEPLOY_WAIT_S = 900              # `deployed` holds its answer this long for a Lab service still restarting
COMMIT_RE = re.compile(r"^[0-9a-f]{4,40}$")
TRADER_FRESH_S = 300            # the Trader's status (data/lab/traders.json) older than this: can't see its positions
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
    if kind == "harvester_ping":
        return kind, ["docker", "compose", "exec", "-T", "harvester", "python", "-m", "tradelab.research.harvester", "ping"]
    if kind == "harvester_rerun":
        topic = spec.get("topic")
        if topic is not None and not re.fullmatch(r"[a-z0-9][a-z0-9-]{1,79}", topic):
            raise OpsError("topic must be a topic id (lower case letters, digits, dashes)")
        return kind, ["docker", "compose", "exec", "-T", "harvester", "python", "-m", "tradelab.research.harvester",
                      "rerun", *([topic] if topic else [])]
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
    if kind == "rebuild":
        service = spec["service"]
        if service == "trader":
            raise OpsError("the Trader is never rebuilt from an ops file: ask the owner (scripts/trader_autodeploy.py rebuilds it "
                           "when it is idle)")
        if service == "db":
            raise OpsError("db is never rebuilt from an ops file: ask the owner")
        ok = [x for x in REBUILDABLE if x in compose_services(root)]
        if service not in ok:
            raise OpsError(f"service must be one of {', '.join(ok)}")
        return kind, ["docker", "compose", "up", "-d", "--build", service]
    if kind == "deployed":
        if not COMMIT_RE.match(spec["commit"].lower()):
            raise OpsError("commit must be a commit hash (4-40 hex characters)")
        return kind, []
    if kind in ("research_wake", "git_status", "env_keys", "bundle", "auth_status", "broker_symbols", "spreads_on", "spreads_off"):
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


def broker_symbols(root: Path, data: Path, env=None) -> tuple[bool, str]:
    """The symbol names the broker offers, from the Trader's own /symbols (it holds the one broker login)."""
    from .sync.client import TraderError, TraderUnreachable
    from .sync.lab import Lab, SyncError
    lab = Lab(root, data, os.environ if env is None else env)
    try:
        client = lab.client("primary")
        names = client.symbols()
    except (SyncError, TraderError, TraderUnreachable) as e:
        return False, f"could not ask the Trader: {e}"
    names = sorted(str(n) for n in names or [])
    return bool(names), "\n".join([f"{len(names)} symbols offered by the broker", *names])


def spreads_switch(root: Path, data: Path, on: bool, env=None) -> tuple[bool, str]:
    """`tradelab spreads on|off` from the VPS: the Trader's quote switch, then what it reports back."""
    from .sync.client import TraderError, TraderUnreachable
    from .sync.lab import Lab, SyncError
    lab = Lab(root, data, os.environ if env is None else env)
    try:
        client = lab.client("primary")
        got = client._json("POST", "/quotes", {"on": on})
        snap = client._json("GET", "/quotes")
    except (SyncError, TraderError, TraderUnreachable) as e:
        return False, f"could not ask the Trader (an older build has no /quotes until its next idle deploy): {e}"
    state = "ON" if got.get("on") else "OFF"
    left = [f"quotes on the Trader: {state}" + (" (changed)" if got.get("changed") else " (already)")]
    if isinstance(snap, dict):
        left += [f"{k}: {str(v)[:200]}" for k, v in snap.items() if k != "quotes" and not isinstance(v, (dict, list))]
    return bool(got.get("on")) == on, "\n".join(left)


def _dt(text) -> datetime | None:
    """An ISO / RFC 3339 time (a Z, nanoseconds) as an aware datetime, or None; the host's python may be old."""
    t = re.sub(r"(\.\d{6})\d+", r"\1", str(text or "").strip().replace(" UTC", "+00:00").replace("Z", "+00:00"))
    if re.match(r"\d{4}-\d\d-\d\d \d", t):
        t = t.replace(" ", "T", 1)
    try:
        d = datetime.fromisoformat(t)
    except ValueError:
        return None
    return d if d.tzinfo else d.replace(tzinfo=UTC)


def _ago(d: datetime | None, now: datetime) -> str:
    if d is None:
        return "at an unknown time"
    s = (now - d).total_seconds()
    when = f"{round(s / 60)} min ago" if s < 7200 else f"{s / 3600:.0f} h ago" if s < 172800 else f"{s / 86400:.1f} days ago"
    return f"{d:%Y-%m-%d %H:%M} UTC ({when})"


def _until(d: datetime | None, now: datetime) -> str:
    return "on an unknown date" if d is None else f"{d:%Y-%m-%d} ({round((d - now).total_seconds() / 86400)} days from now)"


def _env_value(root: Path, key: str) -> str:
    """One key of .env / .env.vps (.env.vps wins), held in memory for the call: auth_status never prints it."""
    value = ""
    for name in (".env", ".env.vps"):
        try:
            for line in (Path(root) / name).read_text(encoding="utf-8", errors="replace").splitlines():
                k, sep, v = line.strip().removeprefix("export ").partition("=")
                if sep and k.strip() == key:
                    value = v.strip().strip("\"'")
        except OSError:
            continue
    return value


def _github_get(url: str, token: str, timeout: int = 20) -> tuple[int, dict, str]:
    req = urllib.request.Request(url, headers={"Authorization": f"Bearer {token}", "Accept": "application/vnd.github+json",
                                               "User-Agent": "tradelab-ops"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, {k.lower(): v for k, v in r.headers.items()}, r.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        return e.code, {k.lower(): v for k, v in e.headers.items()}, ""


LOGIN_FAIL_RE = re.compile(r"(?i)\b(401|403)\b|unauthori[sz]ed|not logged in|invalid (api key|credentials?|token)|login required|"
                           r"auth(entication|orization)? (failed|error)|api key (has )?expired")


def _login_broker(data: Path, now: datetime) -> tuple[str, str]:
    try:
        st = json.loads((Path(data) / "lab" / "traders.json").read_text(encoding="utf-8"))
        tr = st["traders"][st.get("active") or "primary"]
    except (OSError, ValueError, KeyError, TypeError):
        return "unknown", "the Trader's status (data/lab/traders.json) can't be read"
    seen = _dt(tr.get("last_ok"))
    conn = ((tr.get("status") or {}).get("broker") or {}).get("connected")
    expiry = ""
    for f in sorted((Path(data) / "brokers" / "ctrader").glob("tokens*.json")):
        try:
            at = json.loads(f.read_text(encoding="utf-8")).get("expires_at")
            if at:
                expiry = f"; it renews its access key itself, the current one runs out {_until(datetime.fromtimestamp(float(at), UTC), now)}"
        except (OSError, ValueError, TypeError):
            pass
    if not tr.get("online") or seen is None or (now - seen).total_seconds() > TRADER_FRESH_S:
        return "NOT working", f"the Trader is not reporting (last contact {_ago(seen, now)})"
    if conn is not True:
        return "NOT working", f"the Trader is up but its broker connection is down{expiry}"
    return "works", f"the Trader's broker connection is up (checked {_ago(seen, now)}){expiry}"


def _login_opencode(root: Path, data: Path, run, now: datetime) -> tuple[str, str]:
    if not _env_value(root, "OPENCODE_AUTH"):
        return "NOT working", "OPENCODE_AUTH is empty or missing in .env (the harvester has no login)"
    try:
        code, out = run(["docker", "compose", "logs", "--no-color", "--timestamps", "--tail", "300", "harvester"])
    except (OSError, subprocess.TimeoutExpired):
        code, out = 1, ""
    bad = [ln for ln in out.splitlines() if LOGIN_FAIL_RE.search(ln)] if code == 0 else []
    if bad:
        m = re.search(r"\d{4}-\d\d-\d\dT[\d:.]+Z", bad[-1])
        return "NOT working", f"{len(bad)} line(s) in the harvester's last 300 say the login failed (latest {_ago(_dt(m.group(0)) if m else None, now)})"
    try:
        hs = json.loads((Path(data) / "research" / "harvester_status.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        hs = {}
    if code != 0:
        return "unknown", "the harvester's log can't be read"
    done = sorted(d for d in (_dt(t.get("last")) for t in (hs.get("topics") or {}).values()
                              if isinstance(t, dict) and t.get("status") == "done") if d)
    limit = f"; the free limit is reached until {hs['limited_until']} (not a login problem)" if hs.get("limited_until") else ""
    if done:
        return "works", f"no login failure in the harvester's log; its last topic finished {_ago(done[-1], now)}{limit}"
    return "unknown", f"no login failure in the log, but no finished topic to show it works{limit}"


def _login_git(root: Path, now: datetime, fetch) -> tuple[str, str]:
    token = _env_value(root, "GIT_TOKEN")
    if not token:
        return "unknown", "no GIT_TOKEN in .env (pushes use the checkout's own credentials)"
    m = re.search(r"github\.com[:/]+([\w.-]+)/([\w.-]+?)(?:\.git)?/?$", _git(root, "remote", "get-url", "origin"))
    if not m:
        return "unknown", "origin is not a github.com address"
    try:
        status, headers, body = fetch(f"https://api.github.com/repos/{m.group(1)}/{m.group(2)}", token)
    except (OSError, urllib.error.URLError, subprocess.TimeoutExpired) as e:
        return "unknown", f"GitHub could not be reached ({type(e).__name__})"
    if status in (401, 403):
        return "NOT working", f"GitHub refuses the push key (HTTP {status}): it expired or lost its access"
    if status != 200:
        return "unknown", f"GitHub answered HTTP {status}"
    try:
        push = bool((json.loads(body).get("permissions") or {}).get("push"))
    except ValueError:
        push = False
    exp = _dt(headers.get("github-authentication-token-expiration"))
    last = _dt(_git(root, "log", "-1", "--format=%cI", "--author=tradelab-lab", "origin/main"))
    text = f"GitHub accepts it, push access {'yes' if push else 'NO'}, it runs out {_until(exp, now)}"
    return ("works" if push else "NOT working"), f"{text}; the Lab's last commit on main {_ago(last, now)}"


def _login_tailscale(run, now: datetime) -> tuple[str, str]:
    try:
        code, out = run(["tailscale", "status", "--json"])
        info = json.loads(out)
    except (OSError, ValueError, subprocess.TimeoutExpired):
        return "unknown", "tailscale can't be asked from here (not installed on this host, or no answer)"
    me = info.get("Self") or {}
    key = str(me.get("KeyExpiry") or "")
    exp = None if not key or key.startswith("0001") else _dt(key)
    text = f"state {info.get('BackendState')}, this machine {'online' if me.get('Online') else 'offline'}, its node key " + \
           (f"expires {_until(exp, now)}" if exp else "does not expire")
    return ("works" if info.get("BackendState") == "Running" and me.get("Online") is not False else "NOT working"), text


def auth_status(root: Path, data: Path, run, fetch=None, now: datetime | None = None) -> tuple[bool, str]:
    """Does each outside login of the VPS work: the result of using it, never a value, a length or a first character."""
    now = now or datetime.now(UTC)
    rows = [("the Trader's broker login (cTrader)", _login_broker(data, now)),
            ("OpenCode, for the harvester", _login_opencode(root, data, run, now)),
            ("the git push key (GIT_TOKEN)", _login_git(root, now, fetch or _github_get)),
            ("Tailscale", _login_tailscale(run, now))]
    return (all(state != "NOT working" for _, (state, _) in rows),
            "\n".join(f"- {name}: {state} - {detail}" for name, (state, detail) in rows))


def image_stale(root: Path, run, service: str) -> tuple[bool | None, str]:
    """(is the service's image older than the last change to its build inputs, why). None: can't tell."""
    code, out = run(["docker", "compose", "config", "--format", "json"])
    try:
        image = json.loads(out)["services"][service]["image"] if code == 0 else ""
    except (ValueError, KeyError, TypeError):
        image = ""
    if not image:
        return None, f"the image name of {service} can't be read from docker compose config"
    code, created = run(["docker", "image", "inspect", "-f", "{{.Created}}", image])
    built = _dt(created.strip()) if code == 0 else None
    if built is None:
        return True, f"image {image} does not exist here yet"
    inputs = ", ".join(BUILD_INPUTS)
    changed = _dt(_git(root, "log", "-1", "--format=%cI", "--", *BUILD_INPUTS))
    if changed is None:
        return False, f"image {image} was built {built:%Y-%m-%d %H:%M} UTC and {inputs} have no commit after it"
    if changed > built:
        return True, f"{inputs} changed {changed:%Y-%m-%d %H:%M} UTC, after image {image} was built {built:%Y-%m-%d %H:%M} UTC"
    return False, f"image {image} was built {built:%Y-%m-%d %H:%M} UTC, after the last change to {inputs} ({changed:%Y-%m-%d %H:%M} UTC)"


def rebuild(root: Path, data: Path, spec: dict, run, now: float | None = None) -> tuple[bool, str, str]:
    """(ok, status, output) of `rebuild`: the hourly limit, then only an out-of-date image, then the build."""
    now = now or time.time()
    service = spec["service"]
    p = Path(data) / "ops" / "rebuilds.json"
    try:
        last = json.loads(p.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        last = {}
    if now - float(last.get(service) or 0) < REBUILD_EVERY_S:
        return False, "refused", f"{service} was rebuilt {round((now - float(last[service])) / 60)} min ago: at most once an hour"
    stale, why = image_stale(root, run, service)
    if stale is None:
        return False, "refused", f"can't tell whether {service} needs a rebuild: {why}"
    if not stale:
        return False, "refused", f"nothing to rebuild: {why}"
    last[service] = now                                      # written before the build: an overlapping cron run can't start another
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(last), encoding="utf-8")
    code, out = run(["docker", "compose", "up", "-d", "--build", service])
    _, state = run(["docker", "compose", "ps", "-a", service])
    built = "\n".join(out.splitlines()[-BUILD_TAIL:])
    return code == 0, f"exit {code}", f"{why}\n\nthe build's last {BUILD_TAIL} lines:\n{built}\n\nthe service now:\n{state.strip()}"


def _is_ancestor(root: Path, older: str, newer: str) -> bool:
    """`older` is `newer` or one of its ancestors (both known to the checkout)."""
    if not older or not newer:
        return False
    p = subprocess.run(["git", "-c", "safe.directory=*", "-C", str(root), "merge-base", "--is-ancestor", older, newer],
                       capture_output=True, text=True, timeout=60)
    return p.returncode == 0


def _compose_rows(run) -> dict[str, str]:
    """{service: state} of `docker compose ps -a` (both of compose's JSON forms)."""
    code, out = run(["docker", "compose", "ps", "-a", "--format", "json"])
    text = out.strip() if code == 0 else ""
    try:
        rows = json.loads(text) if text.startswith("[") else [json.loads(ln) for ln in text.splitlines() if ln.strip().startswith("{")]
    except ValueError:
        rows = []
    return {r.get("Service"): r.get("State") for r in rows if isinstance(r, dict) and r.get("Service")}


def _autodeploy_hours(root: Path) -> tuple[int, ...]:
    """scripts/trader_autodeploy.py's HOURS_UTC, read from the file (one list, no copy here)."""
    try:
        m = re.search(r"^HOURS_UTC\s*=\s*\(([\d,\s]+)\)", (Path(root) / "scripts" / "trader_autodeploy.py").read_text(encoding="utf-8"), re.M)
        return tuple(int(h) for h in m.group(1).replace(" ", "").split(",") if h) if m else ()
    except OSError:
        return ()


def _next_slot(hours: tuple[int, ...], now: datetime) -> str:
    from datetime import timedelta
    for d in range(2):
        for h in sorted(hours):
            t = (now + timedelta(days=d)).replace(hour=h, minute=7, second=0, microsecond=0)
            if t > now:
                return f"{t:%H:%M} UTC"
    return "its next hourly slot"


def deployed(root: Path, data: Path, spec: dict, run, waited_s: float = 0, now: datetime | None = None) -> tuple[bool | None, str]:
    """(ok, text) of `deployed commit=<sha>`; ok None = hold the answer (a Lab service is still behind and less than
    DEPLOY_WAIT_S passed since the first look). A service runs the commit "or newer" when the last change to its code
    at that commit (src/ and pyproject.toml for the Lab; src/, config/, Dockerfile, pyproject.toml for the Trader)
    is in the commit it runs, so a docs-only commit counts as deployed everywhere."""
    now = now or datetime.now(UTC)
    root, data = Path(root), Path(data)
    _git(root, "fetch", "-q", "origin", "main")
    want = spec["commit"].lower()
    target = _git(root, "rev-parse", "--verify", "--quiet", f"{want}^{{commit}}")
    if not COMMIT_RE.match(target):
        if waited_s < DEPLOY_WAIT_S:
            return None, ""
        return False, f"commit {want} is unknown on the VPS (not pushed to main?)"
    if not _is_ancestor(root, target, "origin/main"):
        return False, f"commit {want} is not on main"
    lab_code = _git(root, "log", "-1", "--format=%H", target, "--", "src", "pyproject.toml")
    trader_code = _git(root, "log", "-1", "--format=%H", target, "--", "src", "config", "Dockerfile", "pyproject.toml")
    pulled = _is_ancestor(root, target, "HEAD")
    states = _compose_rows(run)
    try:
        pin = json.loads((data / "lab" / "rollback.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        pin = {}
    lines, behind, ok = [f"commit {target[:12]}: the Lab's code at it {lab_code[:7] or '-'}, the Trader's {trader_code[:7] or '-'}",
                         f"VPS checkout: {'has it' if pulled else 'has NOT pulled it yet (lab-sync pulls main every 5 min; `ops ask git_status` if it stays)'}"], [], True
    for svc in LAB_SERVICES:
        if svc not in states:
            continue
        try:
            rec = json.loads((data / "lab" / "code" / f"{svc}.json").read_text(encoding="utf-8"))
        except (OSError, ValueError):
            rec = {}
        runs = str(rec.get("commit") or "")
        if states[svc] != "running":
            why = f"not running ({states[svc]})"
            if states[svc] == "restarting":
                behind.append(svc)
        elif _is_ancestor(root, lab_code, runs):
            lines.append(f"- {svc}: runs {runs} since {rec.get('since')}: deployed")
            continue
        elif rec.get("pinned") or (pin.get("active") and pin.get("known_good", "")[:7] == runs[:7]):
            why = (f"runs the known-good code {runs} since main's {str(pin.get('bad') or '?')[:7]} crash-looped "
                   "(results/ROLLBACK.md); main's next code change is tried again")
        elif not runs:
            why = "has not recorded its code yet (data/lab/code/)"
            behind.append(svc)
        elif not pulled:
            why = f"runs {runs}; waits for the checkout's pull"
            behind.append(svc)
        elif _git(root, "diff", "--name-only", runs, lab_code, "--", "pyproject.toml"):
            why = f"runs {runs}; pyproject.toml changed since: it needs `ops ask rebuild service={svc}`"
        else:
            why = f"runs {runs} since {rec.get('since')}; it restarts on new code within a minute or two (after its current step)"
            behind.append(svc)
        ok = False
        lines.append(f"- {svc}: BEHIND: {why}")
    if "trader" in states:
        code, label = run(["docker", "inspect", "-f", '{{index .Config.Labels "tradelab.commit"}}', "tradelab-trader"])
        label = label.strip() if code == 0 and re.fullmatch(r"[0-9a-f]{7,40}", label.strip()) else ""
        if _is_ancestor(root, trader_code, label):
            lines.append(f"- trader: image of main {label[:7]}: deployed")
        else:
            try:
                last = (data / "trader_autodeploy.log").read_text(encoding="utf-8").strip().splitlines()[-1]
            except (OSError, IndexError):
                last = "no autodeploy log yet"
            ok = False
            lines.append(f"- trader: BEHIND: its image is of {label[:7] or 'an unlabelled build'}; scripts/trader_autodeploy.py "
                         f"rebuilds it when idle, next at {_next_slot(_autodeploy_hours(root), now)} (last: {last})")
    if behind and waited_s < DEPLOY_WAIT_S:
        return None, ""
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


def execute(root: Path, oid: str, text: str, waited_s: float = 0) -> dict:
    """Run one ops file: {ok, status, seconds, output, kind, spec}, or {hold: True} when the kind holds its answer
    (`waited_s`: since the first look at this content). Never raises."""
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
        if kind == "rebuild":
            ok, status, out = rebuild(root, data, spec, run)
            return done(ok, out, status)
        if kind == "auth_status":
            return done(*auth_status(root, data, run))
        if kind == "deployed":
            ok, out = deployed(root, data, spec, run, waited_s)
            return {"hold": True, "kind": kind, "spec": spec} if ok is None else done(ok, out, "ok" if ok else "behind")
        if kind == "git_status":
            return done(*git_status(root))
        if kind == "env_keys":
            return done(*env_keys(root))
        if kind in ("research_sleep", "research_wake"):
            return done(*research_pause(root, oid, spec, on=kind == "research_wake"))
        if kind == "bundle":
            return done(*bundle_check(root, data))
        if kind == "broker_symbols":
            return done(*broker_symbols(root, data))
        if kind in ("spreads_on", "spreads_off"):
            return done(*spreads_switch(root, data, kind == "spreads_on"))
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
        state = read_state(data, where)
        seen = state.get(oid, {}) if state.get(oid, {}).get("held_sha") == digest else {}
        first = seen.get("held_since") or datetime.now(UTC).isoformat(timespec="seconds")
        res = execute(root, oid, text, (datetime.now(UTC) - datetime.fromisoformat(first)).total_seconds())
        if res.get("hold"):                              # looked at again by the next run (the sha stays unanswered)
            state[oid] = {**state.get(oid, {}), "held_sha": digest, "held_since": first}
            write_state(data, where, state)
            continue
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
