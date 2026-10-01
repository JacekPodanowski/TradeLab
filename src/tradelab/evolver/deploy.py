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
    fav = sorted(k for k, v in (s.get("fit") or {}).items() if v == "FAV")
    if fav:                                                  # §4a snapshot, information only (the tracks that
        doc.setdefault("market", {})["favorites"] = fav      # skip go to market.avoid through a counted drop)
    elif "favorites" in (doc.get("market") or {}):
        doc["market"].pop("favorites")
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


def _validated(root: Path, path: Path, doc: dict, head: str) -> None:
    body = yaml.safe_dump(doc, sort_keys=False, default_flow_style=None, width=110, allow_unicode=True)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(head + body, encoding="utf-8", newline="\n")
    rep = validate_file(path, root=root)
    if not rep.ok:
        path.unlink(missing_ok=True)
        try:
            path.parent.rmdir()
        except OSError:
            pass
        raise ValueError("; ".join(str(e) for e in rep.errors)[:300])


def _changelog(root: Path, fam: str, line: str) -> None:
    log = root / "strategies" / fam / "CHANGELOG.md"
    text = log.read_text(encoding="utf-8") if log.exists() else f"# {fam}: changes\n\n"
    log.write_text(text + line, encoding="utf-8", newline="\n")


def write_adjusted(root: Path, s: dict, fin: dict, now: datetime) -> tuple[str, str]:
    """A specialize search's winner as a new adjusted family <family>_<symbol>/v1.tsf.yaml (docs/STRATEGY_FORMAT.md
    §3.1a): only that symbol, its overrides kept, `scope.type: adjusted`, `lineage.origin: specialize`. Returns
    (path, the new family)."""
    root = Path(root)
    fam, sym = s["family"], s["specialize"]
    new = f"{fam}_{sym.lower()}"
    path = root / "strategies" / new / "v1.tsf.yaml"
    if path.parent.exists():
        raise ValueError(f"strategies/{new}/ exists already")
    doc = document(load(root / s["path"]), s, fin, 1, now)
    m = doc.setdefault("market", {})
    m["symbols"] = [sym]
    for k in ("avoid", "favorites"):
        keep = [t for t in m.get(k) or [] if t.split("@")[0] == sym]
        if keep:
            m[k] = keep
        else:
            m.pop(k, None)
    if doc.get("overrides"):                                 # only what applies to this symbol
        doc["overrides"] = {k: v for k, v in doc["overrides"].items() if k.split("@")[0] in ("", sym)}
        if not doc["overrides"]:
            doc.pop("overrides")
    meta = doc["meta"]
    meta["id"] = new
    label = V.label(fin["changes"])
    meta["scope"] = {"type": "adjusted", "base": s["parent"], "adjusted_for": {"symbols": [sym]},
                     "why": f"Tuned on {sym} only ({s['id']}): {label} beat the general settings there out of sample."}
    rest = str(meta.get("description") or "").strip().splitlines()[1:]
    meta["description"] = "\n".join([f"[ADJUSTED: {sym} ({sym})] Based on {s['parent']}.", *rest])
    meta["tags"] = list(dict.fromkeys([*(meta.get("tags") or []), "adjusted"]))
    meta["lineage"]["origin"] = "specialize"
    head = (f"# Written by the evolver ({s['id']}, {now:%Y-%m-%d %H:%M} UTC): {s['parent']} specialized on {sym}: "
            f"{label}.\n# Its evidence is under meta.lineage; docs/EVOLUTION.md §4a.\n")
    _validated(root, path, doc, head)
    _changelog(root, new, f"- {now:%Y-%m-%d} v1 (specialize, from {s['parent']} on {sym}): {label} · IS d "
                          f"{fin['d']:+.2f}R p={fin['p']:.2g} · OOS E {s['oos']['e_parent']:+.2f}→{s['oos']['e_new']:+.2f}R "
                          f"n={s['oos']['n']} · {s['id']}\n")
    return path.relative_to(root).as_posix(), new


def write_handover(root: Path, fam: str, parent_path: Path, parent: str, sym: str, owner: str, why: str, version: int,
                   now: datetime) -> str:
    """The general family's next version without `sym`, which its adjusted family `owner` now trades better
    (docs/EVOLUTION.md §4a, handover). Counts as one change, like any drop."""
    root = Path(root)
    doc = load(parent_path)
    syms = list((doc.get("market") or {}).get("symbols") or [])
    if sym not in syms or len(syms) < 2:
        raise ValueError(f"{parent} doesn't trade {sym} next to another symbol")
    ch = [{"path": "market.symbols", "from": syms, "to": [x for x in syms if x != sym]}]
    doc = V.apply(doc, ch)
    m = doc["market"]
    for k in ("avoid", "favorites"):
        if m.get(k):
            m[k] = [t for t in m[k] if t.split("@")[0] != sym] or None
            if m[k] is None:
                m.pop(k)
    if doc.get("overrides"):
        doc["overrides"] = {k: v for k, v in doc["overrides"].items() if k.split("@")[0] != sym} or None
        if doc["overrides"] is None:
            doc.pop("overrides")
    first, *rest = str(doc["meta"].get("description") or "").strip().splitlines() or [""]
    if first.startswith("[GENERAL]"):
        first = "[GENERAL] Works on: " + ", ".join(m["symbols"]) + "."
    doc["meta"].update(version=version, created=now.date(), description="\n".join([first, *rest]),
                       lineage={"parent": parent, "origin": "lab", "created": now.strftime("%Y-%m-%dT%H:%MZ"),
                                "changes": ch, "evidence": {"why": f"handover: {owner} owns {sym}: {why}"}})
    path = root / "strategies" / fam / f"v{version}.tsf.yaml"
    if path.exists():
        raise ValueError(f"{path.name} exists already")
    _validated(root, path, doc, f"# Written by the evolver ({now:%Y-%m-%d %H:%M} UTC) from {parent}: {sym} handed over "
                                f"to {owner}.\n# docs/EVOLUTION.md §4a.\n")
    _changelog(root, fam, f"- {now:%Y-%m-%d} v{version} (lab, from {parent}): -{sym}, handed over to {owner} · {why}\n")
    return path.relative_to(root).as_posix()
