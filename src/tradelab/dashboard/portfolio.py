"""Write the owner's Review decisions to control/portfolio.yaml and commit them.

This is the same steering file (and the same git path) the AI agent uses. Entries are one-line
flow mappings, e.g. `london_breakout: {enabled: true, pin: [v3], prune: [v1]}`; the file's
comments and layout are kept, only the one family line changes.
"""
import json
import os
import re
import subprocess
from dataclasses import dataclass
from pathlib import Path

import yaml

PORTFOLIO = Path("control/portfolio.yaml")
DECISIONS = ("keep", "pin", "prune")


class PortfolioError(RuntimeError):
    pass


@dataclass
class Target:
    family: str
    version: int | None = None     # None = the whole family

    @property
    def label(self) -> str:
        return self.family if self.version is None else f"{self.family}@v{self.version}"


def _dump_value(v) -> str:
    if isinstance(v, bool):
        return "true" if v else "false"
    if isinstance(v, (int, float)):
        return str(v)
    if isinstance(v, list):
        return "[" + ", ".join(_dump_value(x) for x in v) + "]"
    if isinstance(v, str) and re.fullmatch(r"[A-Za-z0-9_.@-]+", v) and v not in {"true", "false", "null", "yes", "no"}:
        return v
    return json.dumps(v, ensure_ascii=False)


def _dump_flow(entry: dict) -> str:
    return "{" + ", ".join(f"{k}: {_dump_value(v)}" for k, v in entry.items()) + "}"


def apply_decision(entry: dict, target: Target, decision: str) -> dict:
    """Return the family's new portfolio entry. Later decisions override earlier ones (reversible)."""
    if decision not in DECISIONS:
        raise ValueError(f"decision must be one of {DECISIONS}")
    entry = dict(entry or {})
    entry.setdefault("enabled", True)
    if target.version is None:
        entry["enabled"] = decision != "prune"
        return entry
    tag = f"v{target.version}"
    pin, prune = list(entry.get("pin") or []), list(entry.get("prune") or [])
    pin = [x for x in pin if x != tag]
    prune = [x for x in prune if x != tag]
    retired = [x for x in entry.get("retired") or [] if x != tag]     # NOTE T-06: a human decision replaces the evolver's retirement
    if retired:
        entry["retired"] = retired
    else:
        entry.pop("retired", None)
    if decision == "pin":
        pin.append(tag)
    elif decision == "prune":
        prune.append(tag)
    for key, vals in (("pin", pin), ("prune", prune)):
        if vals:
            entry[key] = sorted(vals, key=lambda s: int(s[1:]) if s[1:].isdigit() else 0)
        else:
            entry.pop(key, None)
    return entry


def update_portfolio_text(text: str, target: Target, decision: str) -> str:
    lines = text.splitlines(keepends=True)
    in_families = False
    line_re = re.compile(rf"^(\s+){re.escape(target.family)}:(\s*)(\{{.*\}})(\s*#.*)?(\r?\n)?$")
    for i, line in enumerate(lines):
        if re.match(r"^families:\s*(#.*)?$", line):
            in_families = True
            continue
        if in_families and line.strip() and not line[0].isspace() and not line.lstrip().startswith("#"):
            break                                  # left the families: block
        m = line_re.match(line) if in_families else None
        if m:
            indent, gap, flow, comment, eol = m.groups()
            new = apply_decision(yaml.safe_load(flow), target, decision)
            lines[i] = f"{indent}{target.family}:{gap}{_dump_flow(new)}{comment or ''}{eol or ''}"
            return "".join(lines)
    raise PortfolioError(f"{target.family} has no one-line entry under families: in {PORTFOLIO}")


def _git(root: Path, *args: str) -> subprocess.CompletedProcess:
    env = dict(os.environ)
    env.setdefault("GIT_COMMITTER_NAME", env.get("GIT_AUTHOR_NAME", "tradelab-panel"))
    env.setdefault("GIT_COMMITTER_EMAIL", env.get("GIT_AUTHOR_EMAIL", "tradelab-panel@localhost"))
    env.setdefault("GIT_AUTHOR_NAME", env["GIT_COMMITTER_NAME"])
    env.setdefault("GIT_AUTHOR_EMAIL", env["GIT_COMMITTER_EMAIL"])
    return subprocess.run(["git", "-C", str(root), *args], capture_output=True, text=True, timeout=30, env=env)


def write_decision(root: Path, target: Target, decision: str, title: str = "") -> str | None:
    """Update control/portfolio.yaml and commit only that file. Returns the commit hash, or None
    when there was nothing to commit (the decision matched the current state) or no git repo."""
    path = root / PORTFOLIO
    text = path.read_text(encoding="utf-8")
    new = update_portfolio_text(text, target, decision)
    if new != text:
        path.write_text(new, encoding="utf-8", newline="")
    if _git(root, "rev-parse", "--is-inside-work-tree").returncode != 0:
        return None
    _git(root, "add", "--", str(PORTFOLIO))
    msg = f"review: {decision} {target.label} (owner, web panel)"
    if title:
        msg += f"\n\n{title}"
    done = _git(root, "commit", "-m", msg, "--", str(PORTFOLIO))
    if done.returncode != 0:
        if "nothing" in (done.stdout + done.stderr).lower():
            return None
        raise PortfolioError(f"git commit failed: {(done.stderr or done.stdout).strip()}")
    return _git(root, "rev-parse", "--short", "HEAD").stdout.strip() or None
