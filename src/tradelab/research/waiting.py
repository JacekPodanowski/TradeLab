"""The waiting list (owner, 2026-10-18): strategies and formations move, they never hang. THE 3-DAY RULE: every
strategy and every formation that is not trading, not archived and not in the Lab's hands gets an action from us at
least every 3 days. **3 days is a hard limit** (owner, 2026-10-18): HARD_DAYS below; control/evidence.yaml →
small_sample.check_days may only make it shorter. The list is sorted by the longest time without an action, so the
oldest is always on top.

Strategies: every family in control/portfolio.yaml that does not trade (`enabled: false`) and is not archived is on it, with its
state, the next action that state asks for, and the date of its last action. A family the Lab is still working on
(its trading version's backfill not finished, or its `<family>_wide` copy in backfill) runs no clock; every other one
needs an action at least every `small_sample.check_days` days (control/evidence.yaml), or `tradelab doctor` fails.

    backfill     a period of its trading version (1Y / 3Y / 5Y / 10Y) not finished: the Lab is at work
    widened      its `<family>_wide` copy (the same rule on more markets) is in backfill: the Lab is at work
    profitable   >= archive.min_trades on 10Y and 3Y, 5Y, 10Y all above 0: the demo section decides (EXECUTOR.md):
                 on when proven or a candidate whose placebo and stress passed, else what it still lacks
    small_pass   small_sample.min_trades .. archive.min_trades on 10Y, 3Y, 5Y, 10Y all above 0, and its win rate
                 beats its own break-even win rate (one-sided binomial at small_sample.conf): the small-sample route,
                 its placebo and 3x stress jobs first (research/candidates.py writes them), then the demo at
                 small_sample.size of the normal risk
    small        under archive.min_trades on 10Y and above 0 there, not passing: more trades (a `<family>_wide`
                 copy, more timeframes), a research topic, or the archive
    few_losing   under archive.min_trades on 10Y and not above 0: archive (the Lab's rule leaves these to the Executor)
    judged       >= archive.min_trades, not above 0 in every period: a better version, the evolver, or the archive

Formations: every formations/<id>.yaml and formations/discovered/<id>.yaml (the archive is never read):

    f_testing    `untested` or `testing`: the Formationer is at work
    f_widened    `needs_more_data` and its `<id>_wide` copy is untested or testing: the Lab is at work
    f_strategy   it has its strategy (`<id>_f` in control/portfolio.yaml): the strategy is on the list instead
    f_confirmed  `confirmed` without a strategy yet: write it (the Lab's formations/to_strategy.py, or by hand)
    f_more_data  `needs_more_data`, nothing pending: a sharper claim (a new formation on the one market whose by-track
                 rows show the edge), a strategy test, or the archive
    f_rejected   `rejected` and still here: archive it (`tradelab archive formation <id>`)

The last action is the newer of: the last commit touching strategies/<family>/ (a new version by anyone, the Lab
included; for a formation its file, which the Formationer commits with each result) and its line in research/waiting.yaml (`tradelab waiting done <family> "<what>"`). The break-even
win rate is average loss / (average win + average loss) of the 10Y trades after costs (analyzer/stats.py
`breakeven_wr`, the `be_wr` column of results/data/backtests.csv). Read only, except `record`.

Reads through a source with read(path), list(folder), changed_at(path) (doctor.py's GitSource / DirSource), so
`tradelab doctor` judges origin/main and `tradelab waiting` the working tree.
"""
from __future__ import annotations

import csv
import io
import re
import subprocess
from dataclasses import dataclass
from datetime import date, datetime
from math import comb
from pathlib import Path

import yaml

WAITING = "research/waiting.yaml"
PERIODS = ("1Y", "3Y", "5Y", "10Y")
JUDGED = ("3Y", "5Y", "10Y")
DEFAULTS = {"min_trades": 30, "conf": 0.90, "size": 0.25, "check_days": 3}
HARD_DAYS = 3                    # the 3-day rule's hard limit (owner, 2026-10-18): no setting makes it longer
NEXT = {
    "backfill": "nothing: the Lab is backfilling it",
    "widened": "nothing: the Lab is backfilling its _wide copy",
    "profitable": "the demo decision (EXECUTOR.md → the demo account, step 2): on, or what it still lacks",
    "small_pass": "its placebo and 3x stress jobs, then the demo at {size} size (EXECUTOR.md → the demo account, step 2b)",
    "small": "more trades: a <family>_wide copy or more timeframes; else a research topic or the archive",
    "few_losing": "archive it (tradelab archive), or one fixed version if it looks broken",
    "judged": "a better version (or the evolver), else the archive",
    "f_testing": "nothing: the Formationer is testing it",
    "f_widened": "nothing: the Lab is testing its _wide copy",
    "f_strategy": "nothing here: its strategy is on the list",
    "f_confirmed": "write its strategy (<id>_f), if the Lab has not",
    "f_more_data": "a sharper claim (a new formation on the market whose by-track rows show the edge), a strategy test, or the archive",
    "f_rejected": "archive it (tradelab archive formation <id>)",
}
CLOCK_FREE = ("backfill", "widened", "f_testing", "f_widened", "f_strategy")


@dataclass
class Row:
    family: str                                    # a family, or a formation id (kind "formation")
    version: int | None
    state: str
    why: str
    last: date | None
    did: str
    due: bool
    next: str
    kind: str = "strategy"
    age: int | None = None                         # days without an action (None: never acted on)
    clock: bool = True                             # False: in the Lab's hands, no clock

    @property
    def last_day(self) -> bool:
        """At the limit today: act now or it is over the limit tomorrow."""
        return self.clock and not self.due and self.age is not None and self.age >= HARD_DAYS


class Local:
    """The working tree, with commit dates from git (a checkout's file times say nothing)."""
    def __init__(self, root: Path):
        self.root = Path(root)

    def read(self, path: str) -> str | None:
        try:
            return (self.root / path).read_text(encoding="utf-8")
        except OSError:
            return None

    def list(self, folder: str) -> list[str]:
        d = self.root / folder
        return sorted(f"{folder}/{p.name}" for p in d.iterdir()) if d.is_dir() else []

    def changed_at(self, path: str) -> datetime | None:
        try:
            out = subprocess.run(["git", "-C", str(self.root), "log", "-1", "--format=%cI", "--", path],
                                 capture_output=True, text=True, timeout=30).stdout.strip()
            return datetime.fromisoformat(out) if out else None
        except (OSError, subprocess.TimeoutExpired, ValueError):
            return None


def rule(text: str | None) -> dict:
    """control/evidence.yaml → small_sample, plus archive.min_trades (the bounds are the owner's)."""
    doc = yaml.safe_load(text or "") or {}
    out = dict(DEFAULTS)
    for k, spec in (doc.get("small_sample") or {}).items():
        if k not in DEFAULTS:
            raise ValueError(f"control/evidence.yaml small_sample.{k}: unknown (known: {', '.join(DEFAULTS)})")
        v = spec.get("value") if isinstance(spec, dict) else spec
        lo, hi = (spec.get("min"), spec.get("max")) if isinstance(spec, dict) else (None, None)
        if (lo is not None and v < lo) or (hi is not None and v > hi):
            raise ValueError(f"control/evidence.yaml small_sample.{k}: {v} outside the owner's bounds [{lo}, {hi}]")
        out[k] = v
    if not 1 <= out["check_days"] <= HARD_DAYS:
        raise ValueError(f"small_sample.check_days {out['check_days']}: the 3-day rule is a hard limit (1 to {HARD_DAYS})")
    mt = (doc.get("archive") or {}).get("min_trades", 100)
    out["full_trades"] = int(mt.get("value") if isinstance(mt, dict) else mt)
    return out


def p_wins(wins: int, n: int, p0: float) -> float:
    """P(at least `wins` wins in `n` trades) for a strategy that wins `p0` of the time: one-sided binomial."""
    p0 = min(max(p0, 0.0), 1.0)
    return sum(comb(n, k) * p0 ** k * (1 - p0) ** (n - k) for k in range(wins, n + 1))


def version_rows(csv_text: str | None) -> dict[str, dict[str, dict]]:
    """{family@vN: {period: row}} of the whole-version rows (symbol ALL) of results/data/backtests.csv."""
    out: dict[str, dict[str, dict]] = {}
    for r in csv.DictReader(io.StringIO(csv_text or "")):
        if (r.get("symbol") or "ALL") == "ALL":
            out.setdefault(r["variant"], {})[r["period"]] = r
    return out


def _f(r: dict | None, key: str) -> float | None:
    try:
        return float(r[key]) if r and r.get(key) not in (None, "") else None
    except ValueError:
        return None


def judge(cells: dict[str, dict], rl: dict) -> tuple[str, str]:
    """One version's state and why, from its whole-version rows {period: row}."""
    if any(p not in cells for p in PERIODS):
        return "backfill", "periods done: " + (", ".join(p for p in PERIODS if p in cells) or "none")
    n10 = int(_f(cells["10Y"], "n") or 0)
    e = {p: _f(cells[p], "e") for p in JUDGED}
    every = all(x is not None and x > 0 and int(_f(cells[p], "n") or 0) > 0 for p, x in e.items())
    num = ", ".join(f"{p} {int(_f(cells[p], 'n') or 0)} tr {e[p]:+.3f}R" if e[p] is not None else f"{p} 0 tr"
                    for p in JUDGED)
    if n10 >= rl["full_trades"]:
        return ("profitable" if every else "judged"), num
    if not (e["10Y"] is not None and e["10Y"] > 0):
        return "few_losing", num
    wins, be = _f(cells["10Y"], "wins"), _f(cells["10Y"], "be_wr")
    if wins is None or be is None:
        return "small", num + "; no win rate published yet"
    p = p_wins(int(wins), n10, be / 100)
    test = f"{int(wins)} of {n10} won ({100 * wins / n10:.0f}%) vs break-even {be:.0f}%: p {p:.3f}"
    ok = n10 >= rl["min_trades"] and every and p <= 1 - rl["conf"]
    return ("small_pass" if ok else "small"), f"{num}; {test}"


def trading_version(entry: dict | None, versions: list[int]) -> int | None:
    from .sizing import trading_version as tv
    return tv(entry, versions)


def _versions(src, fam: str) -> list[int]:
    return sorted(int(m[1]) for p in src.list(f"strategies/{fam}") if (m := re.search(r"/v(\d+)\.tsf\.yaml$", p)))


def states(src) -> tuple[dict[str, tuple[int | None, str, str]], dict]:
    """({family: (trading version, state, why)} of every family not trading and not archived, the rule)."""
    rl = rule(src.read("control/evidence.yaml"))
    port = yaml.safe_load(src.read("control/portfolio.yaml") or "") or {}
    archived = set(port.get("archived") or [])
    vrows = version_rows(src.read("results/data/backtests.csv"))
    out: dict[str, tuple] = {}
    for fam, entry in (port.get("families") or {}).items():
        entry = entry if isinstance(entry, dict) else {}
        if entry.get("enabled") or fam in archived:
            continue
        ver = trading_version(entry, _versions(src, fam))
        state, why = judge(vrows.get(f"{fam}@v{ver}", {}), rl) if ver else ("backfill", "no version file")
        out[fam] = (ver, state, why)
    for fam, (ver, state, why) in list(out.items()):
        wide = out.get(f"{fam}_wide")
        if wide and wide[1] == "backfill" and state in ("small", "few_losing", "judged"):
            out[fam] = (ver, "widened", f"{why}; {fam}_wide in backfill")
    return out, rl


def formation_states(src, families: set[str]) -> dict[str, tuple[str, str, str]]:
    """{formation id: (its file, state, why)} of every formation not archived."""
    docs = {}
    for folder in ("formations", "formations/discovered"):
        for path in src.list(folder):
            if path.endswith(".yaml"):
                try:
                    doc = yaml.safe_load(src.read(path) or "") or {}
                except yaml.YAMLError:
                    doc = {}
                docs[path.rsplit("/", 1)[1][:-5]] = (path, doc if isinstance(doc, dict) else {})
    out = {}
    for fid, (path, doc) in docs.items():
        status = str(doc.get("status") or "untested")
        why = str((doc.get("results") or {}).get("why") or status)[:160]
        if any(f == f"{fid}_f" or re.fullmatch(rf"{re.escape(fid)}_f\d+", f) for f in families):
            state = "f_strategy"
        elif status in ("untested", "testing"):
            state = "f_testing"
        elif status == "confirmed":
            state = "f_confirmed"
        elif status == "rejected":
            state = "f_rejected"
        else:
            wide = docs.get(f"{fid}_wide")
            pending = wide and str(wide[1].get("status") or "untested") in ("untested", "testing")
            state = "f_widened" if pending else "f_more_data"
        out[fid] = (path, state, why)
    return out


def rows(src, today: date | None = None) -> list[Row]:
    today = today or date.today()
    st, rl = states(src)
    log = yaml.safe_load(src.read(WAITING) or "") or {}
    port = yaml.safe_load(src.read("control/portfolio.yaml") or "") or {}
    items = [(fam, ver, state, why, f"strategies/{fam}", "strategy") for fam, (ver, state, why) in st.items()]
    items += [(fid, None, state, why, path, "formation")
              for fid, (path, state, why) in formation_states(src, set(port.get("families") or {})).items()]
    out = []
    for fam, ver, state, why, path, kind in items:
        mine = log.get(fam) if isinstance(log.get(fam), dict) else {}
        dates = []
        if mine.get("date"):
            dates.append((date.fromisoformat(str(mine["date"])), str(mine.get("did") or "")))
        at = src.changed_at(path) if state not in CLOCK_FREE else None
        if at:
            dates.append((at.date(), "a version file changed" if kind == "strategy" else "its file changed (a result or an edit)"))
        last, did = max(dates) if dates else (None, "")
        clock = state not in CLOCK_FREE
        age = (today - last).days if last else None
        due = clock and (age is None or age > rl["check_days"])
        out.append(Row(fam, ver, state, why, last, did, due, NEXT[state].format(size=rl["size"]), kind, age, clock))
    # the longest without an action first (never acted on = the longest), then what the Lab holds
    return sorted(out, key=lambda r: (not r.clock, -(10 ** 6 if r.age is None else r.age), r.kind, r.family))


def record(root: Path, family: str, did: str, today: date | None = None) -> None:
    """research/waiting.yaml: the family's last action (one line each, the newest replaces the older)."""
    p = Path(root) / WAITING
    doc = yaml.safe_load(p.read_text(encoding="utf-8")) if p.exists() else None
    doc = doc or {}
    doc[family] = {"date": (today or date.today()).isoformat(), "did": did}
    head = ("# The waiting list's last actions (research/waiting.py; owner, 2026-10-18): one line per family that does not\n"
            "# trade, written by `tradelab waiting done <family> \"<what>\"`. A new version file counts by itself.\n")
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(head + yaml.safe_dump(dict(sorted(doc.items())), sort_keys=False, allow_unicode=True, width=200),
                 encoding="utf-8")


def render(rs: list[Row], today: date, every: list[Row] | None = None) -> str:
    """`rs` with the longest without an action on top: OVER = past the 3-day limit, LAST DAY = at it today; the header
    counts `every` (the whole list when `rs` is a part of it)."""
    every = rs if every is None else every
    over, last_day = sum(r.due for r in every), sum(r.last_day for r in every)
    lines = [f"The 3-day rule on {today}: {len(every)} strategies and formations not "
             f"trading; {over} OVER the 3-day limit, {last_day} on their LAST DAY. The longest without an action first.", ""]
    for r in rs:
        mark = "OVER    " if r.due else "LAST DAY" if r.last_day else "        "
        wait = ("never acted on" if r.age is None else f"{r.age} d without an action") if r.clock else "the Lab's hands"
        name = f"{r.family}@v{r.version}" if r.kind == "strategy" else f"formation {r.family}"
        lines.append(f"{mark} {wait:<22} {name} [{r.state}] {r.why}")
        last = f"{r.last} ({r.did})" if r.last else "never"
        lines.append(f"{'':32}last action {last} · next: {r.next}")
    return "\n".join(lines)


def small_passers(root: Path) -> list[str]:
    """family@vN of every trading version on the small-sample route (research/candidates.py writes their jobs)."""
    return [f"{fam}@v{ver}" for fam, (ver, state, _) in states(Local(root))[0].items() if state == "small_pass"]
