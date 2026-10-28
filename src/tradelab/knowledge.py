"""`tradelab knowledge check`: every knowledge rule names its test, and its place matches the test's state
(knowledge/README.md).

worked.md holds only what is proven; the rules under test wait in under_test.md, and this check lists
them (so no hand-kept list goes stale). For each `### K-…` rule in knowledge/under_test.md and in worked.md,
the `**Tested by:**` line names `formation <id>` / `strategy <family>` / `job <id>` (a research job in control/jobs/)
for a market claim, or, for a fact our tools are built on (fills, swaps, the trading day), `test <test_name>` (a unit
test that applies it: `applied`) or `audit A-nn` (measured through research/TOOLS_AUDIT.md); or "test being built".
The check reports:
  missing   a rule without a Tested by line, or naming a test that doesn't exist anywhere
  prove     a rule under test whose formation is `confirmed`: move it to worked.md's Proven
  fail      a rule under test whose tests are all rejected or archived: one line in failed.md, out of its file
  stale     a Proven rule whose test is now archived or rejected
  build     rules still waiting for a test (PLAN.md)
  test      rules under test: each test and its state (needs_more_data, live, ...)

Results are written in by the tests themselves (owner, 2026-10-06): when a research job is answered or a formation
gets its verdict, `record_result` puts one line under the `Tested by` line of every rule that names it:
`**Result (job placebo-orb, 2026-10-07):** index_orb@v1 5Y: beats the placebo (p 0.012, 412 signals) → results/jobs/placebo-orb.md`,
replacing that test's earlier line. Moving a rule (to worked.md or failed.md) stays a decision (EXECUTOR.md).
"""
from __future__ import annotations

import fnmatch
import re
from datetime import date
from pathlib import Path

import yaml

BLOCK = re.compile(r"(?m)^(?=### K-)")
TESTED = re.compile(r"(?m)^\*\*Tested by:\*\*(.*)$")
REF = re.compile(r"\b(formation|strategy|test|audit|job) (test_\w+|A-\d+|[a-z0-9][a-z0-9_-]*)")
KIND_OK = {"formation": lambda n: not n.startswith(("test_", "A-")), "strategy": lambda n: not n.startswith(("test_", "A-")),
           "test": lambda n: n.startswith("test_"), "audit": lambda n: n.startswith("A-"),
           "job": lambda n: not n.startswith(("test_", "A-"))}
JOB_PATH = re.compile(r"control/jobs/([a-z0-9_*-]+)\.yaml")       # a rule may name its jobs by path (a * matches)
SKIP = {"README.md", "compendium.md", "worked.md", "failed.md"}   # compendium.md: the retired Researcher's report (frozen 2026-10-28), no rules


def _formation(root: Path, fid: str) -> str | None:
    """Its verdict status; an archived one keeps its verdict (an inconclusive one is not a rejection), and
    'archived' when the file has none. None when it doesn't exist."""
    p = root / "formations" / f"{fid}.yaml"
    if p.exists():
        return str((yaml.safe_load(p.read_text(encoding="utf-8")) or {}).get("status"))
    a = root / "formations" / "archive" / f"{fid}.yaml"
    if a.exists():
        return str((yaml.safe_load(a.read_text(encoding="utf-8")) or {}).get("status") or "archived")
    return None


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


def _job(root: Path, jid: str) -> str | None:
    """'answered' (results/jobs/<id>.md holds its answer), 'refused', 'waiting' (the file waits for the Lab), or
    'done' for a job whose file was removed after its answer; None when neither exists."""
    ans = root / "results" / "jobs" / f"{jid}.md"
    if ans.exists():
        return "refused" if "| REFUSED |" in ans.read_text(encoding="utf-8").split("\n", 1)[0] else "answered"
    return "waiting" if (root / "control" / "jobs" / f"{jid}.yaml").exists() else None


STATE = {"formation": _formation, "strategy": _strategy, "test": _test, "audit": _audit, "job": _job}


def _names(line: str, kind: str, name: str) -> bool:
    """Does a Tested by line name this test (`job placebo-orb`, or for a job its file, a * matching any part)?"""
    if any(k == kind and n == name for k, n in REF.findall(line)):
        return True
    return kind == "job" and any(fnmatch.fnmatchcase(name, pat) for pat in JOB_PATH.findall(line))


def record_result(root: Path, kind: str, name: str, text: str, link: str | None = None, day: str | None = None) -> list[str]:
    """Write a test's answer into every knowledge rule whose Tested by line names it (`kind` formation | job |
    strategy): one `**Result (<kind> <name>, <day>):** <text> → <link>` line under the Tested by line, replacing
    that test's earlier one. Returns the rules written. The rule stays where it is: moving it is a decision."""
    root = Path(root)
    day = day or f"{date.today()}"
    line = f"**Result ({kind} {name}, {day}):** {' '.join(text.split())}" + (f" → {link}" if link else "")
    mine = re.compile(rf"(?m)^\*\*Result \({re.escape(kind)} {re.escape(name)}, [^)]*\):\*\*.*\n?")
    done = []
    for f in sorted((root / "knowledge").glob("*.md")):
        if f.name in ("README.md", "failed.md", "compendium.md"):
            continue
        old = f.read_text(encoding="utf-8")
        parts = BLOCK.split(old)
        for i, block in enumerate(parts[1:], 1):
            m = TESTED.search(block)
            if not m or not _names(m[1], kind, name):
                continue
            block = mine.sub("", block)
            m = TESTED.search(block)
            nl = block.find("\n", m.end())
            at = len(block) if nl < 0 else nl + 1
            parts[i] = block[:at] + ("" if block[:at].endswith("\n") else "\n") + line + "\n" + block[at:]
            done.append(block.splitlines()[0][4:].strip())
        new = "".join(parts)
        if new != old:
            f.write_text(new, encoding="utf-8", newline="\n")
    return done


# a rule that claims something does NOT work ("no direction edge"): its test failing is what proves it
NEGATIVE = "**Kind:** negative"


def _rules(text: str) -> list[tuple[str, str]]:
    return [(b.splitlines()[0][4:].strip(), b) for b in BLOCK.split(text)[1:]]


def check(root: Path) -> dict[str, list[str]]:
    root = Path(root)
    out: dict[str, list[str]] = {"missing": [], "prove": [], "fail": [], "stale": [], "build": [], "test": [], "why": []}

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
            if NEGATIVE in block and all(s in ("rejected", "archived") for s in st):
                out["prove"].append(f"{title} ({f.name})")              # a negative rule: its test failing proves it
            elif "confirmed" in st:
                out["prove"].append(f"{title} ({f.name})")
            elif all(s in ("rejected", "archived") for s in st):
                out["fail"].append(f"{title} ({f.name})")
            elif "missing" not in st:                                # a missing test is reported as missing
                out["test"].append(f"{title} · {', '.join(states.named)} ({f.name})")
    comp = root / "knowledge" / "worked.md"
    if comp.exists():
        text = comp.read_text(encoding="utf-8")
        proven = text.split("## Proven", 1)[-1].split("\n## ", 1)[0] if "## Proven" in text else ""
        for title, block in _rules(proven):
            st = states(title, block)
            if st and NEGATIVE not in block and any(s in ("rejected", "archived") for s in st):
                out["stale"].append(title)
        # a version switch the Lab drafted (research/candidates.py): the Executor still owes the why and the lesson
        out["why"] = [b.splitlines()[0].strip() for b in text.split("\n#### ")[1:]
                      if "**Why it worked:** TODO" in b.split("\n## ")[0]]
    return out


# ---------------- every named test's current answer (the research coordinator, every 10 minutes) ----------------
def named_tests(root: Path) -> set[tuple[str, str]]:
    """(kind, name) of every formation, strategy and job a rule's Tested by line names (a job's path with `*`
    expanded over control/jobs/ and the answers in results/jobs/)."""
    root = Path(root)
    jobs = {p.stem for p in (root / "control" / "jobs").glob("*.yaml")} | \
           {p.stem for p in (root / "results" / "jobs").glob("*.md")}
    out = set()
    for f in sorted((root / "knowledge").glob("*.md")):
        if f.name in ("README.md", "failed.md", "compendium.md"):
            continue
        for m in TESTED.finditer(f.read_text(encoding="utf-8")):
            out |= {(k, n) for k, n in REF.findall(m[1]) if k in ("formation", "strategy", "job") and KIND_OK[k](n)}
            out |= {("job", j) for pat in JOB_PATH.findall(m[1]) for j in jobs if fnmatch.fnmatchcase(j, pat)}
    return out


def _formation_result(root: Path, fid: str) -> tuple[str, str, str] | None:
    for p in (root / "formations" / f"{fid}.yaml", root / "formations" / "archive" / f"{fid}.yaml"):
        if p.exists():
            f = yaml.safe_load(p.read_text(encoding="utf-8")) or {}
            res = f.get("results") or {}
            if f.get("status") in (None, "untested", "testing") or not res.get("tested"):
                return None
            where = " (archived)" if "archive" in p.parts else ""
            return f"{f['status']}{where}: {res.get('why', '')}", f"results/formations/{fid}.md", str(res["tested"])[:10]
    return None


_JOB_CACHE: dict[tuple, str] = {}


def _job_result(root: Path, data: Path, jid: str) -> tuple[str, str, str] | None:
    from .research import jobs as J
    rec = J.load_state(data).get(jid) or {}
    day = str(rec.get("finished_at") or "")[:10]
    if rec.get("state") == "refused":
        return f"refused: {rec.get('reason', '')}", f"results/jobs/{jid}.md", day
    path = root / "control" / "jobs" / f"{jid}.yaml"
    if rec.get("state") != "done" or not path.exists() or J.file_hash(path) != rec.get("hash"):
        return None                                    # not answered, or its file changed since (it runs again)
    key = (jid, rec.get("hash"), rec.get("finished_at"))
    if key not in _JOB_CACHE:
        _JOB_CACHE[key] = J.summary(root, J.parse(root, path), rec)
    return _JOB_CACHE[key], f"results/jobs/{jid}.md", day


def _strategy_result(grid: dict, cells: dict, fam: str) -> tuple[str, str, str] | None:
    """Each version's finished backfill periods: mean R per trade ±90%, trades (the pooled grid)."""
    parts, days = [], []
    for row in grid["rows"]:
        if row["family"] != fam:
            continue
        done = [f"{per} {p['mean_r']:+.3f} ±{p['ci_r']:.3f}R/tr, {p['trades']} trades" + (" n<100" if p["trades"] < 100 else "")
                for per, p in row["periods"].items()
                if p["done"] and p["done"] == p["cells"] - p["states"].get("skipped", 0) and p["mean_r"] is not None]
        if done:
            parts.append(f"v{row['version']} " + "; ".join(done))
    if not parts:
        return None
    days = [str(e.get("finished_at") or "")[:10] for k, e in cells.items() if k.startswith(f"{fam}@v") and e.get("state") == "done"]
    return " · ".join(parts), "results/BACKFILL.md", max(days) if days else f"{date.today()}"


def sync_results(root: Path, data: Path) -> list[str]:
    """The current answer of every test a rule names, written into the rules (record_result): formations' verdicts,
    research jobs' answers, strategies' finished backfill periods. A line changes only when its answer does (its
    date is the test's own). Returns the tests with an answer when a file changed, else []. The research
    coordinator runs it every 10 minutes; `tradelab knowledge results` by hand."""
    root, data = Path(root), Path(data)
    files = sorted((root / "knowledge").glob("*.md"))
    before = {f: f.read_text(encoding="utf-8") for f in files}
    grid = cells = None
    out = []
    for kind, name in sorted(named_tests(root)):
        try:
            if kind == "formation":
                r = _formation_result(root, name)
            elif kind == "job":
                r = _job_result(root, data, name)
            else:
                if grid is None:
                    from .research.backfill import Backfill, load_engine
                    bf = Backfill(root, data, None, load_engine())
                    grid, cells = bf.grid(), bf.state.get("cells") or {}
                r = _strategy_result(grid, cells, name)
        except Exception:                              # noqa: BLE001  one unreadable test never stops the others
            continue
        if r:
            record_result(root, kind, name, r[0], link=r[1], day=r[2])
            out.append(f"{kind} {name}")
    changed = [f.name for f in files if f.read_text(encoding="utf-8") != before[f]]
    return out if changed else []
