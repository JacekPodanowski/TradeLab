"""Run only the tests that your change can reach, in parallel (CLAUDE.md -> Rules of work 10).

    python scripts/test_changed.py            # what differs from origin/main + uncommitted + untracked files
    python scripts/test_changed.py --list     # only print the test files and why, run nothing
    python scripts/test_changed.py --fast     # also skip the slow tests (tests/slow_tests.txt): a quick loop, not the check before a commit
    python scripts/test_changed.py --full     # the whole suite, in parallel
    python scripts/test_changed.py --base HEAD~1 -- -k foo     # another base; everything after `--` goes to pytest

How a changed file maps to tests:
  * src/tradelab/x/y.py   -> every test that imports x.y or any module that (transitively) imports it, found from the
                             real imports (ast), so a change in a foundation module (strategy/expr, backtest, ...) reaches
                             exactly the tests that use it, and an evolver change leaves the dashboard tests alone.
  * tests/**/test_*.py    -> itself; tests/conftest.py, pyproject.toml, tests/requirements.txt -> the full suite.
  * strategies/**         -> the strategy-file, engine, config and backtest tests (+ run `tradelab validate`).
  * formations/**         -> the formation and config tests.     * control/** config/** -> the config, cost and backtest tests.
  * dashboard templates/static -> tests/dashboard.     * docs, *.md, results/, research/, knowledge/, data/ -> no tests.
Anything under src/ or tests/ it cannot place -> the full suite (never silently nothing).
"""
from __future__ import annotations

import argparse
import ast
import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
TESTS = ROOT / "tests"

FULL_TRIGGERS = {"pyproject.toml", "tests/conftest.py", "tests/requirements.txt", "tests/__init__.py"}
# non-code areas -> test files (relative to tests/); the strategy edit also asks for `tradelab validate`
AREAS = [
    ("strategies/", ["unit/test_strategy_files.py", "unit/test_strategy_engine.py", "unit/test_strategy_params.py", "unit/test_config_files.py", "unit/test_backtest.py"]),
    ("formations/", ["unit/test_formations.py", "unit/test_config_files.py", "unit/test_formationer.py"]),
    ("control/", ["unit/test_config_files.py", "unit/test_backtest_costs.py"]),
    ("config/", ["unit/test_config_files.py", "unit/test_backtest_costs.py", "unit/test_backtest.py", "unit/test_trading.py"]),
    ("src/tradelab/dashboard/templates/", ["dashboard"]),
    ("src/tradelab/dashboard/static/", ["dashboard"]),
    ("src/tradelab/dashboard/fixtures/", ["dashboard"]),
    ("deploy/", ["unit/test_trader_autodeploy.py"]),
    ("scripts/trader_autodeploy.py", ["unit/test_trader_autodeploy.py"]),
    ("scripts/lab_watchdog.py", ["unit/test_lab_watchdog.py"]),
    ("scripts/brain_gate.py", ["unit/test_brain_gate.py"]),
]
NO_TESTS = ("docs/", "results/", "research/", "knowledge/", "data/", "Z_Communication/", "agent/", "archive/", ".github/")


def git(*args: str) -> list[str]:
    out = subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True).stdout
    return [ln.strip().strip('"') for ln in out.splitlines() if ln.strip()]


def changed_files(base: str) -> list[str]:
    files = set(git("diff", "--name-only", base)) if base else set()
    files |= set(git("diff", "--name-only", "HEAD"))
    files |= set(git("ls-files", "--others", "--exclude-standard"))
    return sorted(f for f in files if (ROOT / f).exists() or f.startswith(("src/", "tests/")))


def module_name(path: Path) -> str:
    rel = path.relative_to(SRC).with_suffix("")
    parts = list(rel.parts)
    if parts[-1] == "__init__":
        parts.pop()
    return ".".join(parts)


def imports_of(path: Path, own: str, known: set[str], is_pkg: bool) -> set[str]:
    """tradelab modules this file imports (any depth: lazy imports inside functions count)."""
    try:
        tree = ast.parse(path.read_text(encoding="utf-8"))
    except (SyntaxError, UnicodeDecodeError):
        return set()
    found: set[str] = set()

    def add(name: str) -> None:
        while name:
            if name in known:
                found.add(name)
                return
            name = name.rpartition(".")[0]

    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for a in node.names:
                add(a.name)
        elif isinstance(node, ast.ImportFrom):
            base = node.module or ""
            if node.level:
                pkg = own.split(".") if is_pkg else own.split(".")[:-1]
                pkg = pkg[: len(pkg) - (node.level - 1)] if node.level > 1 else pkg
                base = ".".join(pkg + ([base] if base else []))
            for a in node.names:
                if f"{base}.{a.name}" in known:
                    add(f"{base}.{a.name}")  # `from pkg import module`
                else:
                    add(base)  # `from module import name`
    # `-m tradelab.x.y`, "tradelab.x" in strings / subprocess calls
    for m in re.finditer(r"tradelab\.[\w.]+", path.read_text(encoding="utf-8", errors="ignore")):
        add(m.group(0).rstrip("."))
    return found


def build_graph() -> tuple[dict[str, set[str]], dict[Path, set[str]]]:
    files = {module_name(p): p for p in (SRC / "tradelab").rglob("*.py")}
    known = set(files)
    reverse: dict[str, set[str]] = {m: set() for m in known}
    for mod, p in files.items():
        for dep in imports_of(p, mod, known, p.name == "__init__.py"):
            if dep != mod and not mod.startswith(dep + "."):  # a package __init__ is not "importing" its submodules' users
                reverse[dep].add(mod)
    tests: dict[Path, set[str]] = {}
    for t in TESTS.rglob("test_*.py"):
        tests[t] = imports_of(t, "tests." + t.stem, known, False)
    return reverse, tests


DEPTH = 2  # importers of the changed module, and their importers; deeper only reaches thin glue (cli, dashboard.app, worker)


def dependents(changed: set[str], reverse: dict[str, set[str]], depth: int = 0) -> set[str]:
    """The changed modules and everything that imports them, up to `depth` steps (negative = all the way)."""
    seen, front = set(changed), set(changed)
    while front:
        front = {up for m in front for up in reverse.get(m, ())} - seen
        seen |= front
        depth -= 1
        if depth == 0:
            break
    return seen


def select(files: list[str], depth: int = DEPTH) -> tuple[dict[str, str] | None, bool]:
    """-> ({test path: reason}, run `tradelab validate`) ; None = the full suite."""
    reverse, tests = build_graph()
    picked: dict[str, str] = {}
    validate = False
    for f in files:
        if f in FULL_TRIGGERS:
            return None, validate
        if f.startswith("tests/"):
            if f.endswith(".py") and Path(f).name.startswith("test_"):
                picked.setdefault(f, "edited")
            elif f.endswith(".py"):  # conftest / helper in a tests folder: that folder's tests
                folder = (ROOT / f).parent
                for t in tests:
                    if folder in t.parents:
                        picked.setdefault(t.relative_to(ROOT).as_posix(), f"helper {f}")
            continue
        area = next((a for a in AREAS if f.startswith(a[0])), None)
        if area:
            validate = validate or f.startswith("strategies/")
            for rel in area[1]:
                target = TESTS / rel
                for t in ([target] if target.is_file() else sorted(target.glob("test_*.py"))):
                    picked.setdefault(t.relative_to(ROOT).as_posix(), f"{f.split('/')[0]}/ changed")
            continue
        if f.startswith("src/tradelab/") and f.endswith(".py"):
            mod = module_name(ROOT / f)
            hit = dependents({mod}, reverse, depth)
            n0 = len(picked)
            for t, deps in tests.items():
                if deps & hit:
                    picked.setdefault(t.relative_to(ROOT).as_posix(), f"imports {mod.removeprefix('tradelab.')}")
            if len(picked) == n0 and not any(r.endswith(f"imports {mod.removeprefix('tradelab.')}") for r in picked.values()):
                print(f"  note: no test imports {mod} (or anything that uses it)", file=sys.stderr)
            continue
        if f.startswith(NO_TESTS) or f.endswith(".md") or not f.startswith(("src/", "tests/")):
            continue
        return None, validate  # a file under src/ it cannot place
    return picked, validate


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--base", default="origin/main", help="compare with this ref (default origin/main; '' = only uncommitted files)")
    ap.add_argument("--list", action="store_true", help="print the selected test files and why, run nothing")
    ap.add_argument("--fast", action="store_true", help="skip the slow tests (a quick loop, not the check before a commit)")
    ap.add_argument("--full", action="store_true", help="the whole suite, in parallel")
    ap.add_argument("--depth", type=int, default=DEPTH, help=f"import steps from a changed module to its tests (default {DEPTH}; -1 = all the way)")
    ap.add_argument("-n", default="auto", help="workers (default auto; 0 = no xdist)")
    ap.add_argument("pytest_args", nargs="*", help="after `--`: passed to pytest")
    a = ap.parse_args()

    files = changed_files(a.base)
    picked, validate = (None, False) if a.full else select(files, a.depth if a.depth > 0 else -1)
    if picked is None:
        print("selected: the FULL suite" + ("" if a.full else " (a file that reaches everything changed)"))
        targets: list[str] = []
    elif not picked:
        print("selected: no tests (changed files reach none)" + (": " + ", ".join(files[:8]) if files else ""))
        if not validate:
            return 0
        targets = []
    else:
        print(f"selected: {len(picked)} test file(s) from {len(files)} changed file(s)")
        for t, why in sorted(picked.items()):
            print(f"  {t}  <- {why}")
        targets = sorted(picked)
    if a.list:
        return 0

    code = 0
    if validate:
        exe = ROOT / ".venv" / ("Scripts" if os.name == "nt" else "bin") / "tradelab"
        print("\n$ tradelab validate")
        code = subprocess.run([str(exe) if exe.exists() else "tradelab", "validate"], cwd=ROOT).returncode
    if picked is not None and not picked:
        return code
    cmd = [sys.executable, "-m", "pytest", "-q", *targets]
    workers = a.n
    if workers != "0" and (picked is None or len(targets) > 1 or any(Path(t).name in {"test_climb.py", "test_backfill.py"} for t in targets)):
        cmd += ["-n", workers, "--dist", "load"]
    if a.fast:
        cmd.append("--fast")
    cmd += a.pytest_args
    print("\n$ " + " ".join(cmd))
    return subprocess.run(cmd, cwd=ROOT).returncode or code


if __name__ == "__main__":
    sys.exit(main())
