"""`tradelab knowledge check`: every knowledge rule names its test, and its place matches the test's state
(knowledge/README.md).

compendium.md holds only what is proven; the rules under test wait in under_test.md, and this check lists
them (so no hand-kept list goes stale). For each `### K-…` rule in knowledge/under_test.md and in compendium.md,
the `**Tested by:**` line names `formation <id>` / `strategy <family>` for a market claim, or, for a fact our
tools are built on (fills, swaps, the trading day), `test <test_name>` (a unit test that applies it: `applied`)
or `audit A-nn` (measured through research/TOOLS_AUDIT.md); or "test being built". The check reports:
  missing   a rule without a Tested by line, or naming a test that doesn't exist anywhere
  prove     a rule under test whose formation is `confirmed`: move it to compendium.md's Proven
  fail      a rule under test whose tests are all rejected or archived: one line in failed.md, out of its file
  stale     a Proven rule whose test is now archived or rejected
  build     rules still waiting for a test (PLAN.md)
  test      rules under test: each test and its state (needs_more_data, live, ...)
"""
from __future__ import annotations

import re
from pathlib import Path

import yaml

BLOCK = re.compile(r"(?m)^(?=### K-)")
TESTED = re.compile(r"(?m)^\*\*Tested by:\*\*(.*)$")
REF = re.compile(r"\b(formation|strategy|test|audit) (test_\w+|A-\d+|[a-z0-9_]+)")
KIND_OK = {"formation": lambda n: not n.startswith(("test_", "A-")), "strategy": lambda n: not n.startswith(("test_", "A-")),
           "test": lambda n: n.startswith("test_"), "audit": lambda n: n.startswith("A-")}
SKIP = {"README.md", "compendium.md", "failed.md"}


def _formation(root: Path, fid: str) -> str | None:
    """Its status, 'archived' when in formations/archive/, None when it doesn't exist."""
    p = root / "formations" / f"{fid}.yaml"
    if p.exists():
        return str((yaml.safe_load(p.read_text(encoding="utf-8")) or {}).get("status"))
    return "archived" if (root / "formations" / "archive" / f"{fid}.yaml").exists() else None


def _strategy(root: Path, fam: str) -> str | None:
    if (root / "strategies" / fam).is_dir():
        return "live"
    return "archived" if (root / "strategies" / "archive" / fam).is_dir() else None


def _test(root: Path, name: str) -> str | None:
    """'applied' when a unit test of that name exists (CI runs every test on every push)."""
    pat = re.compile(rf"(?m)^def {re.escape(name)}\(")
    for f in (root / "tests").rglob("test_*.py"):
        if pat.search(f.read_text(encoding="utf-8", errors="ignore")):
            return "applied"
    return None


def _audit(root: Path, aid: str) -> str | None:
    """The tools audit item's state: 'done' (a done line in its History), 'open' (a row in its table), None."""
    p = root / "research" / "TOOLS_AUDIT.md"
    if not p.exists():
        return None
    text = p.read_text(encoding="utf-8")
    if re.search(rf"(?m)^- [0-9-]+ · (?:[A-Z0-9-]+, )*{re.escape(aid)}\b[^\n]*?· done", text):
        return "done"
    return "open" if re.search(rf"(?m)^\| {re.escape(aid)} \|", text) else None


STATE = {"formation": _formation, "strategy": _strategy, "test": _test, "audit": _audit}


def _rules(text: str) -> list[tuple[str, str]]:
    return [(b.splitlines()[0][4:].strip(), b) for b in BLOCK.split(text)[1:]]


def check(root: Path) -> dict[str, list[str]]:
    root = Path(root)
    out: dict[str, list[str]] = {"missing": [], "prove": [], "fail": [], "stale": [], "build": [], "test": []}

    def states(title: str, block: str) -> list[str] | None:
        m = TESTED.search(block)
        if not m:
            out["missing"].append(f"{title}: no **Tested by:** line")
            return None
        if "being built" in m[1]:
            out["build"].append(title)
            return None
        refs = [(k, n) for k, n in REF.findall(m[1]) if KIND_OK[k](n)]
        if not refs:
            out["missing"].append(f"{title}: Tested by names no formation or strategy")
            return None
        st, named = [], []
        for kind, name in refs:
            s = STATE[kind](root, name)
            if s is None:
                out["missing"].append(f"{title}: {kind} {name} doesn't exist")
            st.append(s or "missing")
            named.append(f"{kind} {name} ({s or 'missing'})")
        states.named = named
        return st

    for f in sorted((root / "knowledge").glob("*.md")):
        if f.name in SKIP:
            continue
        for title, block in _rules(f.read_text(encoding="utf-8")):
            st = states(title, block)
            if not st:
                continue
            if "confirmed" in st:
                out["prove"].append(f"{title} ({f.name})")
            elif all(s in ("rejected", "archived") for s in st):
                out["fail"].append(f"{title} ({f.name})")
            elif "missing" not in st:                                # a missing test is reported as missing
                out["test"].append(f"{title} · {', '.join(states.named)} ({f.name})")
    comp = root / "knowledge" / "compendium.md"
    if comp.exists():
        text = comp.read_text(encoding="utf-8")
        proven = text.split("## Proven", 1)[-1].split("\n## ", 1)[0] if "## Proven" in text else ""
        for title, block in _rules(proven):
            st = states(title, block)
            if st and any(s in ("rejected", "archived") for s in st):
                out["stale"].append(title)
    return out
