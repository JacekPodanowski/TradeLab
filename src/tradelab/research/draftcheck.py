"""The free agents' own draft check (T-65): `python -m tradelab.research.draftcheck <file> [...]` in their container.

The harvester container mounts TradeLab's source read-only (/app/src) but never the repo, so the validator gets a
throwaway root: our symbols (from brief/costs.md's table, the only list the agents have) mapped to themselves. A
strategy is validated as `tradelab validate` does it, a formation as the Formationer compiles it (the same checks
the Lab's import runs, research/intake.py). Errors make the exit code 1; warnings are printed but pass.
"""
from __future__ import annotations

import re
import sys
import tempfile
from pathlib import Path

import yaml

ROW = re.compile(r"^\|\s*([A-Z0-9]{3,12})\s*\|")


def symbols(work: Path) -> list[str]:
    """Our symbols: the first column of brief/costs.md's table (WebHarvester), or control/symbols.yaml's active
    list when run in TradeLab itself (the Executor checking a formation it wrote)."""
    p = Path(work) / "brief" / "costs.md"
    try:
        lines = p.read_text(encoding="utf-8").splitlines()
    except OSError:
        try:
            doc = yaml.safe_load((Path(work) / "control" / "symbols.yaml").read_text(encoding="utf-8")) or {}
        except (OSError, yaml.YAMLError):
            return []
        return [str(x) for x in doc.get("active") or []]
    return [m[1] for ln in lines if (m := ROW.match(ln)) and m[1] != "symbol"]


def _root(tmp: Path, syms: list[str]) -> Path:
    (tmp / "config" / "brokers").mkdir(parents=True)
    (tmp / "config" / "symbol_groups.yaml").write_text(yaml.safe_dump({"groups": {"ours": {"symbols": syms}}}),
                                                       encoding="utf-8")
    (tmp / "config" / "brokers" / "ours.yaml").write_text(yaml.safe_dump({"symbols": {s: s for s in syms}}),
                                                          encoding="utf-8")
    return tmp


def check(path: Path, work: Path) -> tuple[list[str], list[str]]:
    """(errors, warnings) for one draft file."""
    from ..strategy.validate import validate_file
    from .harvester import _check_formation
    path = Path(path)
    try:
        doc = yaml.safe_load(path.read_text(encoding="utf-8"))
    except (OSError, yaml.YAMLError) as e:
        return [f"can't read it: {str(e).splitlines()[0]}"], []
    if not isinstance(doc, dict):
        return ["not a YAML mapping"], []
    syms = symbols(work)
    if not syms:
        return ["no symbol list: brief/costs.md is missing"], []
    with tempfile.TemporaryDirectory() as t:
        root = _root(Path(t), syms)
        if "detect" in doc or "claim" in doc or path.parent.name == "formations":
            return [str(e) for e in _check_formation(doc, root)], []
        errs = ["has a python: block: TradeLab never imports one automatically; write the rules with the "
                "vocabulary, or in words"] if doc.get("python") else []
        name = str((doc.get("meta") or {}).get("id") or path.parent.name)
        p = root / "strategies" / name / "v1.tsf.yaml"
        p.parent.mkdir(parents=True)
        p.write_text(path.read_text(encoding="utf-8"), encoding="utf-8")
        rep = validate_file(p, root=root)
        errs += [str(i).strip() for i in rep.errors] + [str(i).strip() for i in rep.issues if i.code == "W_PRICE_CONSTANT"]
        warns = [str(i).strip() for i in rep.issues
                 if i.level == "warning" and i.code not in ("W_DATA", "W_PRICE_CONSTANT")]
        return errs, warns


def id_taken(path: Path, work: Path) -> str | None:
    """A formation or job file new here whose path origin/main already holds (T-183), else None."""
    from ..strategy.validate import taken_on_main
    try:
        rel = Path(path).resolve().relative_to(Path(work).resolve()).as_posix()
    except ValueError:
        return None
    if not rel.startswith(("formations/", "control/jobs/")):
        return None
    return f"{rel} exists on main: pick another id" if taken_on_main(Path(work), rel) else None


def main(argv: list[str]) -> int:
    if not argv:
        print("usage: python -m tradelab.research.draftcheck strategies/<family>/v1.tsf.yaml formations/<id>.yaml ...")
        return 2
    work = Path.cwd()
    bad = 0
    for a in argv:
        errs, warns = check(Path(a), work)
        errs += [t] if (t := id_taken(Path(a), work)) else []
        if errs:
            bad += 1
            print(f"FIX  {a}: {len(errs)} error(s)")
            for e in errs:
                print(f"     {e}")
        else:
            print(f"OK   {a}")
        for w in warns:
            print(f"     {w}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
