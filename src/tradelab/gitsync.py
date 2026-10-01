"""The Lab's link to GitHub (docs/GITHUB.md, docs/AI_TEAM.md): push the Lab's work up, pull main's changes down.

Both are OFF until you switch them on in control/bot.yaml (`git.publish`, `git.pull`). The token
(GIT_TOKEN in .env) is handed to git through environment variables for one command at a time: it is
never written to .git/config, a remote URL, a log line or the command line. Without a token, git's own
credentials are used (they exist on the PC; the Lab's container has none).

- publish: commit only the `publish_paths` (what the Lab writes: results/, Z_Communication/, formations/,
  strategies/ without _inbox/, control/portfolio.yaml) when they changed, bring main in, then push
- pull:    fetch main; fast-forward, or replay the Lab's unpushed commits on top of it (a rebase). Local
  changes to files the incoming commits touch are committed first when they are the Lab's own, else refused.
  A conflict aborts the rebase (nothing changes) and is an alert to fix by hand.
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
DEFAULTS = {"publish": False, "pull": False, "reload_code": True, "publish_every_min": 60, "pull_every_min": 5,
            "publish_paths": ["results", "Z_Communication", "formations", "strategies", "control/portfolio.yaml"]}
NEVER = ("strategies/_inbox",)          # received strategy files wait for the owner's review: never published by the Lab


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


def _paths(root: Path, paths: list[str] | None) -> list[str]:
    return [p for p in (paths or DEFAULTS["publish_paths"]) if (root / p).exists()]


def _spec(paths: list[str]) -> list[str]:
    return [*paths, *(f":(exclude){n}" for n in NEVER if any(n == p or n.startswith(p.rstrip("/") + "/") for p in paths))]


def _summary(files: list[str]) -> str:
    """'results 12, formations 3' - what a Lab commit holds, for anyone reading the log."""
    count: dict[str, int] = {}
    for f in files:
        top = "portfolio" if f == "control/portfolio.yaml" else f.split("/", 1)[0]
        count[top] = count.get(top, 0) + 1
    return ", ".join(f"{k} {v}" for k, v in sorted(count.items(), key=lambda kv: -kv[1]))


def commit_local(root: Path, paths: list[str] | None = None, s: GitSettings | None = None,
                 message: str | None = None) -> tuple[str | None, list[str]]:
    """Commit the publish paths (only those, never strategies/_inbox) if they changed. Returns (short hash, files)."""
    s = s or GitSettings.from_env()
    paths = _paths(root, paths)
    if not paths:
        return None, []
    spec = _spec(paths)
    _ok(git(root, s, "add", "-A", "--", *spec), s, "git add")
    staged = git(root, s, "diff", "--cached", "--name-only", "-z", "--", *spec).stdout.split("\0")
    staged = [f for f in staged if f]
    if not staged:
        return None, []
    msg = message or f"lab: {_summary(staged)} ({datetime.now(UTC):%Y-%m-%d %H:%M} UTC)"
    _ok(git(root, s, "commit", "-m", msg, "--", *spec), s, "git commit")
    return git(root, s, "rev-parse", "--short", "HEAD").stdout.strip(), staged


def _counts(root: Path, s: GitSettings) -> tuple[int, int]:
    c = git(root, s, "rev-list", "--left-right", "--count", f"HEAD...{_upstream(s)}").stdout.split()
    return (int(c[0]), int(c[1])) if len(c) == 2 else (0, 0)


def _dirty(root: Path, s: GitSettings) -> set[str]:
    out = set()
    parts = git(root, s, "status", "--porcelain", "-z", "--untracked-files=all").stdout.split("\0")
    i = 0
    while i < len(parts):
        if len(parts[i]) > 3:
            out.add(parts[i][3:])
            if parts[i][0] in "RC":                                   # a rename: the old name follows
                i += 1
                out.add(parts[i])
        i += 1
    return out


def _under(f: str, paths: list[str]) -> bool:
    return (any(f == p or f.startswith(p.rstrip("/") + "/") for p in paths)
            and not any(f == n or f.startswith(n + "/") for n in NEVER))


def sync(root: Path, s: GitSettings, paths: list[str] | None = None) -> dict:
    """Bring main in: fetch, then fast-forward or replay our unpushed commits on top (rebase). Never merges,
    never force-pushes, never loses a local change; a conflict leaves everything as it was and raises."""
    _ok(git(root, s, "fetch", "--quiet", s.remote, s.branch, timeout=120), s, "fetch")
    up = _upstream(s)
    ahead, behind = _counts(root, s)
    if not behind:
        return {"ahead": ahead, "behind": 0, "changed": False}
    incoming = {f for f in git(root, s, "diff", "--name-only", "-z", f"HEAD...{up}").stdout.split("\0") if f}
    clash = incoming & _dirty(root, s)
    if clash:
        mine = _paths(root, paths)
        foreign = sorted(f for f in clash if not _under(f, mine))
        if foreign:
            raise GitError(f"pull: local changes to {', '.join(foreign[:5])} would be overwritten by main's new commits; "
                           "commit or discard them by hand, the Lab continues by itself after")
        commit_local(root, paths, s)                                  # the Lab's own work: commit it, then replay
    r = git(root, s, "rebase", "--autostash", "--quiet", up, timeout=180)
    stuck = [f for f in git(root, s, "diff", "--name-only", "-z", "--diff-filter=U").stdout.split("\0") if f]
    if r.returncode != 0 or stuck:
        if any((root / git(root, s, "rev-parse", "--git-path", d).stdout.strip()).exists() for d in ("rebase-merge", "rebase-apply")):
            git(root, s, "rebase", "--abort")
        raise GitError(f"pull: our commits conflict with main's in {', '.join(stuck[:5]) or 'some files'}; "
                       "fix by hand (git pull --rebase), the Lab continues by itself after")
    return {"ahead": _counts(root, s)[0], "behind": behind, "changed": True}


def publish(root: Path, message: str | None = None, paths: list[str] | None = None, s: GitSettings | None = None,
            push: bool = True) -> dict:
    """Commit the given paths (only those) if they changed, bring main in, then push. Returns what happened."""
    s = s or GitSettings.from_env()
    _on_branch(root, s, "publish")
    if not _paths(root, paths):
        return {"committed": None, "pushed": False, "note": "nothing to publish"}
    commit, staged = commit_local(root, paths, s, message)
    pushed = False
    if push:
        for attempt in (1, 2):                                       # main moved between fetch and push: once more
            if not sync(root, s, paths)["ahead"]:
                break
            p = git(root, s, "push", s.remote, f"HEAD:{s.branch}", timeout=180)
            if p.returncode == 0:
                pushed = True
                break
            if attempt == 2 or "rejected" not in (p.stderr + p.stdout):
                _ok(p, s, "git push")
        commit = git(root, s, "rev-parse", "--short", "HEAD").stdout.strip() if commit else None   # after a rebase
    return {"committed": commit, "files": len(staged), "pushed": pushed}


def pull(root: Path, s: GitSettings | None = None, paths: list[str] | None = None) -> dict:
    """New commits from main (the AI's control/ changes, a cloud session's code): fast-forward or rebase."""
    s = s or GitSettings.from_env()
    _on_branch(root, s, "pull")
    before = git(root, s, "rev-parse", "--short", "HEAD").stdout.strip()
    sync(root, s, paths)
    after = git(root, s, "rev-parse", "--short", "HEAD").stdout.strip()
    code = before != after and bool(git(root, s, "diff", "--name-only", before, after, "--", "src", "pyproject.toml").stdout.strip())
    return {"from": before, "to": after, "changed": before != after, "code": code}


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
                r = pull(self.root, self.s, list(cfg["publish_paths"]))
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
