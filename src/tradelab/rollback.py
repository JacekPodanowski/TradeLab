"""A way back from bad code (T-109; docs/VPS.md → A way back from bad code).

The Lab's services run main's code: lab-sync pulls it and they restart on it (codeversion.py). When new code makes a
Lab service crash-loop (CRASHES restarts or error exits within WINDOW_S on the same code) or fail its healthcheck
twice in a row, the VPS's watchdog (scripts/lab_watchdog.py, cron every 5 minutes, outside the containers, so a
broken lab-sync can't stop it) puts every Lab service on the **known-good** code until main is fixed:

- known good: the last code commit (the last change to src/ or pyproject.toml) that every Lab service ran for
  STABLE_S without a crash: data/lab/rollback.json `known_good`, kept by the watchdog.
- rollback: that commit's src/ is unpacked into data/lab/pin/<sha>/src (`git archive`, not the checkout: git history
  and main are never touched), data/lab/pin/active names it, and the Lab services are recreated: their entrypoint
  (docker-compose.yml `x-pinned`) puts the pinned src/ first on PYTHONPATH and sets TRADELAB_CODE_PIN, so they run it.
  results/ROLLBACK.md says the bad commit, the service and its last log lines. lab-sync keeps pulling main.
- retry: once main's code moves past the bad commit, the pin is removed and the services restart on main; a new
  crash loop rolls back again. Crashing on the known-good code too means it is not the code: the pin is removed
  and that bad commit is not rolled back again.
Never the Trader (its image and bundle have their own checks) and never db. No known-good commit yet: nothing to
roll back to, so nothing happens. Standard library only: the host's watchdog loads this file by its path.
"""
from __future__ import annotations

import io
import json
import os
import shutil
import subprocess
import tarfile
from datetime import datetime, timezone
from pathlib import Path

UTC = timezone.utc
LAB = ("lab-sync", "research", "analyzer", "lab-api")    # the services that run main's src/ (not trader, db, harvester)
WINDOW_S = 600                   # a crash loop: CRASHES restarts / error exits within this, on the same code
CRASHES = 3
STABLE_S = 900                   # every Lab service this long on a code without a crash: it becomes the known good
KEEP_S = 3600                    # samples kept
STOPPED_BY_HAND = (0, 137, 143)
STATE, SAMPLES, PIN = "lab/rollback.json", "lab/rollback_samples.json", "lab/pin"
REPORT = "results/ROLLBACK.md"


def _read(p: Path, default):
    try:
        return json.loads(Path(p).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return default


def _write(p: Path, obj) -> None:
    p = Path(p)
    p.parent.mkdir(parents=True, exist_ok=True)
    tmp = p.with_suffix(f".{os.getpid()}.tmp")
    tmp.write_text(json.dumps(obj, indent=1), encoding="utf-8")
    os.replace(tmp, p)


def _git(root: Path, *args: str, binary: bool = False):
    p = subprocess.run(["git", "-c", "safe.directory=*", "-C", str(root), *args], capture_output=True, timeout=120)
    return p.stdout if binary else p.stdout.decode("utf-8", "replace").strip()


def code_commit(root: Path) -> str:
    """The last commit that changed src/ or pyproject.toml (codeversion.code_commit, in full)."""
    return _git(root, "log", "-1", "--format=%H", "--", "src", "pyproject.toml")


def _ts(text: str) -> float:
    return datetime.fromisoformat(text).timestamp()


def _run_of(samples: list[dict], code: str, pinned: bool) -> list[dict]:
    """The newest samples taken in a row on this code and pin state (a code change starts a new run)."""
    out = []
    for s in reversed(samples):
        if s.get("code") != code or bool(s.get("pinned")) != pinned:
            break
        out.append(s)
    return out[::-1]


def crashes(run: list[dict], svc: str, now: float) -> int:
    """Restarts plus error exits of `svc` within WINDOW_S of the run (restarts are counted from its first sample)."""
    recent = [s for s in run if now - _ts(s["at"]) <= WINDOW_S + 60]
    seen = [s["services"][svc] for s in recent if svc in s.get("services", {})]
    if not seen:
        return 0
    counts = [x.get("restarts") for x in seen if isinstance(x.get("restarts"), int)]
    restarts = counts[-1] - counts[0] if len(counts) > 1 else 0
    exits = sum(1 for x in seen if x.get("state") == "exited" and int(x.get("exit_code") or 0) not in STOPPED_BY_HAND)
    return max(restarts, 0) + exits


def unhealthy(run: list[dict], svc: str) -> bool:
    last = [s["services"].get(svc, {}).get("health") for s in run[-2:]]
    return len(last) == 2 and all(h == "unhealthy" for h in last)


def problems(run: list[dict], now: float) -> list[str]:
    out = []
    for svc in LAB:
        n = crashes(run, svc, now)
        if n >= CRASHES:
            out.append(f"{svc}: {n} restarts or error exits in {WINDOW_S // 60} min")
        elif unhealthy(run, svc):
            out.append(f"{svc}: its healthcheck failed twice in a row")
    return out


def decide(state: dict, samples: list[dict], code: str, recorded: dict[str, str], now: float) -> tuple[str, str]:
    """("none" | "good" | "rollback" | "retry" | "not_code", why). `recorded`: {service: the commit it says it runs}."""
    if not samples or not code:
        return "none", "no sample yet"
    pinned = bool(state.get("active"))
    run = _run_of(samples, code, pinned)
    found = problems(run, now)
    if pinned:
        if code != state.get("bad"):
            return "retry", f"main's code moved to {code[:7]} past the bad {str(state.get('bad'))[:7]}"
        if found:
            return "not_code", "; ".join(found) + " on the known-good code too"
        return "none", "pinned until main's code changes"
    if found:
        if not state.get("known_good"):
            return "none", "; ".join(found) + " (no known-good commit to go back to)"
        if code == state.get("known_good") or code == state.get("cleared"):
            return "none", "; ".join(found) + " (not new code)"
        return "rollback", "; ".join(found)
    if code == state.get("known_good"):
        return "none", "on the known-good code"
    running = [s for s in LAB if s in samples[-1].get("services", {})]
    if not running or any(samples[-1]["services"][s].get("state") != "running" for s in running):
        return "none", "not every Lab service runs"
    if any(not str(recorded.get(s) or "") or not code.startswith(str(recorded[s])) for s in running):
        return "none", "a Lab service still runs older code"
    if now - _ts(run[0]["at"]) < STABLE_S:
        return "none", "not stable long enough yet"
    return "good", f"every Lab service ran {code[:7]} for {STABLE_S // 60}+ min without a crash"


class Rollback:
    """The watchdog's side: record a sample, decide, act. `run(cmd) -> (code, text)` runs docker; `redact` masks
    secrets in the log lines written to results/ROLLBACK.md."""

    def __init__(self, root: Path, run, redact=lambda t: t, now: float | None = None):
        self.root, self.data, self.run, self.redact = Path(root), Path(root) / "data", run, redact
        self.now = now if now is not None else datetime.now(UTC).timestamp()

    def _iso(self) -> str:
        return datetime.fromtimestamp(self.now, UTC).isoformat(timespec="seconds")

    def recorded(self) -> dict[str, str]:
        return {s: str(_read(self.data / "lab" / "code" / f"{s}.json", {}).get("commit") or "") for s in LAB}

    def tick(self, services: dict) -> tuple[str, str]:
        """One watchdog run: `services` is lab_watchdog's snapshot ({service: {state, exit_code, restarts, health}})."""
        state = _read(self.data / STATE, {})
        code = code_commit(self.root)
        samples = [s for s in _read(self.data / SAMPLES, []) if self.now - _ts(s["at"]) <= KEEP_S]
        samples.append({"at": self._iso(), "code": code, "pinned": bool(state.get("active")),
                        "services": {k: v for k, v in services.items() if k in LAB}})
        action, why = decide(state, samples, code, self.recorded(), self.now)
        if action == "good":
            state.update(known_good=code, known_good_at=self._iso())
        elif action == "rollback":
            self.pin(state, code, why)
            samples = []
        elif action in ("retry", "not_code"):
            self.unpin(state, code, why, action)
            samples = []
        _write(self.data / SAMPLES, samples)
        if action != "none":
            _write(self.data / STATE, state)
        return action, why

    def _recreate(self) -> str:
        running = [s for s in LAB if s in (self.run(["docker", "compose", "ps", "--services"])[1] or "").split()]
        if not running:
            return "no Lab service running"
        code, out = self.run(["docker", "compose", "up", "-d", "--no-build", "--no-deps", "--force-recreate", *running])
        return f"recreated {', '.join(running)} (exit {code})"

    def pin(self, state: dict, bad: str, why: str) -> None:
        good = state["known_good"]
        base = self.data / PIN
        dst = base / good
        if not (dst / "src").is_dir():
            tar = _git(self.root, "archive", "--format=tar", good, "src", binary=True)
            with tarfile.open(fileobj=io.BytesIO(tar)) as tf:
                try:
                    tf.extractall(dst, filter="data")
                except TypeError:                                    # an older host python: our own archive
                    tf.extractall(dst)
        for old in base.iterdir() if base.is_dir() else []:
            if old.is_dir() and old.name != good:
                shutil.rmtree(old, ignore_errors=True)
        (base / "active").write_text(good, encoding="utf-8")
        logs = {}
        for svc in LAB:
            if svc in why:
                logs[svc] = self.redact(self.run(["docker", "compose", "logs", "--no-color", "--tail", "30", svc])[1])
        state.update(active=True, bad=bad, at=self._iso(), why=why)
        did = self._recreate()
        self.report(state, [f"**Rolled back** {self._iso()}: main's code {bad[:7]} broke the Lab ({why}); every Lab "
                            f"service runs the known-good {good[:7]} until main's code changes ({did})."], logs)

    def unpin(self, state: dict, code: str, why: str, action: str) -> None:
        (self.data / PIN / "active").unlink(missing_ok=True)
        if action == "not_code":
            state["cleared"] = state.get("bad")
        bad = str(state.get("bad"))[:7]
        state.update(active=False, ended=self._iso())
        did = self._recreate()
        line = (f"**Tried again** {self._iso()}: {why}; the Lab services run main again ({did})." if action == "retry" else
                f"**Not the code** {self._iso()}: {why}; the pin is removed and {bad} is not rolled back again ({did}).")
        self.report(state, [line], {})

    def report(self, state: dict, lines: list[str], logs: dict) -> None:
        p = self.root / REPORT
        old = p.read_text(encoding="utf-8").split("## History", 1)[1].strip().splitlines() if p.exists() and "## History" in p.read_text(encoding="utf-8") else []
        now = "pinned to the known-good " + str(state.get("known_good"))[:7] if state.get("active") else "the Lab runs main's code"
        out = ["# ROLLBACK", "", "Written by the VPS's watchdog (src/tradelab/rollback.py, docs/VPS.md → A way back from bad code).", "",
               f"- **now:** {now}", f"- **known good:** {str(state.get('known_good'))[:7]} (since {state.get('known_good_at')})", ""]
        for svc, text in logs.items():
            out += [f"### {svc}: the last log lines", "", "```text", text.strip()[-6000:] or "(none)", "```", ""]
        out += ["## History", "", *[f"- {x}" for x in lines], *[x for x in old if x.strip()][:20], ""]
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text("\n".join(out), encoding="utf-8", newline="\n")
