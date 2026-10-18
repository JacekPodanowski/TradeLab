"""The evolver's one writer of control/portfolio.yaml: promote, retire, prune (docs/EVOLUTION.md §2).

    promote  family@vN becomes the champion      `champion: vN`
    retire   the evolver stops it (bad statistics)  `prune: [vN]` + `retired: [vN]`: it stops trading (the Trader's
             bundle skips pruned versions), and it still counts in the 10-variant cap
    prune    archived (the Executor or the owner)   `prune: [vN]` without `retired`: frees a slot in the cap

    switch   a better version replaces older ones  `pin: [vNew], prune: [vOld…]` (CLAUDE.md task F; the Lab applies it
             itself: research/candidates.py switch_better)

A pinned version is never retired or replaced. Only the family's one-line entry changes; comments and layout
stay (the same format the panel's Review buttons write, dashboard/portfolio.py). Nothing is committed here.
"""
from __future__ import annotations

import re
from pathlib import Path

import yaml

from ..dashboard.portfolio import _dump_flow

PORTFOLIO = Path("control/portfolio.yaml")
ACTIONS = ("promote", "retire", "prune")


class PortfolioError(RuntimeError):
    pass


def _tags(entry: dict, key: str) -> list[str]:
    return [str(x) for x in entry.get(key) or []]


def _sorted(tags) -> list[str]:
    return sorted(set(tags), key=lambda s: int(s[1:]) if s[1:].isdigit() else 0)


def pinned(entry: dict, version: int) -> bool:
    return f"v{version}" in _tags(entry, "pin")


def archived(entry: dict) -> set[str]:
    """Pruned by the Executor or the owner (not retired by the evolver): these free a slot in the cap."""
    return set(_tags(entry, "prune")) - set(_tags(entry, "retired"))


def change(entry: dict, action: str, version: int) -> dict:
    """The family's new entry after `action` on `version`."""
    if action not in ACTIONS:
        raise ValueError(f"action must be one of {ACTIONS}")
    entry = dict(entry or {})
    entry.setdefault("enabled", True)
    tag = f"v{version}"
    prune, retired = _tags(entry, "prune"), _tags(entry, "retired")
    if action == "promote":
        if tag in prune:
            raise PortfolioError(f"v{version} is pruned or retired: it can't be the champion")
        champ = [v for v in _tags(entry, "pin") if v not in prune]
        if champ and champ[0] != tag:
            raise PortfolioError(f"{champ[0]} is pinned: the evolver never replaces it")
        entry["champion"] = tag
    else:
        if action == "retire" and tag in _tags(entry, "pin"):
            raise PortfolioError(f"v{version} is pinned: the evolver never retires it")
        prune.append(tag)
        retired = retired + [tag] if action == "retire" else [x for x in retired if x != tag]
        if entry.get("champion") == tag:
            entry.pop("champion")
    for key, vals in (("prune", prune), ("retired", retired)):
        if vals:
            entry[key] = _sorted(vals)
        else:
            entry.pop(key, None)
    return entry


def switch(entry: dict, new: int, olds: list[int]) -> dict:
    """The family's entry after version `new` replaces `olds`: they are pruned (not retired: they free their slot in
    the cap), `new` is pinned in their place, a champion among them goes. Another version pinned by hand stays."""
    entry = dict(entry or {})
    entry.setdefault("enabled", True)
    gone = {f"v{o}" for o in olds}
    prune = set(_tags(entry, "prune")) | gone
    if f"v{new}" in prune:
        raise PortfolioError(f"v{new} is pruned or retired: it can't replace anything")
    pin = (set(_tags(entry, "pin")) - gone) | {f"v{new}"}
    retired = [t for t in _tags(entry, "retired") if t not in gone]
    if entry.get("champion") in gone:
        entry.pop("champion")
    entry["pin"], entry["prune"] = _sorted(pin), _sorted(prune)
    if retired:
        entry["retired"] = _sorted(retired)
    else:
        entry.pop("retired", None)
    return entry


def _rewrite(root: Path, family: str, edit, note: str = "") -> dict:
    """Apply `edit(entry) -> new entry` to the family's one-line entry in control/portfolio.yaml; `note` is added
    to the line's comment."""
    path = Path(root) / PORTFOLIO
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines(keepends=True)
    line_re = re.compile(rf"^(\s+){re.escape(family)}:(\s*)(\{{.*\}})(\s*#.*)?(\r?\n)?$")
    in_families = False
    for i, line in enumerate(lines):
        if re.match(r"^families:\s*(#.*)?$", line):
            in_families = True
            continue
        if in_families and line.strip() and not line[0].isspace() and not line.lstrip().startswith("#"):
            break
        m = line_re.match(line) if in_families else None
        if m:
            indent, gap, flow, comment, eol = m.groups()
            new = edit(yaml.safe_load(flow) or {})
            if note:
                comment = f"{comment.rstrip()}; {note}" if comment else f"   # {note}"
            lines[i] = f"{indent}{family}:{gap}{_dump_flow(new)}{comment or ''}{eol or ''}"
            path.write_text("".join(lines), encoding="utf-8", newline="")
            return new
    raise PortfolioError(f"{family} has no one-line entry under families: in {PORTFOLIO}")


def write(root: Path, family: str, action: str, version: int) -> dict:
    """Apply `action` to family@v`version` in control/portfolio.yaml. Returns the family's new entry."""
    return _rewrite(root, family, lambda entry: change(entry, action, version))


def write_switch(root: Path, family: str, new: int, olds: list[int], note: str = "") -> dict:
    """`new` replaces `olds` in control/portfolio.yaml (`switch`); `note` is added to the line's comment."""
    return _rewrite(root, family, lambda entry: switch(entry, new, olds), note)


def add_family(root: Path, family: str, note: str = "") -> None:
    """A new one-line entry `family: {enabled: false}` at the end of `families:` (an adjusted family the evolver
    created, docs/EVOLUTION.md §4a): backtests only until its 10Y backtest proves it and the Executor enables it.
    Nothing happens when the family has an entry already."""
    path = Path(root) / PORTFOLIO
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines(keepends=True)
    start = next((i for i, ln in enumerate(lines) if re.match(r"^families:\s*(#.*)?$", ln)), None)
    if start is None:
        raise PortfolioError(f"no families: block in {PORTFOLIO}")
    end, indent = start + 1, "  "
    for i in range(start + 1, len(lines)):
        ln = lines[i]
        if ln.strip() and not ln[0].isspace() and not ln.lstrip().startswith("#"):
            break
        m = re.match(r"^(\s+)([A-Za-z0-9_]+):", ln)
        if m:
            if m.group(2) == family:
                return
            indent, end = m.group(1), i + 1
    eol = "\r\n" if text.endswith("\r\n") else "\n"
    if end > 0 and not lines[end - 1].endswith(("\n", "\r\n")):
        lines[end - 1] += eol
    lines.insert(end, f"{indent}{family}: {{enabled: false}}" + (f"   # {note}" if note else "") + eol)
    path.write_text("".join(lines), encoding="utf-8", newline="")
