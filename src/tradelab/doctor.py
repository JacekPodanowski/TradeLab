"""`tradelab doctor`: KEEPER.md Task 1's health list as pass / fail lines, from `results/` on `main` (T-108).

A routine runs it first (no ssh, no Docker, no `.env`): it reads what the VPS publishes — results/VPS.md (vpsinfo.py:
containers, disk, checkout, cron, the Trader, research), LAB.md, BRIEF.md, HEALTH.md, HARVESTER.md, ERRORS.md and the
newest results/ops/ answers — and prints one line per check. The last check is the 3-day rule
(research/waiting.py): every strategy and formation that does not trade acted on within 3 days. Each fail carries its evidence and the ops kind to look
closer with (`tradelab ops ask <kind> --wait`, CLAUDE.md → Managing the VPS). Exit 0 all pass, 2 a fail.

By default it fetches `main` and reads `origin/main` (`git show`), so a branch or an old checkout still sees the
VPS's newest files; `--no-fetch` skips the fetch, `--local` reads the working tree (file times = modification times).
"""
from __future__ import annotations

import re
import subprocess
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from pathlib import Path

from . import vpsinfo

UTC = timezone.utc

# the limits (KEEPER.md Task 1)
PUBLISH_MAX = timedelta(hours=1)                   # the newest `lab:` commit
REPORT_MAX = {"LAB.md": (timedelta(hours=25), "changes with the code, a setting or an error, and once a day"),
              "BRIEF.md": (timedelta(hours=5), "every 4 h"),
              "HEALTH.md": (timedelta(hours=25), "nightly, 22:15 UTC")}
VPS_MAX = timedelta(minutes=40)                    # VPS.md: written every ~10 min, published every 15
ERRORS_MAX = timedelta(minutes=40)
CRON_MAX = {"lab_ops": timedelta(minutes=10), "lab_watchdog": timedelta(minutes=15),
            "trader_autodeploy": timedelta(hours=2)}
TRADER_FRESH = timedelta(minutes=10)
GAP_MAX = timedelta(minutes=30)                    # a Trader GAP or RESTART longer than this in trading hours
MEM_FULL = 0.95                                    # a container at 95% of its memory limit
DATA_FULL = 0.80                                   # data/ against LAB_DISK_GB
DISK_FULL = 0.90
CRASH_LOOP = (3, timedelta(minutes=5))              # restarts and an uptime shorter than this (a planned exit for new code restarts once and then runs for minutes)
ERROR_BURST = (10, timedelta(hours=1))             # an error group this often, last seen this recently
HARVESTER_STUCK = timedelta(hours=2)               # one attempt is cut at 60 or 90 min (research/harvester.py ATTEMPT_LIMITS_S)
TESTS_MAX = timedelta(hours=36)                   # results/TESTS.md: the nightly full test run (research/nightly_tests.py)
HARVESTER_FAILED = 2                               # topics marked failed


@dataclass
class Check:
    name: str
    ok: bool
    evidence: str
    look: str = ""                                 # a fail: the ops kind (and its arguments) that looks closer
    hint: str = ""                                 # a fail: what else to look at


# ---------------- where the files come from ----------------
class Source:
    """results/ files as they are on `main` (GitSource) or in a folder (DirSource)."""
    where = "?"

    def read(self, path: str) -> str | None: ...
    def changed_at(self, path: str) -> datetime | None: ...
    def lab_commit_at(self) -> datetime | None: ...
    def list(self, folder: str) -> list[str]: ...


def _git(root: Path, *args: str, timeout: int = 30) -> tuple[int, str]:
    try:
        p = subprocess.run(["git", "-C", str(root), *args], capture_output=True, text=True, encoding="utf-8",
                           errors="replace", timeout=timeout)
    except (OSError, subprocess.TimeoutExpired):
        return 1, ""
    return p.returncode, p.stdout


def _iso(text: str) -> datetime | None:
    try:
        d = datetime.fromisoformat(text.strip().replace("Z", "+00:00"))
    except ValueError:
        return None
    return d if d.tzinfo else d.replace(tzinfo=UTC)


class GitSource(Source):
    def __init__(self, root: Path, ref: str):
        self.root, self.ref = Path(root), ref
        sha = _git(self.root, "rev-parse", "--short=7", ref)[1].strip()
        self.where = f"{ref} @ {sha}"

    def read(self, path):
        code, out = _git(self.root, "show", f"{self.ref}:{path}")
        return out if code == 0 else None

    def changed_at(self, path):
        return _iso(_git(self.root, "log", "-1", "--format=%cI", self.ref, "--", path)[1])

    def lab_commit_at(self):
        return _iso(_git(self.root, "log", "-1", "--grep=^lab:", "--format=%cI", self.ref)[1])

    def list(self, folder):
        code, out = _git(self.root, "ls-tree", "--name-only", f"{self.ref}:{folder}")
        return sorted(f"{folder}/{n}" for n in out.split()) if code == 0 else []


class DirSource(Source):
    def __init__(self, root: Path):
        self.root = Path(root)
        self.where = f"the working tree {self.root}"

    def read(self, path):
        try:
            return (self.root / path).read_text(encoding="utf-8")
        except OSError:
            return None

    def changed_at(self, path):
        try:
            return datetime.fromtimestamp((self.root / path).stat().st_mtime, UTC)
        except OSError:
            return None

    def lab_commit_at(self):
        """No git: the newest file under results/ stands for the Lab's last publish."""
        times = [datetime.fromtimestamp(p.stat().st_mtime, UTC) for p in (self.root / "results").rglob("*") if p.is_file()]
        return max(times) if times else None

    def list(self, folder):
        d = self.root / folder
        return sorted(f"{folder}/{p.name}" for p in d.iterdir()) if d.is_dir() else []


def source(root: Path, fetch: bool = True, local: bool = False) -> Source:
    root = Path(root)
    if local or _git(root, "rev-parse", "--is-inside-work-tree")[0] != 0:
        return DirSource(root)
    if fetch:
        _git(root, "fetch", "--quiet", "origin", "main", timeout=120)
    has = _git(root, "rev-parse", "--verify", "--quiet", "origin/main")[0] == 0
    return GitSource(root, "origin/main" if has else "HEAD")


# ---------------- helpers ----------------
def _age(d: datetime | None, now: datetime) -> str:
    if d is None:
        return "unknown age"
    s = (now - d).total_seconds()
    return f"{s / 60:.0f} min old" if s < 7200 else f"{s / 3600:.1f} h old" if s < 172800 else f"{s / 86400:.1f} days old"


def _dur(text: str) -> timedelta:
    m = re.fullmatch(r"(?:(\d+)d)?\s*(?:(\d+)h)?\s*(?:(\d+)m)?", text.strip())
    if not m or not any(m.groups()):
        return timedelta(0)
    d, h, mi = (int(x or 0) for x in m.groups())
    return timedelta(days=d, hours=h, minutes=mi)


def _mmdd(text: str, ref: datetime) -> datetime | None:
    """'10-10 10:54' (HEALTH.md: no year) as the latest such time not after `ref` + a day."""
    try:
        d = datetime.strptime(f"{ref.year}-{text.strip()}", "%Y-%m-%d %H:%M").replace(tzinfo=UTC)
    except ValueError:
        return None
    return d.replace(year=d.year - 1) if d > ref + timedelta(days=1) else d


def trading_hours(d: datetime) -> bool:
    """FX and index hours: not from Friday 21:00 to Sunday 21:00 UTC."""
    wd, h = d.weekday(), d.hour
    return not (wd == 5 or (wd == 4 and h >= 21) or (wd == 6 and h < 21))


def _table(text: str, heading: str) -> list[list[str]]:
    """The rows of the `|a|b|` table under a `## heading`."""
    rows, inside = [], False
    for ln in (text or "").splitlines():
        if ln.startswith("## "):
            inside = ln[3:].startswith(heading)
            continue
        if inside and ln.startswith("|"):
            cells = [c.strip() for c in ln.strip().strip("|").split("|")]
            if cells and not set(cells[0]) <= set("-: ") and not (rows == [] and cells[0] in ("start UTC", "code")):
                rows.append(cells)
    return rows


# ---------------- the checks (KEEPER.md Task 1, in its order) ----------------
def publishing(src: Source, now: datetime) -> list[Check]:
    at = src.lab_commit_at()
    ok = at is not None and now - at <= PUBLISH_MAX
    return [Check("Publishing", ok, f"newest `lab:` commit {_age(at, now)} (limit 1 h)" if at else "no `lab:` commit found",
                  "" if ok else "git_status", "a stale lock stops publishing; then logs service=lab-sync")]


def reports(src: Source, now: datetime) -> list[Check]:
    out = []
    for name, (limit, when) in REPORT_MAX.items():
        path = f"results/{name}"
        at = src.changed_at(path) if src.read(path) is not None else None
        ok = at is not None and now - at <= limit
        svc = "lab-sync" if name == "LAB.md" else "analyzer"
        out.append(Check(f"Report {name} on time", ok, f"{path} {_age(at, now) if at else 'missing'} ({when}; late after "
                         f"{limit.total_seconds() / 3600:.0f} h)", "" if ok else f"logs service={svc}"))
    lab = src.read("results/LAB.md") or ""
    workers = next((ln for ln in lab.splitlines() if "**workers:**" in ln), "")
    behind = re.findall(r"([\w-]+) (\w+) \(older", workers) + [(m, "not started") for m in re.findall(r"([\w-]+) not started", workers)]
    behind = [b for b in behind if b[0] != "dashboard"]            # the panel is the PC's: often off, never a problem
    err = next((ln.split("**last git error:**", 1)[1].strip() for ln in lab.splitlines() if "**last git error:**" in ln), "")
    ok = bool(workers) and not behind and err in ("", "none")
    ev = ("no workers line in LAB.md" if not workers else
          "; ".join([f"{w} on {c}, not main's code" for w, c in behind] + ([f"git error: {err}"] if err not in ("", "none") else []))
          or "every Lab worker on main's code, no git error")
    out.append(Check("Lab workers on main's code", ok, ev, "" if ok else "git_status", "then logs service=lab-sync"))
    return out


def trader(src: Source, now: datetime, since: datetime) -> list[Check]:
    text = src.read("results/HEALTH.md")
    if text is None:
        return [Check("Trader (HEALTH.md)", False, "results/HEALTH.md missing", "logs service=analyzer")]
    ref = src.changed_at("results/HEALTH.md") or now
    gaps = []
    for row in _table(text, "GAPS"):
        if len(row) < 3:
            continue
        start, dur = _mmdd(row[0], ref), _dur(row[1])
        if start and start >= since and dur > GAP_MAX and trading_hours(start):
            gaps.append(f"{row[2]} {row[1]} from {row[0]} UTC")
    out = [Check("Trader: no long gap since", not gaps, "; ".join(gaps) or f"no GAP or RESTART over 30 min in trading hours "
                 f"since {since:%m-%d %H:%M} UTC", "" if not gaps else "trader_status", "then logs service=trader")]
    errs = []
    for row in _table(text, "ERRORS"):
        if len(row) >= 4 and (last := _mmdd(row[3], ref)) and last >= since:
            errs.append(f"{row[0]} {row[1]}× (last {row[3]} UTC)")
    out.append(Check("Trader: errors not growing", not errs, "; ".join(errs) or f"no Trader error since {since:%m-%d %H:%M} UTC",
                     "" if not errs else "logs service=trader lines=200"))
    stale = next((ln for ln in text.splitlines() if ln.startswith("stale:")), "")
    ok = stale.strip() == "stale: none"
    out.append(Check("Trader: bar data fresh", ok, stale or "no BAR DATA block in HEALTH.md", "" if ok else "logs service=research"))
    return out


def vps(src: Source, now: datetime) -> list[Check]:
    text = src.read(vpsinfo.RESULT)
    f = vpsinfo.parse(text or "")
    if f is None:
        return [Check("VPS snapshot (VPS.md)", False, f"{vpsinfo.RESULT} {'missing' if text is None else 'has no facts block'}"
                      " (scripts/lab_ops.py writes it every ~10 min)", "git_status", "then compose_ps")]
    at = _iso(str(f.get("at") or ""))
    ref = at or now                       # the snapshot's own time: its cron and Trader lines are as of then
    out = [Check("VPS snapshot fresh", at is not None and now - at <= VPS_MAX,
                 f"written {_age(at, now)} (every ~10 min, published every 15)", "git_status", "is the Lab publishing?")]
    cons = f.get("containers") or []
    down = [f"{c['service']} {c['state']}" + (f" (exit {c.get('exit_code')})" if c.get("exit_code") else "")
            for c in cons if c.get("state") != "running"]
    sick = [f"{c['service']} {c['health']}" for c in cons if c.get("health") == "unhealthy"]
    loop = [f"{c['service']} {c['restarts']} restarts, up {c['uptime_s'] // 60} min" for c in cons
            if (c.get("restarts") or 0) >= CRASH_LOOP[0] and c.get("uptime_s") is not None
            and c["uptime_s"] < CRASH_LOOP[1].total_seconds()]
    bad = down + sick + loop
    svc = (down + sick + loop)[0].split()[0] if bad else ""
    out.append(Check("Containers running", bool(cons) and not bad,
                     "; ".join(bad) if bad else f"{len(cons)} running, none restarting again and again" if cons else
                     "no container seen (Docker not reachable from lab_ops)", f"logs service={svc}" if bad else
                     "" if cons else "compose_ps"))
    full = [f"{c['service']} {c['mem_mib']:.0f} of {c['limit_mib']} MiB" for c in cons
            if c.get("limit_mib") and c.get("mem_mib") is not None and c["mem_mib"] >= MEM_FULL * c["limit_mib"]]
    out.append(Check("No container at its memory limit", not full, "; ".join(full) or "every container under 95% of its limit",
                     "stats" if full else ""))
    d = f.get("disk") or {}
    probs, ev = [], []
    if d.get("data_gb") is not None and d.get("data_limit_gb"):
        ev.append(f"data/ {d['data_gb']} of {d['data_limit_gb']} GB")
        if d["data_gb"] >= DATA_FULL * d["data_limit_gb"]:
            probs.append(f"data/ {d['data_gb']} GB is over 80% of LAB_DISK_GB {d['data_limit_gb']}")
    if d.get("disk_used_gb") is not None and d.get("disk_total_gb"):
        ev.append(f"disk {d['disk_used_gb']} of {d['disk_total_gb']} GB")
        if d["disk_used_gb"] >= DISK_FULL * d["disk_total_gb"]:
            probs.append(f"the disk is {100 * d['disk_used_gb'] / d['disk_total_gb']:.0f}% full")
    out.append(Check("Disk", not probs, "; ".join(probs or ev) or "not measured", "du" if probs else ""))
    g = f.get("checkout") or {}
    probs = []
    if g.get("stale_locks"):
        probs.append(f"stale lock file(s) {', '.join(g['stale_locks'])}")
    if g.get("branch") not in (None, "main"):
        probs.append(f"on branch {g['branch']}, not main")
    fetched = _iso(str(g.get("last_fetch") or ""))
    if g.get("behind") and (fetched is None or now - fetched > timedelta(minutes=15)):
        probs.append(f"{g['behind']} commit(s) behind main, last fetch {_age(fetched, now)}")
    out.append(Check("VPS checkout follows main", not probs, "; ".join(probs) or
                     f"{g.get('branch')} @ {g.get('commit')}, behind {g.get('behind')}, last fetch {_age(fetched, now)}",
                     "git_status" if probs else ""))
    cr, probs = f.get("cron") or {}, []
    for name, limit in CRON_MAX.items():
        r = cr.get(name)
        at_r = _iso(str((r or {}).get("at") or ""))
        if not r or at_r is None:
            probs.append(f"{name} has no run recorded")
        elif ref - at_r > limit:
            probs.append(f"{name} last ran {_age(at_r, ref).replace(' old', ' ago')} before the snapshot")
        elif r.get("exit"):
            probs.append(f"{name} exited {r['exit']}")
    out.append(Check("Cron jobs ran", not probs, "; ".join(probs) or "lab_ops, lab_watchdog, trader_autodeploy on time, exit 0",
                     "git_status" if probs else "", "cron itself is seen only on the VPS: a PC-only check (crontab -l)"))
    t, probs = f.get("trader") or {}, []
    seen = _iso(str(t.get("last_ok") or ""))
    if not t.get("online") or seen is None or ref - seen > TRADER_FRESH:
        probs.append(f"the Trader is not reporting (lab-sync saw it {_age(seen, ref).replace(' old', ' ago')} before the snapshot)")
    elif t.get("broker_connected") is False:
        probs.append("the Trader's broker connection is down")
    if t.get("lab_bundle") and t.get("bundle_applied") and t["lab_bundle"] not in (t.get("bundle_applied"), t.get("bundle_pending")):
        probs.append(f"its bundle {t['bundle_applied']} is not the Lab's {t['lab_bundle']}")
    out.append(Check("Trader online, bundle the Lab's", not probs, "; ".join(probs) or
                     f"{t.get('mode')}, {t.get('positions')} position(s), bundle {t.get('bundle_applied')}",
                     ("bundle" if "bundle" in " ".join(probs) else "trader_status") if probs else ""))
    r = f.get("research") or {}
    out.append(Check("Research", True, f"{(r.get('state') or '?').upper()} ({r.get('source') or '?'}"
                     f"{': ' + r['reason'] if r.get('reason') else ''}), queue {r.get('queue_tasks')} task(s)"
                     + (f", about {r['queue_eta_h']} h" if r.get("queue_eta_h") is not None else "")))
    return out


def errors(src: Source, now: datetime) -> list[Check]:
    text = src.read("results/ERRORS.md")
    if text is None:
        return [Check("Error list (ERRORS.md)", False, "results/ERRORS.md missing (scripts/lab_ops.py writes it)", "git_status")]
    m = re.search(r"Written (\d{4}-\d\d-\d\d \d\d:\d\d) UTC", text)
    at = datetime.strptime(m.group(1), "%Y-%m-%d %H:%M").replace(tzinfo=UTC) if m else src.changed_at("results/ERRORS.md")
    out = [Check("Error list fresh", at is not None and now - at <= ERRORS_MAX, f"results/ERRORS.md written {_age(at, now)}",
                 "git_status", "is the Lab publishing?")]
    burst = []
    for ln in text.splitlines():
        if (h := vpsinfo.ERR_HEAD_RE.match(ln)) and int(h.group("count")) >= ERROR_BURST[0]:
            last = _iso(h.group("last").strip().replace(" ", "T"))
            if last and now - last <= ERROR_BURST[1]:
                burst.append((h.group("svc"), f"{h.group('svc')} {h.group('count')}× in 24 h, last {h.group('last').strip()} UTC"))
    out.append(Check("No error repeating now", not burst, "; ".join(b for _, b in burst) or
                     f"no error group seen {ERROR_BURST[0]}+ times with one in the last hour",
                     f"logs service={burst[0][0]} lines=200" if burst else ""))
    return out


def harvester(src: Source, now: datetime) -> list[Check]:
    text = src.read("results/HARVESTER.md")
    if text is None:
        return [Check("Harvester", False, "results/HARVESTER.md missing", "logs service=harvester")]
    agent = next((ln.split("**Agent:**", 1)[1].strip() for ln in text.splitlines() if "**Agent:**" in ln), "?")
    probs = []
    if (m := re.search(r"running `([^`]+)` since (\S+)", agent)) and (st := _iso(m.group(2))) and now - st > HARVESTER_STUCK:
        probs.append(f"`{m.group(1)}` running for {_age(st, now).replace(' old', '')} (a topic is cut at 1 h)")
    failed = re.findall(r"^\| `([^`]+)` \| failed \(", text, re.M)
    if len(failed) >= HARVESTER_FAILED:
        probs.append(f"{len(failed)} topics failed: {', '.join(failed[:5])}")
    return [Check("Harvester", not probs, "; ".join(probs) or f"agent {agent}", "logs service=harvester" if probs else "")]


def nightly_tests(src: Source, now: datetime) -> list[Check]:
    text = src.read("results/TESTS.md")
    if text is None:
        return [Check("Nightly tests (TESTS.md)", False, "results/TESTS.md missing (the research service writes it after 03:00 UTC)",
                      "pytest path=tests", "if research was asleep all night, the run waits for it")]
    m = re.search(r"Written (\d{4}-\d\d-\d\d \d\d:\d\d) UTC", text)
    at = datetime.strptime(m.group(1), "%Y-%m-%d %H:%M").replace(tzinfo=UTC) if m else src.changed_at("results/TESTS.md")
    status = (re.search(r"\*\*Status:\*\* (\w+)", text) or [None, "?"])[1]
    counts = (re.search(r"\*\*Counts:\*\* (.*)", text) or [None, ""])[1].strip()
    stale = at is None or now - at > TESTS_MAX
    ok = status == "green" and not stale
    why = ([f"status {status}: {counts}"] if status != "green" else []) + ([f"written {_age(at, now)} (limit 36 h)"] if stale else [])
    return [Check("Nightly tests (TESTS.md)", ok, "; ".join(why) or f"all green: {counts}, written {_age(at, now)}",
                  "" if ok else "pytest path=tests", "" if ok else "the red tests and their last authors are in results/TESTS.md")]


def todo_shape(src: Source) -> list[Check]:
    text = src.read("TODO.md")
    if text is None:
        return []
    from . import todocheck
    bad = todocheck.check(text)
    return [Check("TODO.md shape", not bad, "; ".join(bad[:3]) + (f" (+{len(bad) - 3} more)" if len(bad) > 3 else "") or "sections once and in order, no task id twice",
                  "", "run `tradelab todo check`; fix the file (a pasted copy of a section is the usual cause)" if bad else "")]


def ops_answers(src: Source, now: datetime, since: datetime) -> list[Check]:
    bad, seen = [], 0
    for path in src.list("results/ops"):
        if not path.endswith(".md"):
            continue
        head = (src.read(path) or "").splitlines()[:2]
        m = re.search(r"^(OK|FAILED) \(([^)]*)\) \| ran (\d{4}-\d\d-\d\d \d\d:\d\d) UTC", head[1] if len(head) > 1 else "")
        if not m:
            continue
        ran = datetime.strptime(m.group(3), "%Y-%m-%d %H:%M").replace(tzinfo=UTC)
        if ran < since:
            continue
        seen += 1
        if m.group(1) == "FAILED" and m.group(2) != "refused":      # refused is an answer ("nothing to rebuild")
            bad.append(f"{Path(path).stem}: {head[0].removeprefix('# ops ').strip()} {m.group(2)}")
    return [Check("Ops answers", not bad, "; ".join(bad) or f"{seen} answer(s) since {since:%m-%d %H:%M} UTC, none failed",
                  "", "read results/ops/<id>.md; ask again with the same kind" if bad else "")]


def waiting(src: Source, now: datetime) -> list[Check]:
    """The 3-day rule: every strategy and formation that does not trade got an action within small_sample.check_days (research/waiting.py; owner,
    2026-10-18: no strategy hangs without an action on our side)."""
    from .research import waiting as W
    try:
        rs = W.rows(src, now.date())
    except (ValueError, OSError) as e:
        return [Check("The 3-day rule: strategies and formations move", False, f"research/waiting.py: {e}")]
    due = [r for r in rs if r.due]
    ev = "; ".join(f"{'' if r.kind == 'strategy' else 'formation '}{r.family} [{r.state}] {'last ' + str(r.last) if r.last else 'never'}" for r in due[:6])
    return [Check("The 3-day rule: strategies and formations move", not due, (ev + (f" (+{len(due) - 6} more)" if len(due) > 6 else "")) if due
                  else f"{len(rs)} strategies and formations not trading, every one acted on within 3 days or in the Lab's hands", "",
                  "run `tradelab waiting`: each due family's next action; then `tradelab waiting done <family> \"<what>\"`"
                  if due else "")]


def routines(src: Source, now: datetime) -> list[Check]:
    """Every routine ran on schedule (T-201): its newest dated entry in RAPORT.md is no older than two of its intervals plus an hour
    (once a day 49 h, twice 25 h, four times 13 h). Skipped: a routine with no `routine:` cron in control/agents.yaml or `enabled: false`."""
    import yaml
    agents_text, report = src.read("control/agents.yaml"), src.read("RAPORT.md")
    if agents_text is None:
        return []
    try:
        agents = yaml.safe_load(agents_text) or {}
    except yaml.YAMLError:
        return [Check("Every routine ran on schedule", False, "control/agents.yaml is unreadable")]
    sections: dict[str, list[datetime]] = {}
    name = None
    for line in (report or "").splitlines():
        if line.startswith("## "):
            name = line[3:].strip().lower()
            sections[name] = []
        m = re.match(r"- (\d{4}-\d\d-\d\d)(?: (\d\d:\d\d))? UTC\b", line)
        if m and name:
            sections[name].append(datetime.strptime(f"{m.group(1)} {m.group(2) or '00:00'}", "%Y-%m-%d %H:%M").replace(tzinfo=UTC))
    late, ran = [], 0
    for who in ("inventor", "developer", "keeper", "researcher", "executor"):
        cfg = agents.get(who)
        if not isinstance(cfg, dict) or not cfg.get("routine") or cfg.get("enabled") is False:
            continue
        hours = str(cfg["routine"]).split()[1].split(",")
        limit = timedelta(hours=2 * 24 / len(hours) + 1)
        last = max(sections.get(who, []), default=None)
        ran += 1
        if last is None:
            late.append(f"{who.title()} has no dated entry in RAPORT.md")
        elif now - last > limit:
            late.append(f"{who.title()} last wrote {last:%Y-%m-%d %H:%M} UTC ({_age(last, now)}, limit {limit // timedelta(hours=1)} h)")
    return [Check("Every routine ran on schedule", not late, "; ".join(late) or f"{ran} routines, each wrote its RAPORT.md entry within its limit",
                  "", "the routine's run on claude.ai (https://claude.ai/code/routines): switched off, out of credit or failing? Tell the owner (TODO.md For you)"
                  if late else "")]


def run(src: Source, now: datetime | None = None, since: datetime | None = None) -> list[Check]:
    now = now or datetime.now(UTC)
    since = since or now - timedelta(hours=24)
    return [*publishing(src, now), *reports(src, now), *trader(src, now, since), *vps(src, now), *errors(src, now),
            *harvester(src, now), *nightly_tests(src, now), *todo_shape(src), *ops_answers(src, now, since),
            *waiting(src, now), *routines(src, now)]


def parse_since(text: str | None, now: datetime) -> datetime | None:
    """`8h`, `30m`, `2d` back from now, or an ISO time."""
    if not text:
        return None
    if m := re.fullmatch(r"(\d+)\s*([mhd])", text.strip().lower()):
        return now - timedelta(**{{"m": "minutes", "h": "hours", "d": "days"}[m.group(2)]: int(m.group(1))})
    d = _iso(text)
    if d is None:
        raise ValueError(f"--since: {text!r} is not like 8h, 30m, 2d or 2026-10-11T08:00")
    return d


def render(checks: list[Check], where: str, now: datetime, since: datetime) -> str:
    failed = [c for c in checks if not c.ok]
    lines = [f"tradelab doctor · results/ on {where} · {now:%Y-%m-%d %H:%M} UTC · since {since:%m-%d %H:%M} UTC", ""]
    for c in checks:
        lines.append(f"{'PASS' if c.ok else 'FAIL'}  {c.name}: {c.evidence}")
        if not c.ok and c.look:
            lines.append(f"      look closer: tradelab ops ask {c.look} --wait")
        if not c.ok and c.hint:
            lines.append(f"      ({c.hint})")
    lines += ["", f"{len(failed)} of {len(checks)} checks failed" if failed else f"all {len(checks)} checks pass"]
    return "\n".join(lines)


def main(root: Path, fetch: bool = True, local: bool = False, since: str | None = None) -> int:
    now = datetime.now(UTC)
    start = parse_since(since, now) or now - timedelta(hours=24)
    src = source(root, fetch=fetch, local=local)
    checks = run(src, now, start)
    print(render(checks, src.where, now, start))
    return 2 if any(not c.ok for c in checks) else 0
