"""Write a winner as strategies/<family>/v<N+1>.tsf.yaml (docs/EVOLUTION.md §4 step 5, §5).

Only meta.version, meta.created, meta.lineage and the changed values differ from the parent. The file must
pass `tradelab validate` (strategy.validate) or it is removed again; then one line goes to the family's
CHANGELOG.md. The new version trades on the demo as a challenger at once (the Trader's bundle takes every
version that isn't pruned), and the backfill queues it first.
"""
from __future__ import annotations

from datetime import datetime
from pathlib import Path

import yaml

from ..strategy.spec import load
from ..strategy.validate import validate_file
from . import variants as V


def _n(x, d: int = 3):
    return None if x is None else round(float(x), d)


def document(parent: dict, s: dict, fin: dict, version: int, now: datetime) -> dict:
    doc = V.apply(parent, fin["changes"])
    meta = doc.setdefault("meta", {})
    meta["version"] = version
    meta["created"] = now.date()
    p, o = s["parent_is"], s["oos"]
    meta["lineage"] = {
        "parent": s["parent"], "origin": "lab", "created": now.strftime("%Y-%m-%dT%H:%MZ"),
        "changes": fin["changes"],
        "evidence": {
            "finding_ids": [fin.get("id")], "search": s["id"],
            "why": f"IS d={fin['d']:+.2f}R p={fin['p']:.2g} n={fin['n']} (decide.evolver_finding: online FDR over "
                   "every variant tried in the family)",
            "window": {"is": [s["window"]["start"][:10], s["window"]["oos"][:10]],
                       "oos": [s["window"]["oos"][:10], s["window"]["end"][:10]]},
            "is": {"n": p["n"], "E": _n(p["e"]), "pf": _n(p["pf"])},
            "oos": {"n": o["n"], "E_parent": _n(o["e_parent"]), "E_new": _n(o["e_new"]), "dd_new": _n(-o["dd_new"], 2)},
        },
    }
    return doc


def write_version(root: Path, s: dict, fin: dict, version: int, now: datetime) -> str:
    root = Path(root)
    parent = load(root / s["path"])
    doc = document(parent, s, fin, version, now)
    fam = s["family"]
    path = root / "strategies" / fam / f"v{version}.tsf.yaml"
    if path.exists():
        raise ValueError(f"{path.name} exists already")
    head = (f"# Written by the evolver ({s['id']}, {now:%Y-%m-%d %H:%M} UTC) from {s['parent']}: "
            f"{V.label(fin['changes'])}.\n# Its evidence is under meta.lineage; docs/EVOLUTION.md.\n")
    body = yaml.safe_dump(doc, sort_keys=False, default_flow_style=None, width=110, allow_unicode=True)
    path.write_text(head + body, encoding="utf-8", newline="\n")
    rep = validate_file(path, root=root)
    if not rep.ok:
        path.unlink(missing_ok=True)
        raise ValueError("; ".join(str(e) for e in rep.errors)[:300])
    log = root / "strategies" / fam / "CHANGELOG.md"
    line = (f"- {now:%Y-%m-%d} v{version} (lab, from {s['parent']}): {V.label(fin['changes'])} · "
            f"IS d {fin['d']:+.2f}R p={fin['p']:.2g} · OOS E {s['oos']['e_parent']:+.2f}→{s['oos']['e_new']:+.2f}R "
            f"n={s['oos']['n']} · {s['id']}\n")
    text = log.read_text(encoding="utf-8") if log.exists() else f"# {fam}: changes\n\n"
    log.write_text(text + line, encoding="utf-8", newline="\n")
    return path.relative_to(root).as_posix()
