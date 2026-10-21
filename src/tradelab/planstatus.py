"""`tradelab plan status`: the Day plan's state in one table per bet (T-181).

The Inventor writes PLAN.md → `## Day plan · <date> (…) · budget N · Sent: n of N` every night, bets as `### Bet k · <title>`,
and the Executor builds the files each bet names (EXECUTOR.md Task A). This reads the plan and, for every
`strategies/<family>/vN.tsf.yaml`, `control/jobs/<id>.yaml` and `formations/<id>.yaml` it names, shows whether the file is built,
whether the Lab has answered (a strategy: its rows in results/data/backtests.csv; a job: results/jobs/<id>.md; a formation: its
`status:`) and the key numbers. It counts the named files added to git since the plan's date against `Sent:` (a difference is a
warning). Exit 0 when the plan parses, 2 when it doesn't. `parse` and `rows` are pure; `main` prints.
"""
from __future__ import annotations

import csv
import re
import subprocess
from dataclasses import dataclass, field
from pathlib import Path

HEADER = re.compile(r"^## Day plan · (\d{4}-\d\d-\d\d)\b.*?budget (\d+)\s*·\s*Sent: (\d+) of (\d+)")
BET = re.compile(r"^### Bet (\d+) · (.+)$")
PATH = re.compile(r"(strategies/[a-z0-9_]+/v\d+\.tsf\.yaml|control/jobs/[A-Za-z0-9_.-]+\.yaml|formations/[A-Za-z0-9_-]+\.yaml)")
PERIODS = ("3Y", "5Y", "10Y")


@dataclass
class Bet:
    n: int
    title: str
    paths: list[str] = field(default_factory=list)


@dataclass
class Plan:
    date: str
    budget: int
    sent: int
    bets: list[Bet]


def parse(text: str) -> Plan:
    """The Day plan of a PLAN.md text; ValueError when there is none or its header lacks the date, budget or `Sent:`."""
    lines = text.splitlines()
    start = next((i for i, ln in enumerate(lines) if HEADER.match(ln)), None)
    if start is None:
        raise ValueError("no `## Day plan · <date> … · budget N · Sent: n of N` header in PLAN.md")
    m = HEADER.match(lines[start])
    plan = Plan(m.group(1), int(m.group(2)), int(m.group(3)), [])
    for ln in lines[start + 1:]:
        if ln.startswith("## "):
            break
        b = BET.match(ln)
        if b:
            plan.bets.append(Bet(int(b.group(1)), b.group(2).strip()))
        elif plan.bets:
            for p in PATH.findall(ln):
                if p not in plan.bets[-1].paths:
                    plan.bets[-1].paths.append(p)
    return plan


def _cells(root: Path) -> dict[str, dict[str, dict]]:
    """{`family@vN`: {period: row}} of the `ALL` rows in results/data/backtests.csv."""
    out: dict[str, dict[str, dict]] = {}
    path = root / "results" / "data" / "backtests.csv"
    if not path.exists():
        return out
    with path.open(encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f):
            if r.get("symbol") == "ALL" and r.get("tf") == "ALL":
                out.setdefault(r["variant"], {})[r["period"]] = r
    return out


def _num(r: dict, key: str, fmt: str) -> str:
    try:
        return format(float(r[key]), fmt)
    except (KeyError, ValueError, TypeError):
        return "-"


def archived_path(path: str) -> str | None:
    """Where the Lab moves a strategy file it archives (`strategies/archive/<family>/…`)."""
    parts = path.split("/")
    return "/".join([parts[0], "archive"] + parts[1:]) if parts[0] == "strategies" and len(parts) == 3 else None


def status(root: Path, path: str, cells: dict) -> tuple[bool, bool, str]:
    """(built, answered, the key numbers) of one named file."""
    p = root / path
    built = p.exists()
    if path.startswith("strategies/"):
        fam, ver = path.split("/")[1], path.split("/")[2].split(".")[0]
        arch = archived_path(path)
        built = built or (arch is not None and (root / arch).exists())
        rows = cells.get(f"{fam}@{ver}", {})
        have = [r for per in PERIODS if (r := rows.get(per))]
        return built, bool(have), " · ".join(
            f"{r['period']} n {r['n']} {_num(r, 'e', '+.3f')}R score {_num(r, 'score', '.2f')}" for r in have)
    if path.startswith("control/jobs/"):
        ans = root / "results" / "jobs" / f"{p.stem}.md"
        if not ans.exists():
            return built, False, ""
        q = next((ln[2:].strip() for ln in ans.read_text(encoding="utf-8").splitlines() if ln.startswith("Q:")), "")
        return built, True, q[:90]
    st = ""
    if built:
        m = re.search(r"^status:\s*(\S+)", p.read_text(encoding="utf-8"), re.M)
        st = m.group(1) if m else ""
    page = root / "results" / "formations" / f"{p.stem}.md"
    return built, bool(st) and st not in ("untested", "testing") and page.exists(), st


def added_since(root: Path, date: str, paths: list[str]) -> list[str] | None:
    """The named files git first added on or after `date` (None when git can't tell)."""
    try:
        out = subprocess.run(["git", "log", f"--since={date}", "--diff-filter=A", "--name-only", "--format=", "--"] + paths,
                             cwd=root, capture_output=True, text=True, check=True, timeout=60).stdout
    except (OSError, subprocess.SubprocessError):
        return None
    return sorted({ln.strip() for ln in out.splitlines() if ln.strip()})


def render(root: Path, plan: Plan) -> tuple[str, list[str]]:
    """The text to print and the warnings."""
    cells = _cells(root)
    out = [f"Day plan {plan.date}: budget {plan.budget}, Sent {plan.sent} of {plan.budget}", ""]
    named: list[str] = []
    for b in plan.bets:
        out.append(f"Bet {b.n} · {b.title}")
        if not b.paths:
            out.append("  (no file named)")
        for path in b.paths:
            built, answered, nums = status(root, path, cells)
            named.append(path)
            out.append(f"  {path:<58} {'built' if built else 'NOT built':<9} {'answered' if answered else 'waiting':<9} {nums}".rstrip())
        out.append("")
    warns: list[str] = []
    added = added_since(root, plan.date, sorted(set(named) | {a for n in named if (a := archived_path(n))}))
    if added is not None and len(added) != plan.sent:
        warns.append(f"warning: {len(added)} named file(s) added to git since {plan.date}, but `Sent:` says {plan.sent}")
    if plan.sent > plan.budget:
        warns.append(f"warning: Sent {plan.sent} is over the budget {plan.budget}")
    return "\n".join(out).rstrip(), warns


def main(root: Path) -> int:
    path = root / "PLAN.md"
    if not path.exists():
        print("plan status: PLAN.md not found")
        return 2
    try:
        plan = parse(path.read_text(encoding="utf-8"))
    except ValueError as e:
        print(f"plan status: {e}")
        return 2
    text, warns = render(root, plan)
    print(text)
    for w in warns:
        print(w)
    return 0
