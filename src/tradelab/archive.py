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
families by the archive rule below.

auto(root): the Lab applies it by itself (owner, 2026-10-09; the research worker, every 10 minutes): what suggest()
lists is archived, except a family trading on the demo (`owner`: still the owner's), a pinned one, one marked
`# iterating`, and whatever **looks broken, not failed** (a cell with 0 trades, under 100 trades over 10Y, a
formation with no events or no trades, the event study and the backtest further apart than the costs explain):
those are listed in results/ARCHIVE.md for the Executor. The record: the ARCHIVE.md line with the numbers, plus one
line in knowledge/failed.md (the claim, what tested it, the numbers), or, for a harvested draft (it can be coded
wrong), an `archived` line in research/intake.jsonl instead. The Lab commits the moves with its results.

The archive rule for families (owner, 2026-10-06; numbers in control/evidence.yaml → archive). Each version is
judged on two questions, never counting the same years twice: does it work **now** (the recent period: 3Y, or 5Y
when 3Y has fewer than min_trades, never the noisy 1Y) and did it work **overall** (10Y)?

    recent 90% interval wholly below 0          -> archive (it loses today, with proof)
    overall > 0, 10Y under +30R, mean < min_r_trade (+0.03R) -> archive (+30R or more over 10Y holds) (owner, 2026-10-26: too thin an edge to keep)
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
from datetime import date, timedelta
from pathlib import Path

import yaml

ROW = re.compile(r"^\| (?P<fam>[a-z0-9_]+)@v(?P<v>\d+) \|(?P<cells>.*)\|\s*$")
CELL = re.compile(r"(?P<t>[+-]?\d+\.\d+)R (?P<n>\d+)tr \((?P<m>[+-]?\d+\.\d+)R/tr ±(?P<h>\d+\.\d+)\)")
MIN_TRADES = 100               # formations: the events a verdict needs
PERIODS = ("1Y", "3Y", "5Y", "10Y")
WATCH_FILE = "research/archive_watch.json"
RULE_DEFAULTS = {"min_trades": 50, "proof_trades": 100, "working_r": 0.02, "inventor_days": 7, "min_r_trade": 0.03, "keep_total_r": 30,
                 "max_year_share": 0.4, "min_years_pos_share": 0.6}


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


def judge(cells: dict[str, dict | None], rl: dict, gate: dict | None = None) -> tuple[str, str]:
    """One version's verdict from its period cells ({period: cell or None}): (archive | inventor | keep | wait, why).
    `gate` = its row of results/data/gate.csv (research/gate.py): the years, the 3x-slippage 10Y and the 6-month check."""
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
    g = gate or {}
    if g.get("ho_verdict") == "fail":                                   # owner, 2026-10-26: the 6-month check is a gate
        return "archive", f"6-month check failed: {g.get('ho_r'):+.1f}R on {g.get('ho_n')} trades"
    if ten["t"] > 0 and g.get("years") and g["years"] >= 5 and g.get("years_pos") is not None:
        if g["years_pos"] < rl["min_years_pos_share"] * min(g["years"], 10):
            return "archive", f"10Y: only {g['years_pos']} of {g['years']} years positive (under {rl['min_years_pos_share']:.0%})"
        # Inventor, 2026-10-27 (research/RULES_LOG.md): a big best year archives only when the other years, without it,
        # earn under min_r_trade a trade (over all 10Y trades: the conservative reading); gold's +60% 2025 lifts any
        # gold trend rule's best year over 40% while its other nine years still pay
        rest = ten["t"] * (1 - g["best_share"]) / ten["n"] if g.get("best_share") is not None else None
        if rest is not None and g["best_share"] >= rl["max_year_share"] and rest < rl["min_r_trade"]:
            return "archive", (f"10Y: {g['best_year']} is {g['best_share']:.0%} of the total and the other years earn "
                               f"{rest:+.3f}R/tr (the profit rests on one year)")
    cost = (g["stress_r"], g["stress_n"]) if g.get("stress_n") else (ten["t"], ten["n"])   # the bar is tested at 3x slippage
    if 0 < cost[0] < rl["keep_total_r"] and cost[0] / cost[1] < rl["min_r_trade"]:   # owner, 2026-10-26: under +0.03R a trade goes
        return "archive", (f"10Y{' at 3x slippage' if g.get('stress_n') else ''} {cost[0]:+.1f}R "
                           f"({cost[0] / cost[1]:+.3f}R/tr) on {cost[1]}: under the {rl['min_r_trade']:+.2f}R a trade minimum")
    if g.get("stress_n") and g["stress_r"] <= 0 < ten["t"]:
        return "archive", f"10Y at 3x slippage {g['stress_r']:+.1f}R: the edge is eaten by costs"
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
    lines.insert(j, f"  {fam}: {{enabled: false}}   # restored: backtests only until the Executor enables it\n")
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


def _fpath(root: Path, fid: str) -> Path:
    from .formations.spec import path_of
    return path_of(root, fid)


def formation(root: Path, fid: str, why: str, today: date | None = None) -> list[str]:
    root = Path(root)
    ids = [fid] + ([f"{fid}_inverse"] if (root / "formations" / f"{fid}_inverse.yaml").exists() else [])
    if not _fpath(root, fid).exists():
        raise ArchiveError(f"no formation formations/{fid}.yaml")
    moved = []
    for i in ids:
        src = _fpath(root, i)
        if _move(src, root / "formations" / "archive" / f"{i}.yaml"):
            moved.append(src.relative_to(root).as_posix())
        if _move(root / "results" / "formations" / f"{i}.md", root / "results" / "formations" / "archive" / f"{i}.md"):
            moved.append(f"results/formations/{i}.md")
        for c in sorted((root / "results" / "charts").glob(f"{i}_*.svg")):     # a discovered shape's chart
            if _move(c, root / "results" / "charts" / "archive" / c.name):
                moved.append(f"results/charts/{c.name}")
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
            home = root / "formations" / ("discovered" if i.startswith("disc_") and i == name else "") / f"{i}.yaml"
            if _move(root / "formations" / "archive" / f"{i}.yaml", home):
                moved.append(home.relative_to(root).as_posix())
                _move(root / "results" / "formations" / "archive" / f"{i}.md", root / "results" / "formations" / f"{i}.md")
                for c in sorted((root / "results" / "charts" / "archive").glob(f"{i}_*.svg")):
                    _move(c, root / "results" / "charts" / c.name)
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
    >= 100 events: no more data is coming, so it becomes a strategy or leaves (EXECUTOR.md task 1, step 6)."""
    from .formations.study import STUDY_V
    root = Path(root)
    out: dict[str, list[tuple[str, str]]] = {"strategies": [], "formations": [], "watch": [], "watch_formations": [],
                                             "owner": []}
    from .formations.spec import files
    fdir = root / "formations"
    for p in files(root):                                          # discovered/ too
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
    rows: dict[str, list[tuple[int, list[str]]]] = {}       # family -> (version, period cells) per version
    for line in (bf.read_text(encoding="utf-8").splitlines() if bf.exists() else []):
        m = ROW.match(line)
        if m:
            rows.setdefault(m["fam"], []).append((int(m["v"]), [c.strip() for c in m["cells"].split("|")]))
        elif line.startswith("## "):
            if rows:
                break                                                    # only the first table
    rl, today = rule(root), today or date.today()
    live, iterating, watch = _live(root), _iterating(root), read_watch(root)
    from .research.gate import read as read_gate
    gates = read_gate(root)
    for fam, versions in rows.items():
        if not (root / "strategies" / fam).is_dir():
            continue
        verdicts = [judge({p: _cell(c) for p, c in zip(PERIODS, cells)}, rl, gates.get(f"{fam}@v{v}"))
                    for v, cells in versions]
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


# ---------------- the Lab archives by itself (owner, 2026-10-09) ----------------
INTAKE_FILE = "research/intake.jsonl"          # the harvested drafts' log (research/intake.py appends too)
FAILED_FILE = "knowledge/failed.md"
REPORT_FILE = "results/ARCHIVE.md"
FAR_APART = 0.30        # the event study's excess and the backtest's R a trade differ by more than the costs + this


def _doc(path: Path) -> dict:
    try:
        d = yaml.safe_load(path.read_text(encoding="utf-8"))
    except (OSError, yaml.YAMLError):
        return {}
    return d if isinstance(d, dict) else {}


def _meta(d: dict) -> dict:
    return d.get("meta") if isinstance(d.get("meta"), dict) else {}


def _intake_names(root: Path) -> set[str]:
    """Names the intake log shows as imported (a harvested draft, whatever its file says)."""
    out = set()
    try:
        for ln in (Path(root) / INTAKE_FILE).read_text(encoding="utf-8").splitlines():
            try:
                d = json.loads(ln)
            except ValueError:
                continue
            if isinstance(d, dict) and d.get("state") == "imported" and d.get("name"):
                out.add(str(d["name"]))
    except OSError:
        pass
    return out


def _harvested(root: Path, name: str, docs: list[dict]) -> bool:
    """A file the free agents drafted: lineage.origin / meta.author / origin say so, or the intake log imported it."""
    for d in docs:
        meta = _meta(d)
        lin = meta.get("lineage") or d.get("lineage") or {}
        src = d.get("source") if isinstance(d.get("source"), dict) else {}
        if (str(lin.get("origin") if isinstance(lin, dict) else "") == "harvester"
                or meta.get("author") == "webharvester" or d.get("origin") == "harvester"
                or src.get("origin") == "harvester"):
            return True
    return name in _intake_names(root)


def _title(docs: list[dict], fallback: str) -> str:
    for d in docs:
        t = d.get("name") or _meta(d).get("name")
        if t:
            return " ".join(str(t).split())[:140]
        desc = _meta(d).get("description") or d.get("description")
        if desc:
            return " ".join(str(desc).split())[:100]
    return fallback


def _source(docs: list[dict]) -> str:
    for d in docs:
        if _meta(d).get("source"):
            return str(_meta(d)["source"])
        if isinstance(d.get("source"), str):
            return d["source"]
    return ""


def _failed_line(root: Path, kind: str, name: str, line: str) -> bool:
    """One line at the end of failed.md's Formations / Strategies section; none when the name is on a line already."""
    p = Path(root) / FAILED_FILE
    try:
        text = p.read_text(encoding="utf-8")
    except OSError:
        return False
    if any(ln.startswith("- ") and re.search(rf"\b{re.escape(name)}\b", ln) for ln in text.splitlines()):
        return False
    lines = text.splitlines(keepends=True)
    head = "## Formations" if kind == "formation" else "## Strategies"
    i = next((k for k, x in enumerate(lines) if x.strip() == head), None)
    if i is None:
        if lines and not lines[-1].endswith("\n"):
            lines[-1] += "\n"
        lines += ["\n", head + "\n", line + "\n"]
    else:
        j = i + 1
        while j < len(lines) and not lines[j].startswith("## "):
            j += 1
        while j > i + 1 and not lines[j - 1].strip():
            j -= 1
        if not lines[j - 1].endswith("\n"):
            lines[j - 1] += "\n"
        lines.insert(j, line + "\n")
    p.write_text("".join(lines), encoding="utf-8")
    return True


def _intake_line(root: Path, name: str, kind: str, source: str, why: str, today: date) -> None:
    p = Path(root) / INTAKE_FILE
    p.parent.mkdir(parents=True, exist_ok=True)
    row = {"name": name, "kind": kind, "source": source, "date": today.isoformat(), "state": "archived", "why": why}
    with p.open("a", encoding="utf-8") as f:
        f.write(json.dumps(row, ensure_ascii=False) + "\n")


def _pinned(root: Path) -> set[str]:
    try:
        fams = (yaml.safe_load((Path(root) / "control" / "portfolio.yaml").read_text(encoding="utf-8")) or {}).get("families") or {}
    except (OSError, yaml.YAMLError):
        return set()
    return {f for f, v in fams.items() if isinstance(v, dict) and v.get("pin")}


def broken(root: Path) -> dict[str, list[tuple[str, str]]]:
    """{"strategies": [(family, why)], "formations": [(id, why)]}: results that look broken, not failed (EXECUTOR.md
    task 2's list): a version with a finished cell of 0 trades, or under min_trades over 10Y ("untestable": the
    rules are too narrow); a formation with no events, events but no trades, or whose event study and backtest are
    further apart than the costs explain (FAR_APART). Never archived: the Executor decides (a fix, or the Inventor)."""
    root = Path(root)
    out: dict[str, list[tuple[str, str]]] = {"strategies": [], "formations": []}
    mt = rule(root)["min_trades"]
    bf = root / "results" / "BACKFILL.md"
    found: dict[str, str] = {}
    seen_table = False
    for line in (bf.read_text(encoding="utf-8").splitlines() if bf.exists() else []):
        m = ROW.match(line)
        if not m:
            if line.startswith("## ") and seen_table:
                break                                                 # only the first table
            continue
        seen_table = True
        if not (root / "strategies" / m["fam"]).is_dir() or m["fam"] in found:
            continue
        cells = {p: _cell(c.strip()) for p, c in zip(PERIODS, m["cells"].split("|"))}
        zero = [p for p in PERIODS[1:] if cells[p] and cells[p]["n"] == 0]
        ten = cells.get("10Y")
        if zero:
            found[m["fam"]] = f"v{m['v']}: 0 trades in {', '.join(zero)}: do the rules ever fire?"
        elif ten and ten["n"] < mt:
            found[m["fam"]] = f"v{m['v']}: {ten['n']} trades over 10Y (under {mt}): untestable, the rules are too narrow"
    out["strategies"] = sorted(found.items())
    from .formations.spec import files
    for p in files(root):
        d = _doc(p)
        res = d.get("results") or {}
        if not res or d.get("status") in ("untested", "testing", None):
            continue
        ev, bt = res.get("events"), res.get("backtest") or {}
        if ev is not None and int(ev) == 0:
            out["formations"].append((p.stem, "zero events: the detection or the session can't fire"))
        elif ev and bt.get("trades") is not None and int(bt["trades"]) == 0:
            out["formations"].append((p.stem, f"{ev} events but 0 trades in the mini-backtest"))
        elif res.get("excess_r") is not None and bt.get("e_r") is not None:
            gap, cost = float(res["excess_r"]) - float(bt["e_r"]), float(bt.get("cost_atr") or 0)
            if gap > cost + FAR_APART:
                out["formations"].append((p.stem, f"the event study (excess {float(res['excess_r']):+.2f}) and the backtest "
                                                  f"({float(bt['e_r']):+.2f}R a trade) are {gap:.2f} apart, more than the "
                                                  f"costs ({cost:.2f}) explain"))
    return out


def _formation_numbers(root: Path, fid: str, why: str) -> str:
    res = _doc(_fpath(root, fid)).get("results") or {}
    bt = res.get("backtest") or {}
    bits = [why]
    if res.get("events"):
        bits.append(f"{int(res['events']):,} events")
    if res.get("excess_r") is not None:
        bits.append(f"excess {float(res['excess_r']):+.2f} R")
    if bt.get("e_r") is not None and bt.get("trades"):
        bits.append(f"as a trade {float(bt['e_r']):+.2f}R after costs on {int(bt['trades']):,}")
    return "; ".join(bits)


def _recent(root: Path, days: int, today: date) -> list[str]:
    out = []
    for folder in ("strategies", "formations"):
        p = Path(root) / folder / "archive" / "ARCHIVE.md"
        for ln in (p.read_text(encoding="utf-8").splitlines() if p.exists() else []):
            m = re.match(r"^- (\d{4}-\d{2}-\d{2}) ·", ln)
            if m and timedelta(0) <= today - date.fromisoformat(m[1]) <= timedelta(days=days) and "· restored" not in ln:
                out.append(f"- {'strategy' if folder == 'strategies' else 'formation'}: {ln[2:]}")
    return sorted(out, reverse=True)


def auto(root: Path, today: date | None = None) -> dict:
    """Apply suggest() (the module's docstring). Returns {"archived": [(kind, name, why)], "left": [(kind, name, why)],
    "broken": broken(), "s": suggest()}; results/ARCHIVE.md is rewritten when it changed."""
    root, today = Path(root), today or date.today()
    s = suggest(root, today)
    record_watch(root, s, today)
    bad = broken(root)
    bad_s, bad_f = dict(bad["strategies"]), dict(bad["formations"])
    pinned, iterating = _pinned(root), _iterating(root)
    archived, left = [], []
    for fam, why in s["strategies"]:
        if fam in bad_s:
            continue                                                  # listed as broken, not archived
        if fam in pinned or fam in iterating:
            left.append(("strategy", fam, f"{why} (but {'pinned' if fam in pinned else '# iterating'}: left)"))
            continue
        docs = [_doc(p) for p in sorted((root / "strategies" / fam).glob("v*.tsf.yaml"))]
        harvested, title, src = _harvested(root, fam, docs), _title(docs, fam), _source(docs)
        try:
            strategy(root, fam, why, today)
        except ArchiveError as e:
            left.append(("strategy", fam, f"could not archive: {e}"))
            continue
        if harvested:
            _intake_line(root, fam, "strategy", src, why, today)
        else:
            _failed_line(root, "strategy", fam, f"- **{title}** · strategy {fam} → archived: {why} ({today.isoformat()})")
        archived.append(("strategy", fam, why))
    for fid, why in s["formations"]:
        if fid in bad_f or fid.removesuffix("_wide") in bad_f:
            continue
        docs = [_doc(_fpath(root, fid))]
        harvested, title, src = _harvested(root, fid, docs), _title(docs, fid), _source(docs)
        numbers = _formation_numbers(root, fid, why)
        try:
            formation(root, fid, numbers, today)
        except ArchiveError as e:
            left.append(("formation", fid, f"could not archive: {e}"))
            continue
        if harvested:
            _intake_line(root, fid, "formation", src, numbers, today)
        elif not why.startswith("superseded"):                       # the wider copy's own line says how it ended
            _failed_line(root, "formation", fid, f"- **{title}** · formation {fid} → archived: {numbers} ({today.isoformat()})")
        archived.append(("formation", fid, numbers))
    after = suggest(root, today) if archived else s
    _write_report(root, today, archived, left, bad, after)
    return {"archived": archived, "left": left, "broken": bad, "s": after}


def _write_report(root: Path, today: date, archived, left, bad, s) -> None:
    """results/ARCHIVE.md: what the Lab moved, and what is left for the Executor to read."""
    lst = lambda rows: rows or ["- nothing"]                          # noqa: E731
    L = ["# Archive: what the Lab moved, what it left for the Executor", "",
         "Written by the Lab (src/tradelab/archive.py `auto`; CLAUDE.md task F). It archives what the rule lists by itself; "
         "this page is what is left to read.", "",
         "## Archived in the last pass", *lst([f"- {k} **{n}**: {w}" for k, n, w in archived]), "",
         "## Archived in the last 14 days (the ARCHIVE.md files in strategies/archive and formations/archive)",
         *lst(_recent(root, 14, today)), "",
         "## Looks broken, not failed (never archived: a fix, or the Inventor)",
         *lst([f"- strategy **{n}**: {w}" for n, w in bad["strategies"]]
              + [f"- formation **{n}**: {w}" for n, w in bad["formations"]]), "",
         "## The rule says archive, but left (pinned, `# iterating`, or trading on the demo: the owner decides)",
         *lst([f"- {k} **{n}**: {w}" for k, n, w in left] + [f"- strategy **{n}**: {w}" for n, w in s["owner"]]), "",
         "## With the Inventor (works now or overall, not both; archived after 7 days without a new version)",
         *lst([f"- **{n}**: {w}" for n, w in s["watch"]]), "",
         "## Formations inconclusive on the full period (a strategy test, or archive)",
         *lst([f"- **{n}**: {w}" for n, w in s["watch_formations"]]), ""]
    text = "\n".join(L)
    p = Path(root) / REPORT_FILE
    if not p.exists() or p.read_text(encoding="utf-8") != text:
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text, encoding="utf-8")
