"""The free agents' draft files into the library, tested by the Lab by itself (T-64, docs/FREE_RESEARCH.md).

The agents write each STRATEGY as `WebHarvester/strategies/<family>/v1.tsf.yaml` and each FORMATION as
`WebHarvester/formations/<id>.yaml`, and link it from their report (`**File:** strategies/<family>/v1.tsf.yaml`).
A draft block inside a report (`# strategies/...` or `# formations/...` as a yaml block's first line) still counts.
When the Lab collects a report (research/harvester.py `sync`), every draft goes through `take`:

- refused: over MAX_BYTES, not a YAML mapping, a `python:` block (never run before the owner reviews it), a name
  outside [a-z0-9_];
- duplicate: the same rules as a file we have (or archived) or a draft taken before (a fingerprint of the rules,
  not the name), an item title we dropped before (research/dropped.jsonl), or a name knowledge/failed.md names;
- invalid: our validator's errors (a formation as the Formationer compiles it), or its dry run on a year of our
  bars (research/dryrun.py: it never fires, or a formation is a state, not an event);
- imported: stamped (`meta.source: <topic>#<item>`, `meta.author: webharvester`, `lineage.origin: harvester`; a
  formation: `source.harvest`), renamed `h_<name>` on a clash with a family or formation we have or archived, and
  written as `strategies/<name>/v1.tsf.yaml` (+ `{enabled: false}  # harvested <topic> <date>` in
  control/portfolio.yaml) or `formations/<id>.yaml` (`status: untested`); the backfill and the Formationer test
  it as they test anything, behind the Inventor's and the Executor's new versions (backfill.py);
- waiting: while the research queue holds 12 hours or more (data/research/status.json, the scheduler's measured
  speed), the draft is kept in data/research/intake/ and taken at a later sync.

Every outcome is one line in research/intake.jsonl `{name, kind, source, title, date, state, why, file,
fingerprint}`; the auto-archive (T-68) appends `archived` lines with the numbers, and the agents' brief (T-67) shows
them their failed drafts. The Executor reviews an imported draft only once it survives its tests (EXECUTOR.md task 4).
"""
from __future__ import annotations

import hashlib
import json
import re
import tempfile
from dataclasses import asdict, dataclass
from datetime import date, datetime, timezone
from pathlib import Path

import yaml

LOG = Path("research") / "intake.jsonl"
WAITING = Path("research") / "intake"              # under data/: drafts held while the Lab is busy
MAX_BYTES = 20_000
BUSY_S = 12 * 3600                                  # INVENTOR.md: a queue of 12 h or more = no new strategies
NAME = re.compile(r"^[a-z][a-z0-9_]{1,59}$")
FILE_RE = re.compile(r"\b(strategies/([a-z0-9_]+)/v1\.tsf\.yaml|formations/([a-z0-9_]+)\.yaml)\b")
BLOCK_RE = re.compile(r"```ya?ml[^\n]*\n\s*#\s*((?:formations/[a-z0-9_]+\.yaml)|(?:strategies/[a-z0-9_]+/v\d+\.tsf\.yaml))"
                      r"[^\n]*\n(.*?)```", re.S)
ITEM = re.compile(r"^##\s*(\d+)\s*·\s*[A-Za-z-]+\s*·\s*(.+?)\s*$", re.M)
STRATEGY_RULES = ("market", "session", "params", "indicators", "filters", "open", "close", "states", "overrides")
FORMATION_RULES = ("market", "session", "params", "indicators", "detect", "claim")
UTC = timezone.utc


@dataclass
class Draft:
    kind: str                   # strategy | formation
    name: str                   # as the agent named it
    text: str
    item: int | None            # the report's item number
    title: str
    via: str                    # file | block
    rel: str = ""               # the file in WebHarvester (via file)


def _item_at(text: str, pos: int) -> tuple[int | None, str]:
    last = (None, "")
    for m in ITEM.finditer(text):
        if m.start() > pos:
            break
        last = (int(m[1]), m[2].strip())
    return last


def drafts(text: str, work: Path) -> list[Draft]:
    """The drafts a report brings: its linked files (that exist in WebHarvester) and its draft blocks; a target
    given both ways counts once, as the file."""
    out, seen = [], set()
    for m in FILE_RE.finditer(text):
        rel = m[1]
        p = Path(work) / rel
        if rel in seen or not p.is_file():
            continue
        seen.add(rel)
        item, title = _item_at(text, m.start())
        try:
            body = p.read_text(encoding="utf-8", errors="replace") if p.stat().st_size <= MAX_BYTES * 2 else "x" * (MAX_BYTES + 1)
        except OSError:
            continue
        out.append(Draft("strategy" if rel.startswith("strategies/") else "formation", m[2] or m[3], body, item, title,
                         "file", rel))
    for m in BLOCK_RE.finditer(text):
        target = m[1]
        key = re.sub(r"/v\d+\.tsf\.yaml$", "/v1.tsf.yaml", target)
        if key in seen:
            continue
        seen.add(key)
        item, title = _item_at(text, m.start())
        kind = "strategy" if target.startswith("strategies/") else "formation"
        name = target.split("/")[1] if kind == "strategy" else Path(target).stem
        out.append(Draft(kind, name, m[2], item, title, "block"))
    return out


# ---------------- what we have ----------------
def fingerprint(doc: dict, kind: str) -> str:
    keys = STRATEGY_RULES if kind == "strategy" else FORMATION_RULES
    rules = {k: doc.get(k) for k in keys if doc.get(k) is not None}
    return hashlib.sha256(json.dumps(rules, sort_keys=True, default=str).encode()).hexdigest()[:16]


def _load(p: Path) -> dict | None:
    try:
        d = yaml.safe_load(p.read_text(encoding="utf-8"))
    except (OSError, yaml.YAMLError):
        return None
    return d if isinstance(d, dict) else None


def library(root: Path) -> dict[str, str]:
    """{fingerprint: what has those rules} over every strategy version and formation, archived ones too."""
    root = Path(root)
    out = {}
    for p in sorted((root / "strategies").glob("**/v*.tsf.yaml")):
        if "_inbox" in p.parts:
            continue
        d = _load(p)
        if d:
            out.setdefault(fingerprint(d, "strategy"), f"{p.parent.name}@{p.stem.split('.')[0]}")
    for p in sorted((root / "formations").glob("**/*.yaml")):
        d = _load(p)
        if d and d.get("detect"):
            out.setdefault(fingerprint(d, "formation"), f"formation {p.stem}")
    return out


def taken_names(root: Path) -> set[str]:
    root = Path(root)
    names = set()
    for base in (root / "strategies", root / "strategies" / "archive"):
        if base.is_dir():
            names |= {d.name for d in base.iterdir() if d.is_dir()}
    for base in (root / "formations", root / "formations" / "archive"):
        if base.is_dir():
            names |= {p.stem for p in base.glob("*.yaml")}
    return names


def read_log(root: Path) -> list[dict]:
    p = Path(root) / LOG
    rows = []
    for ln in (p.read_text(encoding="utf-8").splitlines() if p.exists() else []):
        try:
            rows.append(json.loads(ln))
        except ValueError:
            pass
    return rows


def append_log(root: Path, rows: list[dict]) -> None:
    if not rows:
        return
    p = Path(root) / LOG
    p.parent.mkdir(parents=True, exist_ok=True)
    with p.open("a", encoding="utf-8", newline="\n") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")


def latest(root: Path) -> dict[str, dict]:
    """{name: its newest log line}: the state of every draft the Lab has seen."""
    out = {}
    for r in read_log(root):
        if r.get("name"):
            out[r["name"]] = r
    return out


def imported_names(root: Path) -> set[str]:
    return {n for n, r in latest(root).items() if r.get("state") == "imported"}


def _slug(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", str(s).lower()).strip("-")


def _dropped(root: Path) -> dict[str, str]:
    out = {}
    p = Path(root) / "research" / "dropped.jsonl"
    for ln in (p.read_text(encoding="utf-8").splitlines() if p.exists() else []):
        try:
            r = json.loads(ln)
        except ValueError:
            continue
        for key in (r.get("fingerprint"), _slug(r.get("title") or "")):
            if key:
                out[key] = r.get("reason") or "dropped"
    return out


def _failed_line(root: Path, name: str) -> str | None:
    p = Path(root) / "knowledge" / "failed.md"
    if not p.exists():
        return None
    pat = re.compile(rf"(?<![a-z0-9_]){re.escape(name)}(?![a-z0-9_])")
    for ln in p.read_text(encoding="utf-8").splitlines():
        if pat.search(ln):
            return ln.strip()[:160]
    return None


def lab_busy(data: Path | None) -> bool:
    """The research queue holds BUSY_S or more at the scheduler's measured speed (docs/CORES.md)."""
    if data is None:
        return False
    try:
        left = json.loads((Path(data) / "research" / "status.json").read_text(encoding="utf-8")).get("left") or {}
    except (OSError, ValueError):
        return False
    return int(left.get("tasks") or 0) > 0 and float(left.get("eta_s") or 0) >= BUSY_S


# ---------------- one draft ----------------
def _free_name(name: str, taken: set[str]) -> str:
    if name not in taken:
        return name
    base = name if name.startswith("h_") else f"h_{name}"
    cand, n = base, 2
    while cand in taken:
        cand, n = f"{base}_{n}", n + 1
    return cand


def _validate(doc: dict, kind: str, name: str, root: Path) -> list[str]:
    from ..strategy.validate import validate_file
    from .harvester import _check_formation
    if kind == "formation":
        return _check_formation(doc, root)
    with tempfile.TemporaryDirectory() as tmp:
        p = Path(tmp) / "strategies" / name / "v1.tsf.yaml"
        p.parent.mkdir(parents=True)
        p.write_text(yaml.safe_dump(doc, sort_keys=False, allow_unicode=True), encoding="utf-8")
        rep = validate_file(p, root=root)
        refused = ("W_PRICE_CONSTANT",)              # a stop or target at a fixed price level: a coding slip, never a rule
        return [str(i).strip() for i in rep.errors] + [str(i).strip() for i in rep.issues if i.code in refused]


def _close_aliases(doc: dict) -> None:
    """The close: names drafts write instead of the engine's (breakeven, exit, target): renamed to what the draft
    meant, so it runs as written (until 2026-10-11 they were ignored without a word; validate.CLOSE_ALIAS)."""
    close = doc.get("close")
    if not isinstance(close, dict):
        return
    for old, new in (("breakeven", "break_even"), ("target", "take_profit"), ("exit", "exit_when")):
        if old in close and new not in close:
            v = close.pop(old)
            if new == "exit_when" and isinstance(v, dict) and set(v) == {"trigger"}:
                v = v["trigger"]
            close[new] = v
    doc["close"] = close


def _works_on(meta: dict, symbols: list) -> None:
    """A general draft's description starts `[GENERAL] Works on: <its symbols>.` (validate E_SCOPE; drafts wrote
    "[GENERAL] XRPUSD only." and the like): the first line is rewritten, the draft's own words kept after it."""
    desc = str(meta.get("description") or "")
    if (meta.get("scope") or {}).get("type") != "general" or not desc.strip().startswith("[GENERAL]"):
        return
    head = "[GENERAL] Works on: " + ", ".join(str(s) for s in symbols) + "."
    first, _, rest = desc.strip().partition("\n")
    if not first.startswith(head[:-1]):
        tail = first[len("[GENERAL]"):].strip()
        meta["description"] = head + (" " + tail if tail else "") + ("\n" + rest if rest else "")


def _stamp(doc: dict, kind: str, name: str, source: str, today: str) -> dict:
    doc = dict(doc)
    if kind == "strategy":
        _close_aliases(doc)
        meta = dict(doc.get("meta") or {})
        _works_on(meta, list((doc.get("market") or {}).get("symbols") or []))
        meta.update(id=name, version=1, author="webharvester", source=source, created=today,
                    lineage={"parent": None, "origin": "harvester", "changes": []})
        doc["meta"] = meta
        return doc
    src = doc.get("source")
    src = dict(src) if isinstance(src, dict) else ({"ref": str(src)} if src else {})
    src["harvest"] = source
    doc.update(id=name, source=src, status="untested")
    return doc


def take_one(root: Path, d: Draft, tid: str, today: str | None = None, lib: dict | None = None,
             seen: dict | None = None, taken: set | None = None, check=None) -> dict:
    """Judge one draft and, when it passes, write it into the library. Returns its log line."""
    root = Path(root)
    today = today or date.today().isoformat()
    source = f"{tid}#{d.item}" if d.item else tid
    row = {"name": d.name, "kind": d.kind, "source": source, "title": d.title[:160], "date": today}

    def out(state: str, why: str = "", **kw) -> dict:
        return {**row, "state": state, "why": why, **kw}

    if len(d.text.encode("utf-8")) > MAX_BYTES:
        return out("refused", f"over {MAX_BYTES // 1000} KB")
    try:
        doc = yaml.safe_load(d.text)
    except yaml.YAMLError as e:
        return out("invalid", f"not YAML: {str(e).splitlines()[0][:120]}")
    if not isinstance(doc, dict):
        return out("invalid", "not a YAML mapping")
    if d.kind == "strategy" and doc.get("python"):
        return out("refused", "has a python: block (never imported: the owner reviews code first)")
    if not NAME.match(d.name):
        return out("refused", "a name is lowercase letters, digits and _ (2-60), starting with a letter")
    fp = fingerprint(doc, d.kind)
    lib = lib if lib is not None else library(root)
    seen = seen if seen is not None else {r.get("fingerprint"): r.get("file") or r.get("name")
                                          for r in read_log(root) if r.get("fingerprint")}
    if fp in lib:
        return out("duplicate", f"the same rules as {lib[fp]}", fingerprint=fp)
    if fp in seen:
        return out("duplicate", f"the same rules as the earlier draft {seen[fp]}", fingerprint=fp)
    dropped = _dropped(root)
    for key in (_slug(d.title), _slug(d.name)):
        if key and key in dropped:
            return out("duplicate", f"dropped before: {dropped[key]}", fingerprint=fp)
    failed = _failed_line(root, d.name) if "_" in d.name else None     # a compound id, not a plain word
    if failed:
        return out("duplicate", f"knowledge/failed.md names it: {failed}", fingerprint=fp)
    taken = taken if taken is not None else taken_names(root) | imported_names(root)
    name = _free_name(d.name, taken)
    doc = _stamp(doc, d.kind, name, source, today)
    try:
        errs = _validate(doc, d.kind, name, root)
    except Exception as e:                                   # noqa: BLE001  a broken draft is an answer, not a crash
        errs = [f"{type(e).__name__}: {e}"]
    if errs:
        return out("invalid", "; ".join(errs[:3])[:400], fingerprint=fp)
    why = check(doc, d.kind) if check is not None else None          # its dry run on our bars (research/dryrun.py)
    if why:
        return out("invalid", f"dry run: {why}"[:400], fingerprint=fp)
    text = yaml.safe_dump(doc, sort_keys=False, allow_unicode=True, width=120)
    head = f"# Harvested from {source} by the free research agents ({today}); imported untested (T-64).\n"
    if d.kind == "strategy":
        rel = f"strategies/{name}/v1.tsf.yaml"
        p = root / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(head + text, encoding="utf-8")
        from ..evolver.portfolio import add_family
        add_family(root, name, note=f"harvested {source} {today}")
    else:
        rel = f"formations/{name}.yaml"
        (root / rel).write_text(head + text, encoding="utf-8")
    taken.add(name)
    seen[fp] = rel
    renamed = f"renamed from {d.name}" if name != d.name else ""
    return {**out("imported", renamed, file=rel, fingerprint=fp), "name": name}


# ---------------- a report ----------------
def _hold(data: Path, tid: str, d: Draft) -> None:
    p = Path(data) / WAITING / f"{tid}__{d.kind}__{d.name}.json"
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps({"tid": tid, **asdict(d)}), encoding="utf-8")


def _checker(root: Path, data: Path | None):
    from .dryrun import checker
    return checker(root, data)


def take(root: Path, work: Path, tid: str, text: str, data: Path | None = None, today: str | None = None) -> list[dict]:
    """Every draft of the report `tid`: imported, refused, or held while the Lab is busy. The linked files are
    removed from WebHarvester (its git keeps them). Returns the log lines (appended to research/intake.jsonl)."""
    rows = []
    ds = drafts(text, work)
    busy = lab_busy(data)
    lib, taken = library(root), taken_names(root) | imported_names(root)
    seen = {r.get("fingerprint"): r.get("file") or r.get("name") for r in read_log(root) if r.get("fingerprint")}
    check = _checker(root, data) if ds and not busy else None
    for d in ds:
        if busy and data is not None:
            _hold(data, tid, d)
            rows.append({"name": d.name, "kind": d.kind, "source": f"{tid}#{d.item}" if d.item else tid,
                         "title": d.title[:160], "date": today or date.today().isoformat(), "state": "waiting",
                         "why": "the Lab's research queue holds 12 h or more"})
        else:
            rows.append(take_one(root, d, tid, today, lib, seen, taken, check))
        if d.rel:
            (Path(work) / d.rel).unlink(missing_ok=True)
            try:
                (Path(work) / d.rel).parent.rmdir() if d.kind == "strategy" else None
            except OSError:
                pass
    append_log(root, rows)
    return rows


def take_waiting(root: Path, data: Path | None, today: str | None = None) -> list[dict]:
    """The drafts held while the Lab was busy, once it isn't."""
    if data is None or lab_busy(data):
        return []
    d0 = Path(data) / WAITING
    rows = []
    held = sorted(d0.glob("*.json")) if d0.is_dir() else []
    check = _checker(root, data) if held else None
    for p in held:
        try:
            j = json.loads(p.read_text(encoding="utf-8"))
            tid = j.pop("tid")
            rows.append(take_one(root, Draft(**j), tid, today, check=check))
        except (OSError, ValueError, TypeError, KeyError):
            pass
        p.unlink(missing_ok=True)
    append_log(root, rows)
    return rows


def section(rows: list[dict]) -> str:
    """The inbox file's `## TradeLab import` section: what happened to each draft."""
    if not rows:
        return ""
    lines = []
    for r in rows:
        where = f"#{r['source'].split('#')[1]}" if "#" in r.get("source", "") else ""
        what = {"imported": f"Imported: `{r.get('file')}`, untested; the Lab tests it by itself",
                "waiting": "Waiting: the Lab is busy; imported at a later sync",
                "duplicate": "Not imported (duplicate)", "invalid": "Not imported (invalid)",
                "refused": "Not imported (refused)"}.get(r["state"], r["state"])
        why = f": {r['why']}" if r.get("why") else ""
        lines.append(f"- item {where or '?'} `{r['name']}` ({r['kind']}): {what}{why}")
    return "\n".join(["## TradeLab import", "",
                      "The Lab imported each valid draft by itself (T-64): the backfill or the Formationer tests it, the "
                      "auto-archive removes what fails. Review an imported draft against the item's Rules only once it "
                      "survives (EXECUTOR.md task 4). Items without a draft: review as usual.", "", *lines]) + "\n"


def report_rows(root: Path, n: int = 20) -> list[str]:
    """HARVESTER.md's Imports table: the newest drafts and where each stands now."""
    root = Path(root)
    rows = []
    for r in list(latest(root).values())[-n:][::-1]:
        state = r.get("state", "?")
        f = r.get("file") or ""
        if state == "imported" and f:
            if not (root / f).exists():
                state = "archived" if any((root / x).exists() for x in (
                    f.replace("strategies/", "strategies/archive/", 1).rsplit("/v1.tsf.yaml", 1)[0],
                    f.replace("formations/", "formations/archive/", 1))) else "gone"
            else:
                state = "testing"
        rows.append(f"| {r.get('date', '')} | `{f or r.get('name')}` | {r.get('source', '')} | {state}"
                    + (f": {r['why'][:80]}" if r.get("why") and state not in ("testing",) else "") + " |")
    return rows
