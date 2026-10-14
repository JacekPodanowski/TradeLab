"""Write what the evolver makes (docs/EVOLUTION.md §4, §5).

    write_evolved     the climb's pick (climb.py, T-69) as strategies/<family>/v<N+1>.tsf.yaml: the base version
                      with every change of the chain, `lineage.origin: evolver`, the train and check numbers. It must
                      pass `tradelab validate` (strategy.validate) or it is removed again; then a line in the
                      family's CHANGELOG.md. The backfill, the placebo and stress jobs and the switch rule take it from
                      there (the Trader's bundle takes only proven versions).
    write_evolution   one evolution of a chain, for reading only: results/evolutions/<family>_v<N>_e<k>.tsf.yaml
                      (never loaded, backfilled or traded: those read strategies/ only)
    write_handover    the general family's next version without a symbol its adjusted family won (lifecycle.py)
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


def _nums(q: dict | None) -> dict | None:
    return None if not q else {"n": q.get("n"), "total_r": _n(q.get("total"), 2), "r_per_trade": _n(q.get("mean")),
                               **({"score": _n(q["score"])} if q.get("score") is not None else {})}


def evolved(root: Path, s: dict, vid: str, version, now: datetime, origin: str = "evolver") -> dict:
    """The base document with the chain's changes up to `vid`, its lineage and evidence."""
    v = s["variants"][vid]
    doc = V.apply(load(Path(root) / s["path"]), v["changes"])
    meta = doc.setdefault("meta", {})
    meta["version"] = version
    meta["created"] = now.date()
    w = s["window"]
    train = next((r.get("after") for r in s["rounds"] if r.get("vid") == vid), None)
    meta["lineage"] = {
        "parent": s["parent"], "origin": origin, "created": now.strftime("%Y-%m-%dT%H:%MZ"), "changes": v["changes"],
        "evidence": {
            "chain": s["id"], "evolution": v.get("evolution"),
            "why": "the climb (T-69): each step better than the one before on train (decide.climb_better: by the "
                   "swing score since T-120), the pick at least the base's score with a total above 0 on check "
                   "(decide.climb_check)" if s.get("objective", "score") == "score" else
                   "the climb (T-69): each step better than the one before on train (decide.climb_better_total), the "
                   "pick at least the base's total and R a trade on check (decide.climb_check)",
            "steps": [r["change"] for r in s["rounds"] if r.get("kept") and r.get("change")][:v.get("evolution") or 0],
            "window": {"train": [w["train"][0][:10], w["train"][1][:10]], "check": [w["check"][0][:10], w["check"][1][:10]]},
            "train": {"base": _nums(s.get("base_train")), "new": _nums(train)},
            "check": {"base": _nums((s.get("checks") or {}).get("P")), "new": _nums((s.get("checks") or {}).get(vid))},
            **({"noise": {k: s["noise_test"].get(k) for k in ("gain", "k", "paths", "p", "alpha")}}
               if s.get("noise_test") else {}),                  # T-82: the noise test it passed
            **({"invented": inv} if (inv := [V.label([c]) for c in v["changes"] if c.get("invented")]) else {}),
        },
    }
    return doc


def write_evolved(root: Path, s: dict, vid: str, version: int, now: datetime) -> str:
    root = Path(root)
    fam = s["family"]
    path = root / "strategies" / fam / f"v{version}.tsf.yaml"
    if path.exists():
        raise ValueError(f"{path.name} exists already")
    doc = evolved(root, s, vid, version, now)
    label = V.label(s["variants"][vid]["changes"])
    _validated(root, path, doc, f"# Written by the evolver's climb ({s['id']}, {now:%Y-%m-%d %H:%M} UTC) from "
                                f"{s['parent']}: {label}.\n# Its evidence is under meta.lineage; results/EVOLUTIONS.md.\n")
    ev = doc["meta"]["lineage"]["evidence"]
    tr, ck = ev["train"], ev["check"]
    _changelog(root, fam, f"- {now:%Y-%m-%d} v{version} (evolver, from {s['parent']}, e{ev['evolution']}): {label} · "
                          f"train {tr['base']['total_r']:+.1f}→{tr['new']['total_r']:+.1f}R · check "
                          f"{ck['base']['total_r']:+.1f}→{ck['new']['total_r']:+.1f}R on {ck['new']['n']} · {s['id']}\n")
    return path.relative_to(root).as_posix()


def write_evolution(root: Path, s: dict, vid: str, k: int, now: datetime) -> str:
    root = Path(root)
    fam, ver = s["parent"].split("@v")
    path = root / "results" / "evolutions" / f"{fam}_v{ver}_e{k}.tsf.yaml"
    doc = evolved(root, s, vid, f"{ver}e{k}", now)
    body = yaml.safe_dump(doc, sort_keys=False, default_flow_style=None, width=110, allow_unicode=True)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(f"# Evolution e{k} of {s['parent']} ({s['id']}): for reading only, never loaded, backfilled or "
                    f"traded.\n# The chain's version, if any, is in strategies/{fam}/; results/EVOLUTIONS.md.\n" + body,
                    encoding="utf-8", newline="\n")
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
