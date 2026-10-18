"""Where our strategies come from, and which sources pay (`tradelab research sources`; the Developer, 2026-10-15).

Every family, live or archived, is credited to the source of its first version (its lowest vN file's meta):
`lineage.origin: harvester` → the free agents, `formation` → a formation's good verdict, `evolver` → the evolver;
otherwise `meta.author` (inventor, executor or the old manager, researcher, jacek → the owner's sessions). Per source it counts how far
its families got on the analyzer's whole-version rows (results/data/backtests.csv, `ALL`): reached 100 trades over
10Y, a positive 10Y mean, a 10Y interval above 0, the 3Y and 10Y intervals both above 0, and on the demo
(control/portfolio.yaml `enabled: true`). A family counts by its best version (the highest 10Y mean among those with
≥ 100 trades), so later versions written by the Inventor or the evolver are credited to the source of the idea.

The answer is for steering effort (more topics where harvests survive, more inventions where they pay), never a
verdict on a strategy: nothing is chosen here, so it adds no trial to the evidence ledger. Read only: strategies/
(and strategies/archive/), control/portfolio.yaml, results/data/backtests.csv; it answers anywhere `main` is.

    families(root, min_trades) -> {family: {source, versions, archived, demo, best}}
    table(fams, min_trades) -> {source: {count name: n, ...}}
    report(root, min_trades) -> str     the markdown the command prints
"""
from __future__ import annotations

import csv
import re
from pathlib import Path

import yaml

VERSION = re.compile(r"^v(\d+)\.tsf\.ya?ml$")
SOURCES = {"harvester": "free agents (harvested)", "formation": "formations", "evolver": "evolver",
           "inventor": "Inventor", "manager": "Executor", "executor": "Executor", "researcher": "Researcher", "jacek": "owner's sessions"}
COLUMNS = ("families", "versions", "archived", "10Y ≥ 100 trades", "10Y > 0", "10Y interval > 0",
           "3Y and 10Y interval > 0", "on the demo")


def _meta(path: Path) -> dict:
    try:
        doc = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    except (OSError, yaml.YAMLError):
        return {}
    return doc.get("meta") or {} if isinstance(doc, dict) else {}


def source(meta: dict) -> str:
    origin = str((meta.get("lineage") or {}).get("origin") or "").lower()
    if origin in ("harvester", "formation", "evolver"):
        return SOURCES[origin]
    author = str(meta.get("author") or "").lower()
    return SOURCES.get(author, author or "unknown")


def _num(x) -> float | None:
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


def _rows(root: Path) -> dict[str, dict[str, dict]]:
    """{family@vN: {period: the ALL row}} from results/data/backtests.csv."""
    path = root / "results" / "data" / "backtests.csv"
    out: dict[str, dict[str, dict]] = {}
    if not path.is_file():
        return out
    with path.open(encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f):
            if r.get("symbol") == "ALL" and r.get("tf") == "ALL":
                out.setdefault(r["variant"], {})[r["period"]] = {
                    "n": int(_num(r.get("n")) or 0), "e": _num(r.get("e")), "lo": _num(r.get("ci_lo"))}
    return out


def families(root: Path, min_trades: int = 100) -> dict[str, dict]:
    portfolio = {}
    try:
        portfolio = (yaml.safe_load((root / "control" / "portfolio.yaml").read_text(encoding="utf-8")) or {})
    except (OSError, yaml.YAMLError):
        pass
    enabled = {k for k, v in (portfolio.get("families") or {}).items() if isinstance(v, dict) and v.get("enabled")}
    rows = _rows(root)
    out: dict[str, dict] = {}
    for folder, archived in ((root / "strategies", False), (root / "strategies" / "archive", True)):
        if not folder.is_dir():
            continue
        for fam_dir in sorted(p for p in folder.iterdir() if p.is_dir()):
            vs = sorted((int(m.group(1)), p) for p in fam_dir.iterdir() if (m := VERSION.match(p.name)))
            if not vs or fam_dir.name in out:
                continue
            fam = fam_dir.name
            tried = [{"version": v, **rows[f"{fam}@v{v}"]} for v, _ in vs
                     if (rows.get(f"{fam}@v{v}") or {}).get("10Y", {}).get("e") is not None]
            best = max(tried, key=lambda b: (b["10Y"]["n"] >= min_trades, b["10Y"]["e"]), default=None)
            out[fam] = {"source": source(_meta(vs[0][1])), "versions": len(vs), "archived": archived,
                        "demo": fam in enabled and not archived, "best": best}
    return out


def _reached(best: dict | None, period: str, min_trades: int) -> dict | None:
    row = (best or {}).get(period)
    return row if row and row["n"] >= min_trades and row["e"] is not None else None


def table(fams: dict[str, dict], min_trades: int = 100) -> dict[str, dict[str, int]]:
    out: dict[str, dict[str, int]] = {}
    for f in fams.values():
        t = out.setdefault(f["source"], dict.fromkeys(COLUMNS, 0))
        t["families"] += 1
        t["versions"] += f["versions"]
        t["archived"] += f["archived"]
        t["on the demo"] += f["demo"]
        ten = _reached(f["best"], "10Y", min_trades)
        three = _reached(f["best"], "3Y", min_trades)
        if not ten:
            continue
        t["10Y ≥ 100 trades"] += 1
        t["10Y > 0"] += ten["e"] > 0
        up10 = ten["lo"] is not None and ten["lo"] > 0
        t["10Y interval > 0"] += up10
        t["3Y and 10Y interval > 0"] += bool(up10 and three and three["lo"] is not None and three["lo"] > 0)
    return out


def report(root: Path, min_trades: int = 100) -> str:
    fams = families(root, min_trades)
    tab = table(fams, min_trades)
    order = sorted(tab, key=lambda s: (-tab[s]["3Y and 10Y interval > 0"], -tab[s]["10Y interval > 0"], s))
    lines = ["# Sources: where our strategies come from, and how far they get", "",
             f"Every family (live and archived) by the source of its first version; a family counts by its best "
             f"version on the analyzer's whole-version rows (≥ {min_trades} trades for every column after "
             f"`archived`). For steering effort, never a verdict on a strategy.", "",
             "| source | " + " | ".join(COLUMNS) + " |", "|---" * (len(COLUMNS) + 1) + "|"]
    total = dict.fromkeys(COLUMNS, 0)
    for s in order:
        lines.append(f"| {s} | " + " | ".join(str(tab[s][c]) for c in COLUMNS) + " |")
        for c in COLUMNS:
            total[c] += tab[s][c]
    lines.append("| **all** | " + " | ".join(f"**{total[c]}**" for c in COLUMNS) + " |")
    good = sorted((f["source"], fam, f["best"]["version"]) for fam, f in fams.items()
                  if (ten := _reached(f["best"], "10Y", min_trades)) and ten["lo"] is not None and ten["lo"] > 0)
    if good:
        lines += ["", "**10Y interval above 0** (best version):"]
        for s in order:
            names = [f"{fam}@v{v}" for src, fam, v in good if src == s]
            if names:
                lines.append(f"- {s}: " + ", ".join(names))
    return "\n".join(lines) + "\n"
