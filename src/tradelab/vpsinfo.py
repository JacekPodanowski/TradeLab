"""One look at the VPS: `results/VPS.md` (CLAUDE.md → Managing the VPS; docs/VPS.md; T-108).

Written on the VPS by `scripts/lab_ops.py` (cron every 2 minutes, root, with Docker) when the file is older than
`REFRESH_MIN`, so every lab-sync publish (15 min) carries a fresh one: a routine sees the VPS's state without an ops
file and its ~15-minute wait. What it holds:

- every container: state, health, uptime, restarts, CPU %, memory against its limit (`docker compose ps`, `docker
  inspect`, `docker stats`)
- data/ against `LAB_DISK_GB` (the research worker's hourly measure in data/research/status.json) and the disk
- the checkout: commit, behind main (as of the last fetch), the last fetch and the last time HEAD moved, lock files
- the code each service runs: the workers' records in data/lab/code/ (the same ones results/LAB.md shows) and the
  Trader image's `tradelab.commit` label (scripts/trader_autodeploy.py)
- the cron jobs' last run and exit (data/lab/cron/<name>.json, written by each script: `record_run`)
- the Trader (lab-sync's data/lab/traders.json): mode, online, positions and orders counted, its bundle against the
  Lab's (`lab_bundle`, recorded by lab-sync's push); never an account number or a money amount
- research ON / asleep and its queue (data/research/status.json)
- per service the newest error line and its time, read from results/ERRORS.md (errorlog.py): never collected twice

The facts go at the end as one JSON block too: `tradelab doctor` (doctor.py) reads that, never the prose.

Standard library only: the host script loads this file by its path, without the package.
"""
from __future__ import annotations

import json
import re
import shutil
import subprocess
import time
from datetime import datetime, timezone
from pathlib import Path

UTC = timezone.utc
RESULT = "results/VPS.md"
REFRESH_MIN = 10                 # lab_ops runs every 2 minutes; lab-sync publishes every 15
LOCK_STALE_S = 300               # a git lock older than this belongs to a git command that died (gitsync.LOCK_STALE_S)
CRON = ("lab_ops", "lab_watchdog", "trader_autodeploy")
FACTS_START = "```json vps-facts"
ERR_HEAD_RE = re.compile(r"^## \d+\. (?P<svc>\S+) · (?P<count>\d+)× · first (?P<first>[\d: -]+) UTC · last (?P<last>[\d: -]+) UTC")


# ---------------- small helpers ----------------
def _json(p: Path) -> dict:
    try:
        d = json.loads(Path(p).read_text(encoding="utf-8"))
        return d if isinstance(d, dict) else {}
    except (OSError, ValueError):
        return {}


def _dt(text) -> datetime | None:
    t = re.sub(r"(\.\d{6})\d+", r"\1", str(text or "").strip().replace("Z", "+00:00"))
    try:
        d = datetime.fromisoformat(t)
    except ValueError:
        return None
    return d if d.tzinfo else d.replace(tzinfo=UTC)


def _iso(ts: float | None) -> str | None:
    return None if ts is None else datetime.fromtimestamp(ts, UTC).isoformat(timespec="seconds")


def _mib(text: str) -> float | None:
    """'120.5MiB' / '1.2GiB' / '512kB' (docker stats) in MiB."""
    m = re.match(r"\s*([\d.]+)\s*([KMGT]i?B|B)\s*$", str(text or ""), re.I)
    if not m:
        return None
    unit = m.group(2).upper().replace("I", "")
    return float(m.group(1)) * {"B": 1 / 2**20, "KB": 1 / 1024, "MB": 1, "GB": 1024, "TB": 2**20}[unit]


def _rows(out: str) -> list[dict]:
    """`--format json` output: one array, or one object a line (newer compose)."""
    out = (out or "").strip()
    if not out:
        return []
    try:
        if out.startswith("["):
            return [r for r in json.loads(out) if isinstance(r, dict)]
        return [json.loads(ln) for ln in out.splitlines() if ln.strip().startswith("{")]
    except ValueError:
        return []


def record_run(data: Path, name: str, code: int, started: float, now: float | None = None) -> None:
    """A cron script's last run (data/lab/cron/<name>.json): when it ended, its exit code, how long it took."""
    now = now or time.time()
    p = Path(data) / "lab" / "cron" / f"{name}.json"
    try:
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps({"at": _iso(now), "exit": int(code), "seconds": round(now - started, 1)}), encoding="utf-8")
    except OSError:
        pass


# ---------------- collecting ----------------
def containers(run, now: float) -> list[dict]:
    """[{service, state, health, uptime_s, restarts, cpu_pct, mem_mib, limit_mib, commit}] of the compose project."""
    code, out = run(["docker", "compose", "ps", "-a", "--format", "json"])
    ps = _rows(out) if code == 0 else []
    ids = [str(r.get("ID")) for r in ps if r.get("ID")]
    inspect: dict[str, dict] = {}
    stats: dict[str, dict] = {}
    if ids:
        code, out = run(["docker", "inspect", "--format", "{{json .}}", *ids])
        for r in _rows(out) if code == 0 else []:
            inspect[str(r.get("Id", ""))[:12]] = r
        code, out = run(["docker", "stats", "--no-stream", "--format", "{{json .}}", *ids])
        for r in _rows(out) if code == 0 else []:
            stats[str(r.get("ID", ""))[:12]] = r
    found = []
    for r in ps:
        cid = str(r.get("ID") or "")[:12]
        ins, st = inspect.get(cid, {}), stats.get(cid, {})
        state = ins.get("State") or {}
        started = _dt(state.get("StartedAt"))
        running = (r.get("State") or state.get("Status")) == "running"
        limit = int((ins.get("HostConfig") or {}).get("Memory") or 0)
        used = _mib(str(st.get("MemUsage", "")).split("/")[0]) if st else None
        try:
            cpu = float(str(st.get("CPUPerc", "")).rstrip("%")) if st else None
        except ValueError:
            cpu = None
        found.append({"service": r.get("Service") or str(r.get("Name", "?")),
                      "state": r.get("State") or state.get("Status"),
                      "health": (state.get("Health") or {}).get("Status") or r.get("Health") or None,
                      "exit_code": int(r.get("ExitCode") or state.get("ExitCode") or 0),
                      "uptime_s": round(now - started.timestamp()) if running and started else None,
                      "restarts": ins.get("RestartCount"),
                      "cpu_pct": cpu, "mem_mib": None if used is None else round(used, 1),
                      "limit_mib": round(limit / 2**20) if limit else None,
                      "commit": ((ins.get("Config") or {}).get("Labels") or {}).get("tradelab.commit") or None})
    return sorted(found, key=lambda c: c["service"])


def _git(root: Path, *args: str) -> str:
    try:
        p = subprocess.run(["git", "-c", "safe.directory=*", "-C", str(root), *args], capture_output=True, text=True,
                           encoding="utf-8", errors="replace", timeout=60)
    except (OSError, subprocess.TimeoutExpired):
        return ""
    return p.stdout.strip() if p.returncode == 0 else ""


def _mtime(p: Path) -> float | None:
    try:
        return p.stat().st_mtime
    except OSError:
        return None


def checkout(root: Path, now: float) -> dict:
    gitdir = Path(root) / ".git"
    behind = _git(root, "rev-list", "--count", "HEAD..origin/main")
    locks = []
    for p in sorted(gitdir.glob("*.lock")) + sorted(gitdir.glob("refs/**/*.lock")):
        if (m := _mtime(p)) is not None:
            locks.append({"file": str(p.relative_to(gitdir)).replace("\\", "/"), "age_s": round(now - m)})
    return {"branch": _git(root, "rev-parse", "--abbrev-ref", "HEAD") or None,
            "commit": _git(root, "rev-parse", "--short=7", "HEAD") or None,
            "code_commit": _git(root, "log", "-1", "--format=%h", "--abbrev=7", "--", "src", "pyproject.toml") or None,
            "behind": int(behind) if behind.isdigit() else None,
            "last_fetch": _iso(_mtime(gitdir / "FETCH_HEAD")),
            "head_moved": _iso(_mtime(gitdir / "logs" / "HEAD")),
            "changed": len([ln for ln in _git(root, "status", "--porcelain", "--untracked-files=no").splitlines() if ln.strip()]),
            "locks": locks, "stale_locks": [x["file"] for x in locks if x["age_s"] > LOCK_STALE_S]}


def code(data: Path, cons: list[dict]) -> dict:
    """{service: commit}: the workers' own records (codeversion.py; LAB.md shows the same) and the Trader image's label."""
    out = {}
    for p in sorted((Path(data) / "lab" / "code").glob("*.json")):
        out[p.stem] = _json(p).get("commit")
    for c in cons:
        if c["service"] == "trader" and c.get("commit"):
            out["trader"] = str(c["commit"])[:7]
    return out


def cron(data: Path) -> dict:
    return {name: _json(Path(data) / "lab" / "cron" / f"{name}.json") or None for name in CRON}


def disk(root: Path, data: Path) -> dict:
    res = (_json(Path(data) / "research" / "status.json").get("resources") or {}).get("disk") or {}
    out = {"data_gb": res.get("used_gb"), "data_limit_gb": res.get("limit_gb")}
    try:
        u = shutil.disk_usage(root)
        out.update(disk_used_gb=round(u.used / 2**30, 1), disk_total_gb=round(u.total / 2**30, 1))
    except OSError:
        pass
    return out


def _count(x) -> int:
    if isinstance(x, list):
        return len(x)
    return int(x) if str(x or 0).isdigit() else 0


def trader(data: Path) -> dict:
    """The active Trader as lab-sync last saw it: no account number, no money (as `trader_status`)."""
    st = _json(Path(data) / "lab" / "traders.json")
    role = st.get("active") or "primary"
    tr = (st.get("traders") or {}).get(role) or {}
    s = tr.get("status") or {}
    b = s.get("bundle") or {}
    return {"role": role, "online": tr.get("online"), "last_ok": tr.get("last_ok"), "mode": s.get("mode"),
            "positions": _count(s.get("positions")), "orders": _count(s.get("orders")),
            "broker_connected": (s.get("broker") or {}).get("connected"),
            "bundle_applied": str((b.get("applied") or {}).get("sha256") or "")[:12] or None,
            "bundle_pending": str(b.get("pending") or "")[:12] or None,
            "lab_bundle": str((st.get("lab_bundle") or {}).get("sha256") or "")[:12] or None}


def research(data: Path) -> dict:
    s = _json(Path(data) / "research" / "status.json")
    left = s.get("left") or {}
    return {"state": s.get("state"), "source": s.get("source"), "reason": s.get("reason"),
            "next_change": s.get("next_change"), "updated_at": s.get("updated_at"),
            "queue_tasks": left.get("tasks"), "queue_eta_h": round(float(left["eta_s"]) / 3600, 1) if left.get("eta_s") else None,
            "cores_in_use": s.get("cores_in_use")}


def errors(root: Path) -> dict:
    """{service: {last, count, line}}: the newest error group of each service in results/ERRORS.md (newest first)."""
    out: dict = {}
    try:
        lines = (Path(root) / "results" / "ERRORS.md").read_text(encoding="utf-8").splitlines()
    except OSError:
        return out
    for i, ln in enumerate(lines):
        m = ERR_HEAD_RE.match(ln)
        if not m or m.group("svc") in out:
            continue
        block = []
        for nxt in lines[i + 2:]:
            if nxt.startswith("```"):
                break
            block.append(nxt)
        line = next((b for b in reversed(block) if b.strip()), "")
        out[m.group("svc")] = {"last": m.group("last").strip(), "count": int(m.group("count")), "line": line.strip()[:200]}
    return out


def collect(root: Path, run=None, now: float | None = None) -> dict:
    root = Path(root)
    data = root / "data"
    now = now or time.time()
    if run is None:
        def run(cmd):
            try:
                p = subprocess.run(cmd, cwd=root, capture_output=True, text=True, encoding="utf-8", errors="replace",
                                   timeout=120)
            except (OSError, subprocess.TimeoutExpired):
                return 1, ""
            return p.returncode, p.stdout
    cons = containers(run, now)
    return {"at": _iso(now), "containers": cons, "disk": disk(root, data), "checkout": checkout(root, now),
            "code": code(data, cons), "cron": cron(data), "trader": trader(data), "research": research(data),
            "errors": errors(root)}


# ---------------- the file ----------------
def _dur(s) -> str:
    if s is None:
        return "-"
    s = int(s)
    return f"{s // 86400}d {s % 86400 // 3600}h" if s >= 86400 else f"{s // 3600}h {s % 3600 // 60}m" if s >= 3600 else f"{s // 60}m"


def _ago(iso, now: datetime) -> str:
    d = _dt(iso)
    if d is None:
        return "never"
    return f"{d:%m-%d %H:%M} UTC ({_dur((now - d).total_seconds())} ago)"


def render(f: dict) -> str:
    now = _dt(f["at"]) or datetime.now(UTC)
    lines = [f"# VPS · {now:%Y-%m-%d %H:%M} UTC",
             "One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ "
             "(src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: "
             "`tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).", "", "## Containers"]
    if not f["containers"]:
        lines.append("- none seen (Docker not reachable)")
    for c in f["containers"]:
        mem = "-" if c["mem_mib"] is None else f"{c['mem_mib']:.0f} MiB" + (
            f" of {c['limit_mib']} MiB ({100 * c['mem_mib'] / c['limit_mib']:.0f}%)" if c["limit_mib"] else " (no limit)")
        lines.append(f"- **{c['service']}** {c['state']}{' (' + c['health'] + ')' if c['health'] else ''}"
                     + (f" exit {c['exit_code']}" if c["state"] != "running" else "")
                     + f" · up {_dur(c['uptime_s'])} · restarts {c['restarts'] if c['restarts'] is not None else '?'}"
                     + " · CPU " + ("-" if c["cpu_pct"] is None else f"{c['cpu_pct']:.1f}%")
                     + f" · mem {mem}")
    d = f["disk"]
    lines += ["", "## Disk",
              ("- data/: not measured yet (research measures it hourly)" if d.get("data_gb") is None else
               f"- data/: {d['data_gb']} GB" + (f" of LAB_DISK_GB {d['data_limit_gb']}" if d.get("data_limit_gb")
                                                 else " (no LAB_DISK_GB limit)") + " (measured hourly by research)"),
              f"- disk: {d.get('disk_used_gb', '?')} of {d.get('disk_total_gb', '?')} GB used"]
    g = f["checkout"]
    lines += ["", "## Checkout",
              f"- {g['branch']} @ {g['commit']} (code {g['code_commit']}) · behind main {g['behind'] if g['behind'] is not None else '?'}"
              f" (as of the last fetch) · {g['changed']} changed tracked file(s)",
              f"- last fetch {_ago(g['last_fetch'], now)} · HEAD last moved {_ago(g['head_moved'], now)}",
              "- lock files: " + (", ".join(f"{x['file']} ({_dur(x['age_s'])} old)" for x in g["locks"]) or "none")
              + (f" · **STALE: {', '.join(g['stale_locks'])}**" if g["stale_locks"] else "")]
    lines += ["", "## Code each service runs",
              "- " + (" · ".join(f"{k} {v}" for k, v in sorted(f["code"].items())) or "no records")
              + f" · main's code {g['code_commit']}"]
    lines += ["", "## Cron"]
    for name, r in f["cron"].items():
        lines.append(f"- {name}: " + ("no record yet" if not r else f"last {_ago(r.get('at'), now)}, exit {r.get('exit')}, "
                                                                     f"{r.get('seconds')} s"))
    t = f["trader"]
    lines += ["", "## Trader",
              f"- {t['role']}: {t['mode'] or '?'} · {'online' if t['online'] else 'OFFLINE'} (lab-sync saw it {_ago(t['last_ok'], now)})"
              f" · broker {'connected' if t['broker_connected'] else 'not connected' if t['broker_connected'] is False else '?'}"
              f" · {t['positions']} position(s), {t['orders']} order(s)",
              f"- bundle: Trader {t['bundle_applied'] or '?'}" + (f" (pending {t['bundle_pending']})" if t["bundle_pending"] else "")
              + f" · Lab {t['lab_bundle'] or 'not recorded yet'}"
              + ("" if not (t["lab_bundle"] and t["bundle_applied"]) else
                 " · the same" if t["lab_bundle"] in (t["bundle_applied"], t["bundle_pending"]) else " · **DIFFERENT**")]
    r = f["research"]
    lines += ["", "## Research",
              f"- {(r['state'] or '?').upper()} ({r['source'] or '?'}{': ' + r['reason'] if r['reason'] else ''})"
              + (f" until {r['next_change'][:16].replace('T', ' ')}" if r["next_change"] else "")
              + f" · queue {r['queue_tasks'] if r['queue_tasks'] is not None else '?'} task(s)"
              + (f", about {r['queue_eta_h']} h" if r["queue_eta_h"] is not None else "")
              + f" · status {_ago(r['updated_at'], now)}"]
    lines += ["", "## Newest error per service (results/ERRORS.md)"]
    lines += [f"- {svc}: {e['last']} UTC ({e['count']}×): `{e['line'].replace('`', chr(39))}`" for svc, e in sorted(f["errors"].items())] \
        or ["- none in 24h"]
    lines += ["", FACTS_START, json.dumps(f, sort_keys=True, separators=(",", ":")), "```", ""]
    return "\n".join(lines)


def parse(text: str) -> dict | None:
    """The facts of a results/VPS.md (its JSON block), or None."""
    m = re.search(re.escape(FACTS_START) + r"\n(.*?)\n```", text or "", re.S)
    try:
        return json.loads(m.group(1)) if m else None
    except ValueError:
        return None


def stale(root: Path, now: float | None = None) -> bool:
    m = _mtime(Path(root) / RESULT)
    return m is None or (now or time.time()) - m > REFRESH_MIN * 60


def _masked(x, mask):
    """Every string in the facts through `mask` (before rendering: masking the JSON text could cut it apart)."""
    if isinstance(x, dict):
        return {k: _masked(v, mask) for k, v in x.items()}
    if isinstance(x, list):
        return [_masked(v, mask) for v in x]
    return mask(x) if isinstance(x, str) else x


def write(root: Path, run=None, mask=None, now: float | None = None, force: bool = False) -> bool:
    """Rewrite results/VPS.md when it is older than REFRESH_MIN (or `force`); `mask` hides secrets (errorlog.mask).
    Returns whether it did."""
    root = Path(root)
    if not force and not stale(root, now):
        return False
    facts = collect(root, run, now)
    text = render(_masked(facts, mask) if mask is not None else facts)
    p = root / RESULT
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, encoding="utf-8", newline="\n")
    return True
