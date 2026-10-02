"""Commit one file, the way the panel's Review buttons commit control/portfolio.yaml."""
from __future__ import annotations

import os
import subprocess
from pathlib import Path


class GitError(RuntimeError):
    pass


def git(root: Path, *args: str) -> subprocess.CompletedProcess:
    env = dict(os.environ)
    env.setdefault("GIT_COMMITTER_NAME", env.get("GIT_AUTHOR_NAME", "tradelab-lab"))
    env.setdefault("GIT_COMMITTER_EMAIL", env.get("GIT_AUTHOR_EMAIL", "tradelab-lab@localhost"))
    env.setdefault("GIT_AUTHOR_NAME", env["GIT_COMMITTER_NAME"])
    env.setdefault("GIT_AUTHOR_EMAIL", env["GIT_COMMITTER_EMAIL"])
    return subprocess.run(["git", "-C", str(root), *args], capture_output=True, text=True, timeout=30, env=env)


def commit_file(root: Path, rel: str, message: str) -> str | None:
    """Commit only `rel`. Returns the short hash, or None when there was nothing to commit or no git repo."""
    if git(root, "rev-parse", "--is-inside-work-tree").returncode != 0:
        return None
    git(root, "add", "--", rel)
    if git(root, "diff", "--cached", "--quiet", "--", rel).returncode == 0:
        return None                                   # unchanged (git's own wording varies, and warnings come first)
    done = git(root, "commit", "-m", message, "--", rel)
    if done.returncode != 0:
        if "nothing" in (done.stdout + done.stderr).lower():
            return None
        raise GitError(f"git commit failed: {(done.stderr or done.stdout).strip()}")
    return git(root, "rev-parse", "--short", "HEAD").stdout.strip() or None
