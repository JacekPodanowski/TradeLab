"""The archive (owner, 2026-10-03): strategies and formations that don't work, and their reports, move to an
`archive/` folder beside them, so strategies/, formations/ and results/ show only what we test and use now.

    strategies/<family>/                -> strategies/archive/<family>/
    results/families/<family>.md        -> results/families/archive/
    results/charts/<family>_*.svg       -> results/charts/archive/
    control/portfolio.yaml              the family's line is removed and it joins `archived:`: it stops trading,
                                        and the Trader closes its open positions (execution/trading.py)
    formations/<id>.yaml (+ _inverse)   -> formations/archive/
    results/formations/<id>.md (+ inv.) -> results/formations/archive/

Every move adds one line to <folder>/archive/ARCHIVE.md (date, what, why). Nothing is deleted, and `restore`
moves it all back. The loaders only look one level down (strategies/*/v*.tsf.yaml, formations/*.yaml), so
archive/ is never loaded, backfilled, evolved or traded. Tests already run stay in the evidence ledger:
the multiple-testing count never shrinks.

suggest(root): what the rules say should go: formations `rejected` (with their inverse rejected or absent);
families whose 3Y backfill (results/BACKFILL.md) has >= 100 trades and a 90% interval wholly below 0.
The Manager decides (CLAUDE.md, the deep review).
"""
from __future__ import annotations

import re
import shutil
from datetime import date
from pathlib import Path

import yaml

ROW = re.compile(r"^\| (?P<fam>[a-z0-9_]+)@v(?P<v>\d+) \|(?P<cells>.*)\|\s*$")
CELL = re.compile(r"(?P<n>\d+)tr \((?P<m>[+-]?\d+\.\d+)R/tr ±(?P<h>\d+\.\d+)\)")
MIN_TRADES = 100


class ArchiveError(RuntimeError):
    pass


def _log(folder: Path, line: str) -> None:
    p = folder / "archive" / "ARCHIVE.md"
    p.parent.mkdir(parents=True, exist_ok=True)
    head = "" if p.exists() else ("# Archive\n\nWhat stopped being tested or used, and why (src/tradelab/archive.py; "
                                  "`tradelab archive restore` brings it back).\n\n")
    with p.open("a", encoding="utf-8") as f:
        f.write(head + line + "\n")


def _move(src: Path, dst: Path) -> bool:
    if not src.exists():
        return False
    if dst.exists():
        raise ArchiveError(f"{dst} already exists")
    dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.move(str(src), str(dst))
    return True


def _portfolio_drop(root: Path, fam: str) -> bool:
    p = root / "control" / "portfolio.yaml"
    if not p.exists():
        return False
    lines = p.read_text(encoding="utf-8").splitlines(keepends=True)
    keep = [x for x in lines if not re.match(rf"^\s+{re.escape(fam)}:\s*\{{", x)]
    if len(keep) == len(lines):
        return False
    p.write_text("".join(keep), encoding="utf-8")
    return True


ARCHIVED_HEAD = "# Archived families (tradelab archive): never traded; the Trader closes their open positions.\n"


def _archived_list(root: Path, fam: str, add: bool) -> None:
    """Add `fam` to (or remove it from) the portfolio's one-line `archived: [...]`, keeping every comment."""
    p = root / "control" / "portfolio.yaml"
    if not p.exists():
        return
    lines = p.read_text(encoding="utf-8").splitlines(keepends=True)
    i = next((k for k, x in enumerate(lines) if x.startswith("archived:")), None)
    names = list(yaml.safe_load(lines[i]).get("archived") or []) if i is not None else []
    names = sorted(set(names) | {fam}) if add else [n for n in names if n != fam]
    line = f"archived: [{', '.join(names)}]\n"
    if i is not None:
        lines[i] = line
    elif add:
        if lines and not lines[-1].endswith("\n"):
            lines[-1] += "\n"
        lines += ["\n", ARCHIVED_HEAD, line]
    p.write_text("".join(lines), encoding="utf-8")


def _portfolio_add(root: Path, fam: str) -> None:
    p = root / "control" / "portfolio.yaml"
    lines = p.read_text(encoding="utf-8").splitlines(keepends=True)
    if any(re.match(rf"^\s+{re.escape(fam)}:", x) for x in lines):
        return
    i = next((k for k, x in enumerate(lines) if x.startswith("families:")), None)
    if i is None:
        raise ArchiveError("control/portfolio.yaml has no families: section")
    j = i + 1
    while j < len(lines) and lines[j].startswith("  "):
        j += 1
    lines.insert(j, f"  {fam}: {{enabled: false}}   # restored: backtests only until the Manager enables it\n")
    p.write_text("".join(lines), encoding="utf-8")


def strategy(root: Path, fam: str, why: str, today: date | None = None) -> list[str]:
    root = Path(root)
    src = root / "strategies" / fam
    if fam.startswith("_") or fam == "archive" or not src.is_dir():
        raise ArchiveError(f"no strategy family strategies/{fam}/")
    moved = [f"strategies/{fam}/"]
    _move(src, root / "strategies" / "archive" / fam)
    if _move(root / "results" / "families" / f"{fam}.md", root / "results" / "families" / "archive" / f"{fam}.md"):
        moved.append(f"results/families/{fam}.md")
    for c in sorted((root / "results" / "charts").glob(f"{fam}_*.svg")):
        if _move(c, root / "results" / "charts" / "archive" / c.name):
            moved.append(f"results/charts/{c.name}")
    if _portfolio_drop(root, fam):
        moved.append("control/portfolio.yaml (line removed)")
    _archived_list(root, fam, add=True)
    _log(root / "strategies", f"- {(today or date.today()).isoformat()} · **{fam}** · {why}")
    return moved


def formation(root: Path, fid: str, why: str, today: date | None = None) -> list[str]:
    root = Path(root)
    ids = [fid] + ([f"{fid}_inverse"] if (root / "formations" / f"{fid}_inverse.yaml").exists() else [])
    if not (root / "formations" / f"{fid}.yaml").exists():
        raise ArchiveError(f"no formation formations/{fid}.yaml")
    moved = []
    for i in ids:
        if _move(root / "formations" / f"{i}.yaml", root / "formations" / "archive" / f"{i}.yaml"):
            moved.append(f"formations/{i}.yaml")
        if _move(root / "results" / "formations" / f"{i}.md", root / "results" / "formations" / "archive" / f"{i}.md"):
            moved.append(f"results/formations/{i}.md")
    _log(root / "formations", f"- {(today or date.today()).isoformat()} · **{fid}**"
                              f"{' (+ its inverse)' if len(ids) > 1 else ''} · {why}")
    return moved


def restore(root: Path, kind: str, name: str) -> list[str]:
    root = Path(root)
    moved = []
    if kind == "strategy":
        if not _move(root / "strategies" / "archive" / name, root / "strategies" / name):
            raise ArchiveError(f"no strategies/archive/{name}/")
        moved.append(f"strategies/{name}/")
        _move(root / "results" / "families" / "archive" / f"{name}.md", root / "results" / "families" / f"{name}.md")
        for c in sorted((root / "results" / "charts" / "archive").glob(f"{name}_*.svg")):
            _move(c, root / "results" / "charts" / c.name)
        _portfolio_add(root, name)
        _archived_list(root, name, add=False)
        _log(root / "strategies", f"- {date.today().isoformat()} · **{name}** · restored")
    elif kind == "formation":
        for i in (name, f"{name}_inverse"):
            if _move(root / "formations" / "archive" / f"{i}.yaml", root / "formations" / f"{i}.yaml"):
                moved.append(f"formations/{i}.yaml")
                _move(root / "results" / "formations" / "archive" / f"{i}.md", root / "results" / "formations" / f"{i}.md")
        if not moved:
            raise ArchiveError(f"no formations/archive/{name}.yaml")
        _log(root / "formations", f"- {date.today().isoformat()} · **{name}** · restored")
    else:
        raise ArchiveError("kind is strategy or formation")
    return moved


def _status(p: Path) -> str | None:
    try:
        return (yaml.safe_load(p.read_text(encoding="utf-8")) or {}).get("status")
    except (OSError, yaml.YAMLError):
        return None


def suggest(root: Path) -> dict[str, list[tuple[str, str]]]:
    """{"strategies": [(family, why)], "formations": [(id, why)], "watch": [(family, why)],
    "watch_formations": [(id, why)]}: what the rules say should be archived. A family goes when its 3Y interval
    (>= 100 trades) is wholly below 0, or when **both** its 5Y and its 10Y intervals (>= 100 trades each) are
    (owner, 2026-10-06: two long periods agreeing it loses outweigh a 3Y interval that still touches 0);
    "watch" (not a rule, for the Manager's judgement) = a family with only one of 5Y / 10Y wholly below 0;
    "watch_formations" (the same) = a formation the current study left inconclusive on the full period with
    >= 100 events: no more data is coming, so it becomes a strategy or leaves (MANAGER.md task 1, step 6)."""
    from .formations.study import STUDY_V
    root = Path(root)
    out: dict[str, list[tuple[str, str]]] = {"strategies": [], "formations": [], "watch": [], "watch_formations": []}
    fdir = root / "formations"
    for p in sorted(fdir.glob("*.yaml")):
        if p.stem.endswith("_inverse"):
            continue
        inv = fdir / f"{p.stem}_inverse.yaml"
        if _status(p) == "rejected" and (not inv.exists() or _status(inv) == "rejected"):
            out["formations"].append((p.stem, "rejected" + (" (its inverse too)" if inv.exists() else "")))
        elif _status(p) == "needs_more_data":
            res = (yaml.safe_load(p.read_text(encoding="utf-8")) or {}).get("results") or {}
            if (int(res.get("study_v") or 1) >= STUDY_V and int(res.get("events") or 0) >= MIN_TRADES
                    and str(res.get("why", "")).startswith("inconclusive")):
                out["watch_formations"].append((p.stem, res["why"]))
    bf = root / "results" / "BACKFILL.md"
    rows: dict[str, list[str]] = {}
    longer: dict[str, list[str]] = {}
    for line in (bf.read_text(encoding="utf-8").splitlines() if bf.exists() else []):
        m = ROW.match(line)
        if m:
            cells = [c.strip() for c in m["cells"].split("|")]
            if len(cells) >= 2:
                rows.setdefault(m["fam"], []).append(cells[1])          # the 3Y column
                longer.setdefault(m["fam"], []).extend(
                    f"{per} {c}" for per, c in zip(("5Y", "10Y"), cells[2:4]))
        elif line.startswith("## "):
            if rows:
                break                                                    # only the first table
    for fam, cells in rows.items():
        if not (root / "strategies" / fam).is_dir():
            continue
        whys = []
        for c in cells:
            m = CELL.search(c)
            if not m or int(m["n"]) < MIN_TRADES or float(m["m"]) + float(m["h"]) >= 0:
                break
            whys.append(f"3Y {m['m']}R/tr ±{m['h']} on {m['n']} trades")
        else:
            if whys:
                out["strategies"].append((fam, "; ".join(whys) + ": the 90% interval is below 0"))
                continue
        below = []
        for c in longer.get(fam, []):
            m = CELL.search(c)
            if m and int(m["n"]) >= MIN_TRADES and float(m["m"]) + float(m["h"]) < 0:
                below.append(f"{c.split()[0]} {m['m']}R/tr ±{m['h']} on {m['n']} trades")
        if {b.split()[0] for b in below} >= {"5Y", "10Y"}:
            out["strategies"].append((fam, "; ".join(below) + ": the 90% interval is below 0 on both long periods"))
        elif below:
            out["watch"].append((fam, "; ".join(below) + ": below 0 on one long period only"))
    return out
