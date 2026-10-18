"""T-183: refuse a file that is new here while `origin/main` already holds that version, job or formation.

Two agents (the Executor building the day plan, the Researcher testing its laws) may create the same
`strategies/<family>/vN.tsf.yaml` in the same hour. A file already in HEAD is an edit and passes. A file new in the working
tree (untracked or added) is taken when `origin/main` holds the same path, or the same family and version in another
folder (the archive). No git or no `origin/main`: the check is skipped. It never fetches by itself (`fetch=True`, the
`--fetch` flag, asks for it).
"""
from __future__ import annotations

import re
import subprocess
from dataclasses import dataclass, field
from pathlib import Path

VERSION = re.compile(r"^v(\d+)\.tsf\.yaml$")
KINDS = ("strategies", "control/jobs", "formations")


def _git(root: Path, *args: str) -> str | None:
    try:
        r = subprocess.run(["git", "-C", str(root), *args], capture_output=True, text=True, timeout=60)
    except (OSError, subprocess.SubprocessError):
        return None
    return r.stdout if r.returncode == 0 else None


@dataclass
class Main:
    """What origin/main and HEAD hold, listed once (a library check asks for a thousand files)."""
    root: Path
    on_main: set[str] = field(default_factory=set)
    in_head: set[str] = field(default_factory=set)
    available: bool = False
    note: str = ""

    @classmethod
    def load(cls, root: Path, fetch: bool = False) -> "Main":
        root = Path(root)
        m = cls(root)
        if _git(root, "rev-parse", "--git-dir") is None:
            m.note = "no git here"
            return m
        if fetch:
            _git(root, "fetch", "-q", "origin", "main")
        main = _git(root, "ls-tree", "-r", "--name-only", "origin/main", *KINDS)
        if main is None:
            m.note = "no origin/main here"
            return m
        m.on_main = set(main.split("\n")) - {""}
        m.in_head = set((_git(root, "ls-tree", "-r", "--name-only", "HEAD", *KINDS) or "").split("\n")) - {""}
        m.available = True
        return m

    def rel(self, path: Path) -> str | None:
        try:
            return Path(path).resolve().relative_to(self.root.resolve()).as_posix()
        except ValueError:
            return None

    def check(self, path: Path) -> str | None:
        """The error text when `path` is new here and taken on main, else None."""
        rel = self.rel(path)
        if not self.available or rel is None or rel in self.in_head or not rel.startswith(tuple(k + "/" for k in KINDS)):
            return None
        parts = rel.split("/")
        if parts[0] == "strategies":
            m = VERSION.match(parts[-1])
            if not m or len(parts) < 3:
                return None
            fam, ver = parts[-2], int(m.group(1))
            same = [f for f in self.on_main if f.startswith("strategies/") and f.endswith(f"/{fam}/v{ver}.tsf.yaml")]
            if same:
                top = max([int(VERSION.match(f.rsplit("/", 1)[1]).group(1)) for f in self.on_main
                           if f.startswith("strategies/") and f.rsplit("/", 2)[1] == fam
                           and VERSION.match(f.rsplit("/", 1)[1])] + [ver])
                return f"v{ver} of {fam} exists on main: take v{top + 1}"
            return None
        if rel in self.on_main:
            return f"{rel} exists on main: take another id"
        return None
