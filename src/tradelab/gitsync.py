"""The Lab's link to GitHub (docs/GITHUB.md, docs/AI_TEAM.md): push results/ up, pull control/ down.

Both are OFF until you switch them on in control/bot.yaml (`git.publish`, `git.pull`). The token
(GIT_TOKEN in .env) is handed to git through environment variables for one command at a time: it is
never written to .git/config, a remote URL, a log line or the command line. Without a token, git's own
credentials are used (they exist on the PC; the Lab's container has none).

- publish: commit only the `publish_paths` (default results/ and Z_Communication/, the partner messages) when they changed, then push
- pull:    `git pull --ff-only` (never merges or rewrites anything; a diverged branch is an alert)
"""
from __future__ import annotations

import base64
import logging
import os
import subprocess
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Mapping

import yaml

log = logging.getLogger("tradelab.git")
UTC = timezone.utc
DEFAULTS = {"publish": False, "pull": False, "publish_paths": ["results", "Z_Communication"], "publish_every_min": 60, "pull_every_min": 5}


class GitError(RuntimeError):
    pass


@dataclass
class GitSettings:
    remote: str = "origin"            # GIT_REMOTE (a URL) or the repo's origin
    branch: str = "main"
    token: str = ""

    @classmethod
    def from_env(cls, env: Mapping[str, str] | None = None) -> "GitSettings":
        env = os.environ if env is None else env
        return cls(env.get("GIT_REMOTE", "").strip() or "origin", env.get("GIT_BRANCH", "").strip() or "main",
                   env.get("GIT_TOKEN", "").strip())


def config(root: Path) -> dict:
    try:
        bot = yaml.safe_load((root / "control" / "bot.yaml").read_text(encoding="utf-8")) or {}
    except (OSError, yaml.YAMLError):
        bot = {}
    return {**DEFAULTS, **(bot.get("git") or {})}


def _env(s: GitSettings) -> dict:
    env = dict(os.environ)
    env.setdefault("GIT_AUTHOR_NAME", "tradelab-lab")
    env.setdefault("GIT_AUTHOR_EMAIL", "tradelab-lab@localhost")
    env.setdefault("GIT_COMMITTER_NAME", env["GIT_AUTHOR_NAME"])
    env.setdefault("GIT_COMMITTER_EMAIL", env["GIT_AUTHOR_EMAIL"])
    env["GIT_TERMINAL_PROMPT"] = "0"                                  # never hang waiting for a password
    env.pop("GIT_TOKEN", None)
    if s.token:
        basic = base64.b64encode(f"x-access-token:{s.token}".encode()).decode()
        n = int(env.get("GIT_CONFIG_COUNT") or 0)                   # after any the environment already sets
        env.update({"GIT_CONFIG_COUNT": str(n + 1), f"GIT_CONFIG_KEY_{n}": "http.https://github.com/.extraheader",
                    f"GIT_CONFIG_VALUE_{n}": f"AUTHORIZATION: basic {basic}"})
    return env


def git(root: Path, s: GitSettings, *args: str, timeout: int = 60) -> subprocess.CompletedProcess:
    return subprocess.run(["git", "-C", str(root), *args], capture_output=True, text=True, timeout=timeout, env=_env(s))


def _clean(text: str, s: GitSettings) -> str:
    out = (text or "").strip()
    return out.replace(s.token, "***") if s.token else out


def _ok(p: subprocess.CompletedProcess, s: GitSettings, what: str) -> str:
    if p.returncode != 0:
        raise GitError(f"{what}: {_clean(p.stderr or p.stdout, s).splitlines()[-1] if (p.stderr or p.stdout) else 'failed'}")
    return _clean(p.stdout, s)


def status(root: Path, s: GitSettings | None = None, fetch: bool = False) -> dict:
    s = s or GitSettings.from_env()
    if git(root, s, "rev-parse", "--is-inside-work-tree").returncode != 0:
        return {"repo": False}
    if fetch:
        _ok(git(root, s, "fetch", "--quiet", s.remote, s.branch, timeout=120), s, "fetch")
    branch = git(root, s, "rev-parse", "--abbrev-ref", "HEAD").stdout.strip()
    counts = git(root, s, "rev-list", "--left-right", "--count", f"HEAD...{_upstream(s)}")
    ahead = behind = None
    if counts.returncode == 0 and counts.stdout.split():
        ahead, behind = (int(x) for x in counts.stdout.split())
    dirty = [ln for ln in git(root, s, "status", "--porcelain").stdout.splitlines() if ln.strip()]
    url = git(root, s, "remote", "get-url", s.remote).stdout.strip() if s.remote == "origin" else s.remote
    return {"repo": True, "branch": branch, "remote": _mask_url(url), "ahead": ahead, "behind": behind,
            "changed_files": len(dirty), "token": bool(s.token)}


def _upstream(s: GitSettings) -> str:
    return f"{s.remote}/{s.branch}" if s.remote == "origin" else "FETCH_HEAD"


def _mask_url(url: str) -> str:
    if "@" in url and "://" in url:                                   # https://user:secret@host/... -> https://***@host/...
        scheme, rest = url.split("://", 1)
        return f"{scheme}://***@{rest.split('@', 1)[1]}"
    return url


def _on_branch(root: Path, s: GitSettings, what: str) -> None:
    """Refuse to work on another branch: `push HEAD:main` from a feature branch would publish that branch's work."""
    cur = git(root, s, "rev-parse", "--abbrev-ref", "HEAD").stdout.strip()
    if cur != s.branch:
        raise GitError(f"{what}: the checked-out branch is {cur!r}, not {s.branch!r}; skipped until you switch back")


def publish(root: Path, message: str | None = None, paths: list[str] | None = None, s: GitSettings | None = None,
            push: bool = True) -> dict:
    """Commit the given paths (only those) if they changed, then push. Returns what happened."""
    s = s or GitSettings.from_env()
    _on_branch(root, s, "publish")
    paths = [p for p in (paths or DEFAULTS["publish_paths"]) if (root / p).exists()]
    if not paths:
        return {"committed": None, "pushed": False, "note": "nothing to publish"}
    _ok(git(root, s, "add", "--", *paths), s, "git add")
    staged = git(root, s, "diff", "--cached", "--name-only", "--", *paths).stdout.split()
    commit = None
    if staged:
        msg = message or f"results: Lab publish {datetime.now(UTC):%Y-%m-%d %H:%M} UTC ({len(staged)} files)"
        _ok(git(root, s, "commit", "-m", msg, "--", *paths), s, "git commit")
        commit = git(root, s, "rev-parse", "--short", "HEAD").stdout.strip()
    pushed = False
    if push:
        _ok(git(root, s, "push", s.remote, f"HEAD:{s.branch}", timeout=180), s, "git push")
        pushed = True
    return {"committed": commit, "files": len(staged), "pushed": pushed}


def pull(root: Path, s: GitSettings | None = None) -> dict:
    """Fast-forward only: new commits from GitHub (the AI's control/ changes) or nothing."""
    s = s or GitSettings.from_env()
    _on_branch(root, s, "pull")
    before = git(root, s, "rev-parse", "--short", "HEAD").stdout.strip()
    _ok(git(root, s, "pull", "--ff-only", "--quiet", s.remote, s.branch, timeout=180), s, "git pull --ff-only")
    after = git(root, s, "rev-parse", "--short", "HEAD").stdout.strip()
    return {"from": before, "to": after, "changed": before != after}


class GitLink:
    """The lab-sync worker's clock for publish and pull."""

    def __init__(self, root: Path, env: Mapping[str, str] | None = None):
        self.root, self.s = root, GitSettings.from_env(env)
        self.last_pull: datetime | None = None
        self.last_publish: datetime | None = None
        self.last_error: str = ""

    def tick(self, now: datetime | None = None) -> dict:
        now = now or datetime.now(UTC)
        cfg = config(self.root)
        done = {}
        try:
            if cfg["pull"] and (self.last_pull is None or now - self.last_pull >= timedelta(minutes=cfg["pull_every_min"])):
                self.last_pull = now
                r = pull(self.root, self.s)
                if r["changed"]:
                    done["git:pull"] = r
            if cfg["publish"] and (self.last_publish is None or now - self.last_publish >= timedelta(minutes=cfg["publish_every_min"])):
                self.last_publish = now
                r = publish(self.root, paths=list(cfg["publish_paths"]), s=self.s)
                if r.get("committed"):
                    done["git:publish"] = r
            self.last_error = ""
        except (GitError, subprocess.TimeoutExpired) as e:
            if str(e) != self.last_error:                                # report a new problem once, not every tick
                log.warning("git: %s", e)
                done["git:error"] = str(e)
            self.last_error = str(e)
        return done
