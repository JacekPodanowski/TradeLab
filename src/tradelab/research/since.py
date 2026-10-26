"""results/SINCE.md (owner, 2026-10-09, I-016): what changed since the Executor's and the Inventor's last run.

One section each for the Executor, the Inventor and the Researcher: what the Lab produced since that agent's last commit on `main`
(`executor:` (the Manager's `manager:` before 2026-10-18) / `inventor:` commit prefixes; PLAN.md -> Last runs as the fallback), then the decisions left for it;
after them one card per inbox file. Everything is read from the files the Lab publishes, compared with the same
files at the agent's last commit (git), so it holds numbers the analyzer wrote and none of its own. At most
MAX_LINES lines; every line names the report to open. A source another task still builds (the free agents' imports,
the "looks broken" list) prints "not built yet" and fills in when it lands.

    write_since_md(root)   results/SINCE.md when its content changed (lab-sync, every few minutes)
    since_md(root)         the text
"""
from __future__ import annotations

import json
import logging
import re
import subprocess
from datetime import datetime, timezone
from importlib.util import find_spec
from pathlib import Path

import yaml

from ..archive import CELL, PERIODS, ROW

log = logging.getLogger("tradelab.since")
UTC = timezone.utc
MAX_LINES = 80
AGENTS = (("Executor", "(executor|manager):"), ("Inventor", "inventor:"), ("Researcher", "researcher:"))
CAP = {"backfill": 4, "formations": 3, "evolver": 3, "imports": 3, "archive": 3, "switch": 2}     # lines a change
QUIET, NB = "quiet:", "nb:"          # a change source returns its lines, or QUIET / NB + a label (merged into one line each)
NOT_BUILT = "not built yet"
TESTABLE = ("STRATEGY", "FORMATION", "RULE")
HEAD = re.compile(r"^## \d+ · (?P<kind>[A-Z][A-Z /+()\-a-z]*?) · (?P<title>.*)$", re.M)
READ_FOR = (("brokers", ("broker", "pepperstone", "ic markets", "account")),
            ("costs", ("cost", "spread", "commission", "slippage", "swap", "fee")),
            ("tools", ("repo", "github", "tool", "engine", "backtest", "validat", "placebo", "library")))


class Baseline:
    """An agent's last run: the commit its files are compared with."""

    def __init__(self, root: Path, sha: str | None = None, at: str = ""):
        self.root, self.sha, self.at = Path(root), sha, at

    def _git(self, *args: str) -> str | None:
        try:
            p = subprocess.run(["git", *args], cwd=self.root, capture_output=True, text=True, encoding="utf-8",
                               timeout=30)
        except (OSError, subprocess.SubprocessError):
            return None
        return p.stdout if p.returncode == 0 else None

    def text(self, path: str) -> str | None:
        """A file as it was at the commit (None: it didn't exist, or there is no commit)."""
        return self._git("show", f"{self.sha}:{path}") if self.sha else None

    def changed(self, *paths: str) -> dict[str, str]:
        """{file: "A" | "M" | "D"} under the paths, from the commit to the working tree."""
        out: dict[str, str] = {}
        if self.sha:
            for line in (self._git("diff", "--name-status", "--no-renames", self.sha, "--", *paths) or "").splitlines():
                st, _, name = line.partition("\t")
                out[name.strip()] = st[:1]
        listing = self._git("ls-files", "--others" if self.sha else "--cached", "--exclude-standard", "--", *paths)
        for name in (listing or "").splitlines():
            out.setdefault(name.strip(), "A")
        return out


def find_baseline(root: Path, agent: str, prefix: str) -> Baseline:
    """The agent's newest commit with its prefix; else the time in PLAN.md -> Last runs; else none."""
    root = Path(root)
    b = Baseline(root)
    out = b._git("log", "-1", "-E", f"--grep=^{prefix}", "--format=%H\t%cI")
    if out and out.strip():
        sha, _, at = out.strip().partition("\t")
        return Baseline(root, sha, at[:16].replace("T", " "))
    try:
        plan = (root / "PLAN.md").read_text(encoding="utf-8")
    except OSError:
        return b
    m = re.search(rf"^- {agent}(?: \([^)]*\))? · (\d{{4}}-\d\d-\d\d)[ T~]+(\d\d:\d\d)", plan, re.M)
    if m:
        sha = (b._git("rev-list", "-1", f"--before={m[1]} {m[2]}", "HEAD") or "").strip()
        if sha:
            return Baseline(root, sha, f"{m[1]} {m[2]}")
    return b


def _read(root: Path, rel: str) -> str:
    try:
        return (Path(root) / rel).read_text(encoding="utf-8")
    except OSError:
        return ""


# ---------------- what changed ----------------

def _backfill_rows(text: str) -> dict[str, list[dict | None]]:
    """results/BACKFILL.md, its first table: {family@vN: one parsed cell per period (None: not finished)}."""
    rows: dict[str, list[dict | None]] = {}
    for line in text.splitlines():
        m = ROW.match(line)
        if m:
            cells = [CELL.search(c) for c in m["cells"].split("|")]
            rows[f"{m['fam']}@v{m['v']}"] = [c.groupdict() if c else None for c in cells[:len(PERIODS)]]
        elif line.startswith("## ") and rows:
            break
    return rows


def _fmt_cells(cells: list[dict | None]) -> str:
    return " · ".join(f"{p} {c['m']}R/tr ±{c['h']} on {c['n']}" if c else f"{p} running"
                      for p, c in zip(PERIODS, cells) if p != "1Y")


def backfill(root: Path, base: Baseline) -> list[str] | str:
    """Versions whose backfill verdict is new or moved: their 3Y/5Y/10Y cells as the BACKFILL.md table prints them."""
    new, old = _backfill_rows(_read(root, "results/BACKFILL.md")), _backfill_rows(base.text("results/BACKFILL.md") or "")
    moved = {v: c for v, c in new.items() if old.get(v) != c}
    if not moved:
        return QUIET + "backfill"
    top = sorted(moved, key=lambda v: -(float(moved[v][3]["t"]) if moved[v][3] else -1e9))
    lines = [f"- backfill: {len(moved)} version(s) new or moved → results/BACKFILL.md" + (", the 10Y total first:" if top else "")]
    lines += [f"  - {v}{' (new)' if v not in old else ''}: {_fmt_cells(moved[v])}" for v in top[:CAP["backfill"] - 1]]
    if len(top) > CAP["backfill"] - 1:
        lines.append(f"  - … {len(top) - CAP['backfill'] + 1} more")
    return lines


def _formation_rows(text: str) -> dict[str, tuple[str, str]]:
    """results/formations/INDEX.md: {id: (status, why)}."""
    out = {}
    for line in text.splitlines():
        c = [x.strip() for x in line.strip().strip("|").split("|")]
        m = re.match(r"\[([^\]]+)\]\(", c[0]) if len(c) >= 4 and line.startswith("| [") else None
        if m:
            out[m[1]] = (c[1], c[-1])
    return out


def formations(root: Path, base: Baseline) -> list[str] | str:
    new, old = _formation_rows(_read(root, "results/formations/INDEX.md")), _formation_rows(base.text("results/formations/INDEX.md") or "")
    moved = {f: v for f, v in new.items() if old.get(f, ("", ""))[0] != v[0]}
    if not moved:
        return QUIET + "formation verdicts"
    lines = [f"- formation verdicts: {len(moved)} new or moved → results/formations/INDEX.md:"]
    lines += [f"  - {f}: {old[f][0] + ' → ' if f in old else ''}{st} ({why[:90]})" for f, (st, why) in list(moved.items())[:CAP["formations"] - 1]]
    if len(moved) > CAP["formations"] - 1:
        lines.append(f"  - … {len(moved) - CAP['formations'] + 1} more")
    return lines


def jobs(root: Path, base: Baseline) -> list[str] | str:
    names = sorted(Path(f).stem for f, st in base.changed("results/jobs").items() if st != "D" and f.endswith(".md"))
    if not names:
        return QUIET + "job answers"
    return [f"- job answers: {len(names)} new → results/jobs/<name>.md: " + ", ".join(names[:3]) + (" …" if len(names) > 3 else "")]


def _evolver_rows(text: str) -> dict[str, tuple[str, str, str]]:
    out = {}
    for line in text.splitlines():
        c = [x.strip() for x in line.strip().strip("|").split("|")]
        if len(c) >= 8 and line.startswith("| ") and c[0] not in ("family", "---") and re.match(r"\d{4}-", c[2]):
            out[c[0]] = (c[2], c[3], c[7])
    return out


def evolver(root: Path, base: Baseline) -> list[str] | str:
    new, old = _evolver_rows(_read(root, "results/EVOLVER.md")), _evolver_rows(base.text("results/EVOLVER.md") or "")
    moved = {f: v for f, v in new.items() if old.get(f) != v}
    if not moved:
        return QUIET + "evolver searches"
    kept = {f: v for f, v in moved.items() if v[1] not in ("refused", "error")}
    errors = sum(v[1] == "error" for v in moved.values())
    lines = [f"- evolver: {len(moved)} search(es) → results/EVOLVER.md: {len(kept)} kept, "
             f"{len(moved) - len(kept) - errors} refused, {errors} error(s)"]
    lines += [f"  - {f}: {v[1]} ({v[2][:90]})" for f, v in list(kept.items())[:CAP["evolver"] - 1]]
    return lines


def imports(root: Path, base: Baseline) -> list[str] | str:
    """The free agents' drafts the Lab imported or refused (T-64: research/intake.jsonl)."""
    p = Path(root) / "research" / "intake.jsonl"
    if not p.exists():
        return NB + "imports (T-64)" if not find_spec("tradelab.research.intake") else QUIET + "imports"
    seen = set((base.text("research/intake.jsonl") or "").splitlines())
    rows = []
    for line in p.read_text(encoding="utf-8").splitlines():
        if line and line not in seen:
            try:
                rows.append(json.loads(line))
            except ValueError:
                continue
    if not rows:
        return QUIET + "imports"
    count: dict[str, int] = {}
    for r in rows:
        count[r.get("state", "?")] = count.get(r.get("state", "?"), 0) + 1
    lines = ["- drafts from the free agents → research/intake.jsonl: " + ", ".join(f"{n} {s}" for s, n in sorted(count.items()))]
    lines += [f"  - {r.get('name')}: {r.get('state')} ({str(r.get('why', ''))[:80]})"
              for r in rows if r.get("state") in ("refused", "duplicate")][:CAP["imports"] - 1]
    return lines


def archived(root: Path, base: Baseline) -> list[str] | str:
    """New lines in the two ARCHIVE.md files (whoever archived: the Executor, or the Lab once T-68 lands)."""
    new = []
    for rel in ("strategies/archive/ARCHIVE.md", "formations/archive/ARCHIVE.md"):
        old = set((base.text(rel) or "").splitlines())
        new += [l for l in _read(root, rel).splitlines() if l.startswith("- ") and l not in old]
    if not new:
        return QUIET + "archived"
    return [f"- archived: {len(new)} → strategies/archive/ARCHIVE.md, formations/archive/ARCHIVE.md:"] + \
           [f"  - {l[2:130]}" for l in new[:CAP["archive"] - 1]] + ([f"  - … {len(new) - CAP['archive'] + 1} more"] if len(new) > CAP["archive"] - 1 else [])


def _families(text: str) -> dict:
    try:
        return (yaml.safe_load(text) or {}).get("families") or {}
    except yaml.YAMLError:
        return {}


def switches(root: Path, base: Baseline) -> list[str] | str:
    """Version switches (pin / prune moved in control/portfolio.yaml), families switched on or off, new worked.md entries."""
    new, old = _families(_read(root, "control/portfolio.yaml")), _families(base.text("control/portfolio.yaml") or "")
    out = []
    for fam, cfg in new.items():
        cfg, was = cfg or {}, old.get(fam) or {}
        if fam in old and (cfg.get("pin"), cfg.get("prune")) != (was.get("pin"), was.get("prune")):
            out.append(f"{fam}: pin {cfg.get('pin') or '-'}, prune {cfg.get('prune') or '-'} (was {was.get('pin') or '-'}, {was.get('prune') or '-'})")
        if fam in old and bool(cfg.get("enabled")) != bool(was.get("enabled")):
            out.append(f"{fam}: {'now trades' if cfg.get('enabled') else 'stopped trading'}")
    heads = lambda t: {l for l in t.splitlines() if l.startswith("#### ")}      # noqa: E731
    entries = sorted(heads(_read(root, "knowledge/worked.md")) - heads(base.text("knowledge/worked.md") or ""))
    out += [f"worked.md entry {e[5:]}" for e in entries]
    if not out:
        return QUIET + "version switches"
    return [f"- version switches and improvements → control/portfolio.yaml, knowledge/worked.md: {len(out)}"] + \
           [f"  - {o[:130]}" for o in out[:CAP["switch"]]]


def from_formations(root: Path, base: Baseline) -> list[str] | str:
    """Strategies the Lab wrote from a formation (T-72): new files with `origin: formation`."""
    names = [Path(f).parent.name for f, st in base.changed("strategies").items()
             if st == "A" and f.endswith(".tsf.yaml") and "/archive/" not in f
             and re.search(r"origin:\s*formation", _read(root, f))]
    refused = [l[2:] for l in _read(root, "results/formations/STRATEGIES.md").splitlines()
               if l.startswith("- ") and "not written" in l]
    if names or refused:
        return [f"- strategies made from formations: {', '.join(sorted(names)[:5]) or 'none new'} → strategies/"
                + (f"; {len(refused)} refused by the validator → results/formations/STRATEGIES.md" if refused else "")]
    if find_spec("tradelab.formations.to_strategy"):
        return QUIET + "strategies from formations"
    return NB + "strategies from formations (T-72)"


# ---------------- the decisions left ----------------

def candidates(root: Path) -> str:
    """Versions profitable in every backfill period, with whether their placebo and stress jobs have answered."""
    from .candidates import candidates as cands
    out = []
    for v in cands(root):
        fam, _, ver = v.partition("@")
        done = [k for k in ("placebo", "stress") if (Path(root) / "results" / "jobs" / f"auto-{k}-{fam}-{ver}.md").exists()]
        out.append(f"{v} ({'both tests answered' if len(done) == 2 else 'tests: ' + (', '.join(done) or 'none yet')})")
    return ("- survivors to check: " + "; ".join(out[:3]) + (f" … ({len(out)} in all)" if len(out) > 3 else "") + " → results/BACKFILL.md, results/jobs/") if out \
        else "- survivors to check: none profitable in every period"


def harvested_survivors(root: Path) -> list[str]:
    """The free agents' imported drafts that survived (EXECUTOR.md task 4): a strategy profitable in every backfill
    period (research/candidates.py), a formation `confirmed`. The intake log says which files were harvested."""
    from .candidates import candidates as cands
    from .intake import latest
    fams = {v.partition("@")[0] for v in cands(root)}
    out = []
    for name, r in latest(root).items():
        if r.get("state") != "imported":
            continue
        if r.get("kind") == "strategy" and name in fams:
            out.append(name)
        elif r.get("kind") == "formation" and re.search(r"^status:\s*confirmed(?![a-z_])", _read(root, f"formations/{name}.yaml"), re.M):
            out.append(f"formation {name}")
    return out


def worked_todo(root: Path) -> str | None:
    """Improvements-that-worked entries whose why the Lab left for the Executor (T-71 writes `**Why it worked:** TODO`)."""
    todo = [b.splitlines()[0].strip() for b in _read(root, "knowledge/worked.md").split("\n#### ")[1:]
            if "**Why it worked:** TODO" in b.split("\n## ")[0]]
    return f"- worked.md entries marked why TODO: {len(todo)} ({'; '.join(todo[:3])}) → knowledge/worked.md" if todo else None


def _all_rows(root: Path) -> dict[str, dict[str, tuple[str, str]]]:
    """results/data/backtests.csv, the pooled rows: {family@vN: {period: (trades, mean R a trade)}}."""
    import csv
    out: dict[str, dict[str, tuple[str, str]]] = {}
    try:
        with open(Path(root) / "results" / "data" / "backtests.csv", encoding="utf-8", newline="") as f:
            for r in csv.DictReader(f):
                if r.get("symbol") == "ALL" and r.get("n"):
                    out.setdefault(r["variant"], {})[r["period"]] = (r["n"], r["e"])
    except OSError:
        pass
    return out


def no_bite(root: Path) -> list[str]:
    """Versions whose backfill equals their parent's to the cent on every period both finished (two or more): the
    change never reached a trade (a key the engine doesn't read, a filter that never binds), a broken change and not a
    result (PLAN.md Next improvements 2: xauusd_h4_donchian v4's `breakeven:` ran v1's trades exactly)."""
    rows, out = _all_rows(root), []
    try:
        fams = (yaml.safe_load(_read(root, "control/portfolio.yaml")) or {}).get("families") or {}
    except yaml.YAMLError:
        fams = {}
    for v, mine in rows.items():
        fam, _, n = v.partition("@v")
        if f"v{n}" in ((fams.get(fam) or {}).get("prune") or []):     # pruned: already read and set aside
            continue
        try:
            doc = yaml.safe_load((Path(root) / "strategies" / fam / f"v{n}.tsf.yaml").read_text(encoding="utf-8"))
            parent = str(((doc.get("meta") or {}).get("lineage") or {}).get("parent") or "")
        except (OSError, yaml.YAMLError, AttributeError):
            continue
        theirs = rows.get(parent, {})
        both = [p for p in PERIODS if p in mine and p in theirs]
        if len(both) >= 2 and all(mine[p] == theirs[p] for p in both):
            out.append(f"{v} = {parent} ({', '.join(both)})")
    if not out:
        return []
    return [f"- the change didn't bite (the same trades as the parent to the cent; fix the version, it is no result): "
            + "; ".join(out[:4]) + (" …" if len(out) > 4 else "") + " → results/data/backtests.csv"]


def looks_broken(root: Path) -> str:
    """The Lab's "looks broken, not failed" list (T-68: the section of results/ARCHIVE.md the archive step writes)."""
    p = Path(root) / "results" / "ARCHIVE.md"
    if not p.exists():
        return f"- 'looks broken' items (0 trades, untestable, one-month trades): {NOT_BUILT} (T-68)"
    block = _read(root, "results/ARCHIVE.md").split("## Looks broken", 1)[-1].split("\n## ", 1)[0].splitlines()[1:]
    items = [re.sub(r"[*]", "", l[2:]) for l in block if l.startswith("- ") and l != "- nothing"]
    if not items:
        return "- 'looks broken' items: none"
    return f"- 'looks broken' items: {len(items)} → results/ARCHIVE.md: " + "; ".join(i[:70] for i in items[:3]) + (" …" if len(items) > 3 else "")


def archive_waiting(root: Path) -> list[str]:
    try:
        from ..archive import suggest
        s = suggest(root)
    except Exception as e:                              # a half-written report must not stop SINCE.md
        log.warning("SINCE.md: archive.suggest: %s", e)
        return []
    out = []
    if s["strategies"] or s["formations"]:
        out.append(f"- archive rule lists {len(s['strategies'])} strategy family(ies), {len(s['formations'])} formation(s) "
                   "→ `tradelab archive suggest`")
    for key, label in (("owner", "trading on the demo, the rule would archive (for the owner)"), ("watch", "with the Inventor (7 days)"),
                       ("watch_formations", "formations inconclusive on all 10 years")):
        if s[key]:
            out.append(f"- {label}: " + ", ".join(n for n, _ in s[key][:5]) + (" …" if len(s[key]) > 5 else ""))
    return out


def stalled_routines(root: Path) -> list[str]:
    """A routine that stopped running (doctor.routines, T-201): one line naming it, nothing when all ran on schedule."""
    from .. import doctor
    try:
        c = doctor.routines(doctor.DirSource(root), datetime.now(UTC))
    except Exception as e:
        log.warning("SINCE.md routines: %s", e)
        return []
    return [f"- routine stopped (tradelab doctor): {c[0].evidence}"] if c and not c[0].ok else []


def decisions(root: Path, agent: str) -> list[str]:
    lines = []
    if agent == "Executor":
        lines.append(candidates(root))
        lines += stalled_routines(root)
        alive = harvested_survivors(root)
        lines.append("- harvested drafts that survived (review against the item's Rules, EXECUTOR.md task 4): "
                     + (", ".join(alive[:5]) + (" …" if len(alive) > 5 else "") if alive else "none"))
        lines.append(looks_broken(root))
        lines += archive_waiting(root)
        todo = worked_todo(root)
        lines += [todo] if todo else []
    else:
        lines += [l for l in archive_waiting(root) if "Inventor" in l or "formations inconclusive" in l] or \
                 ["- nothing waiting for the Inventor in the archive rule"]
        lines += no_bite(root)
    return lines


def _jsonl(p: Path) -> list[dict]:
    out = []
    for line in p.read_text(encoding="utf-8").splitlines():
        try:
            out.append(json.loads(line))
        except ValueError:
            continue
    return out


# ---------------- the inbox cards ----------------

def card(root: Path, p: Path) -> str:
    text = p.read_text(encoding="utf-8")
    items = [(m["kind"].upper(), m["title"]) for m in HEAD.finditer(text)]
    testable = [k for k, _ in items if any(t in k for t in TESTABLE)]
    if testable:
        parts = [f"{sum(t in k for k in testable)} {t.lower()}" for t in TESTABLE if any(t in k for k in testable)]
        line = f"testable {len(testable)} ({', '.join(parts)})"
        intake = Path(root) / "research" / "intake.jsonl"
        if intake.exists():
            imported = sum(1 for r in _jsonl(intake) if str(r.get("source", "")).startswith(p.stem + "#") and r.get("state") in ("imported", "survived"))
            line += f", files imported {imported}"
        return f"- {p.stem}: {line}"
    blob = (p.stem + " " + " ".join(t for _, t in items)).lower()
    reads = [name for name, keys in READ_FOR if any(k in blob for k in keys)]
    return f"- {p.stem}: nothing testable → read for: {' / '.join(reads) or 'leads'}"


def inbox(root: Path, room: int) -> list[str]:
    files = sorted((Path(root) / "research" / "inbox" / "free").glob("*.md"))
    if not files:
        return ["## Inbox: nothing waiting"]
    cards = [card(root, f) for f in files]
    lines = [f"## Inbox: {len(files)} file(s) waiting → research/inbox/free/<name>.md"]
    room = max(room, 4)
    lines += cards[:room]
    if len(cards) > room:
        lines.append(f"- … {len(cards) - room} more files: the Executor's task 4 lists them")
    return lines


# ---------------- the page ----------------

def researcher_lines(root: Path, base: Baseline) -> list[str]:
    """The Researcher's own rules (`**Owner:** Researcher` in knowledge/under_test.md): each named test whose answer
    is new since its last run, one line each with the file to open; then the rules whose every test has answered."""
    from ..knowledge import REF, TESTED, KIND_OK, _rules
    new = base.changed("results/jobs", "results/formations", "results/BACKFILL.md")
    bf = _backfill_rows(_read(root, "results/BACKFILL.md")) != _backfill_rows(base.text("results/BACKFILL.md") or "")
    lines, ready = [], []
    for title, block in _rules(_read(root, "knowledge/under_test.md")):
        if "**Owner:** Researcher" not in block:
            continue
        m = TESTED.search(block)
        refs = [(k, n) for k, n in REF.findall(m[1] if m else "") if k in ("formation", "job", "strategy") and KIND_OK[k](n)]
        answered = 0
        for kind, name in refs:
            rel = f"results/formations/{name}.md" if kind == "formation" else f"results/jobs/{name}.md" if kind == "job" else ""
            if rel and (Path(root) / rel).exists():
                answered += 1
                if new.get(rel, "D") != "D":
                    head = next((l.lstrip("# ").strip() for l in _read(root, rel).splitlines() if l.strip()), "")
                    lines.append(f"- {title.split(' ')[0]}: {kind} {name} answered → {rel}: {head[:90]}")
            elif kind == "strategy" and (Path(root) / "strategies" / name).is_dir():
                if bf:
                    lines.append(f"- {title.split(' ')[0]}: strategy {name} backfill moved → results/BACKFILL.md")
        if refs and answered == len(refs):
            ready.append(title.split(" ")[0])
    lines = lines[:CAP["backfill"] + 3] or [QUIET + "answers to the Researcher's tests"]
    return lines + ["", "Decisions left for the Researcher:", "- rules whose every test has answered (RESEARCHER.md 3): " + (", ".join(ready[:8]) if ready else "none")]


def section(root: Path, agent: str, prefix: str) -> list[str]:
    base = find_baseline(root, agent, prefix)
    if agent == "Researcher":
        since = f"since its last run ({base.at}, {base.sha[:7]})" if base.sha else "no earlier run found: all of it counts as new"
        got = researcher_lines(root, base)
        quiet = got[0].startswith(QUIET)
        return [f"## Researcher: {since}"] + ([f"- nothing new: {got[0][len(QUIET):]}"] + got[1:] if quiet else got)
    since = f"since its last run ({base.at}, {base.sha[:7]})" if base.sha else "no earlier run found: all of it counts as new"
    lines, quiet, unbuilt = [f"## {agent}: {since}"], [], []
    for fn in (backfill, formations, jobs, evolver, imports, archived, switches, from_formations):
        try:
            got = fn(root, base)
        except Exception as e:                           # one broken source never empties the page
            log.warning("SINCE.md %s: %s: %s", agent, fn.__name__, e)
            got = [f"- {fn.__name__}: unreadable ({type(e).__name__})"]
        if isinstance(got, str):
            (quiet if got.startswith(QUIET) else unbuilt).append(got.split(":", 1)[1])
        else:
            lines += got
    lines += [f"- nothing new: {', '.join(quiet)}"] if quiet else []
    lines += [f"- {NOT_BUILT} (fills in when it lands): {', '.join(unbuilt)}"] if unbuilt else []
    lines += ["", f"Decisions left for the {agent}:"] + decisions(root, agent)
    return lines


def since_md(root: Path, now: datetime | None = None) -> str:
    now = now or datetime.now(UTC)
    lines = [f"# SINCE · {now:%Y-%m-%d}", "",
             "What the Lab produced since the Executor's and the Inventor's last run, then the decisions left for each. "
             "Read this first, open a report only for a line that needs it (EXECUTOR.md 0, INVENTOR.md 0). "
             "Written by lab-sync; numbers are the analyzer's.", ""]
    if (Path(root) / "data" / "research" / "status.json").exists():   # how much research waits (with the PC, VPS only)
        from ..codeversion import queue_line
        lines += [f"Research queue: {queue_line(Path(root) / 'data')}.", ""]
    for agent, prefix in AGENTS:
        lines += section(root, agent, prefix) + [""]
    lines += inbox(root, MAX_LINES - len(lines) - 3)      # its header, the "more" line and one spare
    if len(lines) > MAX_LINES:
        lines = lines[:MAX_LINES - 1] + [f"(cut at {MAX_LINES} lines → the reports named above)"]
    return "\n".join(lines) + "\n"


def write_since_md(root: Path, now: datetime | None = None) -> bool:
    """Write results/SINCE.md when its content changed (the title carries the date only). True when written."""
    p = Path(root) / "results" / "SINCE.md"
    text = since_md(root, now)
    try:
        if p.exists() and p.read_text(encoding="utf-8") == text:
            return False
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text, encoding="utf-8", newline="\n")
        return True
    except OSError as e:
        log.warning("results/SINCE.md: %s", e)
        return False
