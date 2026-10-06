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

suggest(root): what the rules say should go: formations `rejected` (with their inverse rejected or absent), and
families by the archive rule below. The Manager archives them (MANAGER.md task 2).

The archive rule for families (owner, 2026-10-06; numbers in control/evidence.yaml → archive). Each version is
judged on two questions, never counting the same years twice: does it work **now** (the recent period: 3Y, or 5Y
when 3Y has fewer than min_trades, never the noisy 1Y) and did it work **overall** (10Y)?

    recent 90% interval wholly below 0          -> archive (it loses today, with proof)
    recent mean <= working_r, overall total <= 0 -> archive (no edge now, none overall)
    recent mean <= working_r, overall > 0        -> the Inventor (an edge that faded?)
    recent mean >  working_r, overall total <= 0 -> the Inventor (a new regime, or luck?)
    recent mean >  working_r, overall > 0        -> keep
    a period not finished or under min_trades   -> wait (10Y done with fewer: the Inventor, it can't conclude)

A family is archived only when every version says archive; any version that keeps it keeps it. A family that
trades on the demo (`enabled: true`) is never archived by the rule: it goes to the owner. A family sent to the
Inventor is archived after inventor_days unless it gets a new version or `# iterating: <why>` on its line in
control/portfolio.yaml (research/archive_watch.json keeps the day it was sent; `tradelab archive suggest`
updates it).
"""
from __future__ import annotations

import json
import re
import shutil
from datetime import date
from pathlib import Path

import yaml

ROW = re.compile(r"^\| (?P<fam>[a-z0-9_]+)@v(?P<v>\d+) \|(?P<cells>.*)\|\s*$")
CELL = re.compile(r"(?P<t>[+-]?\d+\.\d+)R (?P<n>\d+)tr \((?P<m>[+-]?\d+\.\d+)R/tr ±(?P<h>\d+\.\d+)\)")
MIN_TRADES = 100               # formations: the events a verdict needs
PERIODS = ("1Y", "3Y", "5Y", "10Y")
WATCH_FILE = "research/archive_watch.json"
RULE_DEFAULTS = {"min_trades": 100, "working_r": 0.02, "inventor_days": 7}


def rule(root: Path) -> dict:
    """The archive rule's numbers: control/evidence.yaml → archive ({value, min, max}; the bounds are the owner's)."""
    try:
        doc = yaml.safe_load((Path(root) / "control" / "evidence.yaml").read_text(encoding="utf-8")) or {}
    except OSError:
        doc = {}
    out = dict(RULE_DEFAULTS)
    for k, spec in (doc.get("archive") or {}).items():
        if k not in RULE_DEFAULTS:
            raise ArchiveError(f"control/evidence.yaml archive.{k}: unknown (known: {', '.join(RULE_DEFAULTS)})")
        v = spec.get("value") if isinstance(spec, dict) else spec
        lo, hi = (spec.get("min"), spec.get("max")) if isinstance(spec, dict) else (None, None)
        if (lo is not None and v < lo) or (hi is not None and v > hi):
            raise ArchiveError(f"control/evidence.yaml archive.{k}: {v} outside the owner's bounds [{lo}, {hi}]")
        out[k] = v
    return out


def _cell(text: str) -> dict | None:
    m = CELL.search(text)
    return {"t": float(m["t"]), "n": int(m["n"]), "m": float(m["m"]), "h": float(m["h"])} if m else None


def judge(cells: dict[str, dict | None], rl: dict) -> tuple[str, str]:
    """One version's verdict from its period cells ({period: cell or None}): (archive | inventor | keep | wait, why)."""
    mt, wr = rl["min_trades"], rl["working_r"]
    per = next((p for p in ("3Y", "5Y") if cells.get(p) and cells[p]["n"] >= mt), None)
    rec = cells.get(per) if per else None
    if rec and rec["m"] + rec["h"] < 0:
        return "archive", f"{per} {rec['m']:+.2f}R/tr ±{rec['h']:.2f} on {rec['n']}: loses now, the interval is below 0"
    ten = cells.get("10Y")
    if rec is None and ten and ten["n"] >= mt:
        per, rec = "10Y", ten                                          # a slow family: 10Y is all it has
    if rec is None or ten is None:
        if ten is not None and ten["n"] < mt:
            return "inventor", f"10Y done with {ten['n']} trades: too few to ever conclude (more symbols?)"
        return "wait", "its periods are not finished"
    if ten["n"] < mt:
        return "inventor", f"10Y done with {ten['n']} trades: too few to ever conclude (more symbols?)"
    now = f"{per} {rec['t'] / rec['n']:+.3f}R/tr on {rec['n']}"
    overall = f"10Y {ten['t']:+.1f}R ({ten['m']:+.2f}R/tr) on {ten['n']}"
    works, earned = rec["t"] / rec["n"] > wr, ten["t"] > 0              # the exact mean, not the rounded one
    if works and earned:
        return "keep", f"{now}, {overall}"
    if not works and not earned:
        return "archive", f"{now} (not above {wr:+.2f}: no edge now), {overall}: none overall"
    if works:
        return "inventor", f"{now} works now, but {overall}: a new regime, or luck?"
    return "inventor", f"{now} (not above {wr:+.2f}), but {overall}: an edge that faded?"


def _iterating(root: Path) -> set[str]:
    """Families the Inventor marked `# iterating` on their control/portfolio.yaml line."""
    p = Path(root) / "control" / "portfolio.yaml"
    out = set()
    for ln in (p.read_text(encoding="utf-8").splitlines() if p.exists() else []):
        m = re.match(r"^\s+([a-z0-9_]+):.*#\s*iterating\b", ln)
        if m:
            out.add(m[1])
    return out


def _live(root: Path) -> set[str]:
    try:
        fams = (yaml.safe_load((Path(root) / "control" / "portfolio.yaml").read_text(encoding="utf-8")) or {}).get("families") or {}
    except OSError:
        return set()
    return {f for f, v in fams.items() if isinstance(v, dict) and v.get("enabled")}


def read_watch(root: Path) -> dict[str, str]:
    try:
        return json.loads((Path(root) / WATCH_FILE).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}


def record_watch(root: Path, s: dict, today: date | None = None) -> dict[str, str]:
    """Keep research/archive_watch.json in step with the Inventor's list: a family keeps the day it was first sent,
    and leaves when it leaves the list."""
    today = today or date.today()
    old = read_watch(root)
    new = {f: old.get(f, today.isoformat()) for f, _ in s["watch"]}
    if new != old:
        p = Path(root) / WATCH_FILE
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps(dict(sorted(new.items())), indent=1) + "\n", encoding="utf-8")
    return new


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


def suggest(root: Path, today: date | None = None) -> dict[str, list[tuple[str, str]]]:
    """{"strategies": [(family, why)], "formations": [(id, why)], "watch": [(family, why)],
    "watch_formations": [(id, why)], "owner": [(family, why)]}: what the rules say should be archived. Families
    by the archive rule (the module's docstring); "watch" = the families sent to the Inventor (why, and since when);
    "owner" = a family trading on the demo that the rule would archive;
    "watch_formations" (the same) = a formation the current study left inconclusive on the full period with
    >= 100 events: no more data is coming, so it becomes a strategy or leaves (MANAGER.md task 1, step 6)."""
    from .formations.study import STUDY_V
    root = Path(root)
    out: dict[str, list[tuple[str, str]]] = {"strategies": [], "formations": [], "watch": [], "watch_formations": [],
                                             "owner": []}
    fdir = root / "formations"
    for p in sorted(fdir.glob("*.yaml")):
        if p.stem.endswith("_inverse"):
            continue
        inv = fdir / f"{p.stem}_inverse.yaml"
        wide = fdir / f"{p.stem}_wide.yaml"                        # formations/widen.py: its copy on more data
        if _status(p) == "rejected" and (not inv.exists() or _status(inv) == "rejected"):
            out["formations"].append((p.stem, "rejected" + (" (its inverse too)" if inv.exists() else "")))
        elif wide.exists():
            if _status(wide) not in ("untested", "testing"):         # the wider test answered: it decides now
                out["formations"].append((p.stem, f"superseded by {wide.stem} (the same claim on more data: "
                                                  f"{_status(wide)})"))
        elif _status(p) == "needs_more_data":
            res = (yaml.safe_load(p.read_text(encoding="utf-8")) or {}).get("results") or {}
            if (int(res.get("study_v") or 1) >= STUDY_V and int(res.get("events") or 0) >= MIN_TRADES
                    and str(res.get("why", "")).startswith("inconclusive")):
                out["watch_formations"].append((p.stem, res["why"]))
    bf = root / "results" / "BACKFILL.md"
    rows: dict[str, list[list[str]]] = {}                   # family -> one list of period cells per version
    for line in (bf.read_text(encoding="utf-8").splitlines() if bf.exists() else []):
        m = ROW.match(line)
        if m:
            rows.setdefault(m["fam"], []).append([c.strip() for c in m["cells"].split("|")])
        elif line.startswith("## "):
            if rows:
                break                                                    # only the first table
    rl, today = rule(root), today or date.today()
    live, iterating, watch = _live(root), _iterating(root), read_watch(root)
    for fam, versions in rows.items():
        if not (root / "strategies" / fam).is_dir():
            continue
        verdicts = [judge({p: _cell(c) for p, c in zip(PERIODS, cells)}, rl) for cells in versions]
        kinds = {k for k, _ in verdicts}
        why = next(w for k, w in verdicts if k == ("archive" if kinds == {"archive"} else
                                                   "keep" if "keep" in kinds else
                                                   "inventor" if "inventor" in kinds else "wait"))
        if "keep" in kinds or kinds == {"wait"}:
            continue
        if kinds == {"archive"}:
            (out["owner"] if fam in live else out["strategies"]).append((fam, why))
        elif "inventor" in kinds and "wait" not in kinds:
            since = watch.get(fam, today.isoformat())
            days = (today - date.fromisoformat(since)).days
            if days >= rl["inventor_days"] and fam not in iterating and fam not in live:
                out["strategies"].append((fam, f"{why}; {days} days with the Inventor, no new version"))
            else:
                out["watch"].append((fam, f"{why} (with the Inventor since {since}"
                                          + (", iterating)" if fam in iterating else ")")))
    return out
