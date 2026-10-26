"""`tradelab events check` and `tradelab events add`: the guard on the event calendar, and the way dates get in.

The calendar (events.py) is only worth as much as its dates: a wrong event time is a wrong test, and a missing
release month is a silent hole in an event study. So:

* **check** reads every `config/events/<year>.yaml` and separates **errors** (the file is wrong: a kind we don't
  know, a date in the wrong year, the same event twice, a derived event that no longer matches its rule, a
  published kind with no source URL, an event on a weekend) from **notes** (it may be right but it is unusual: a
  weekday or a time the kind doesn't normally have, a date outside its normal part of the month, a year not fully
  entered). Errors always fail; `--strict` fails on the notes too, which is how we will demand full coverage of a
  year once its dates are in.
* **add** takes the text of the official schedule page (pasted or in a file), pulls the dates out of it, and
  writes them into the year's file with the URL they came from. The dates are never typed from memory: the
  sources are in `events.KINDS` and only a session that can reach them enters a year (docs/EVENTS.md).
"""
from __future__ import annotations

import re
from datetime import date
from pathlib import Path

from . import events as ev

MONTHS = {m: n for n, m in enumerate(
    ["january", "february", "march", "april", "may", "june", "july", "august", "september", "october",
     "november", "december"], 1)}
MONTHS.update({m[:3]: n for m, n in list(MONTHS.items())})
MONTHS["sept"] = 9                       # the BLS and the Fed both write "Sept."
MONTH_RE = "(?:" + "|".join(sorted(MONTHS, key=len, reverse=True)) + r")\.?"
DASH = r"\s*(?:[-–—]|to)\s*"

# In this order; each pattern takes the LAST day of a range, which for a central bank is the decision day. Every
# day and year group ends in (?!\d) so that a lone year in a table ("Jan. 2026", the reference month of a BLS row)
# cannot be read as a day: "20" out of "2026" would silently put the event on the 20th.
DAY = r"(?P<d>\d{1,2})(?!\d)"
YEAR = r"(?:,?\s*(?P<y>\d{4})(?!\d))?"
PATTERNS = [
    re.compile(r"(?P<y>\d{4})-(?P<m>\d{1,2})-(?P<d>\d{1,2})(?!\d)"),
    re.compile(rf"\b(?P<m0>{MONTH_RE})\s+(?P<d0>\d{{1,2}}){DASH}(?P<m>{MONTH_RE})\s+{DAY}{YEAR}", re.I),
    re.compile(rf"\b(?P<m>{MONTH_RE})\s+(?P<d0>\d{{1,2}}){DASH}{DAY}{YEAR}", re.I),
    re.compile(rf"\b(?P<m>{MONTH_RE})\s+{DAY}(?:st|nd|rd|th)?{YEAR}", re.I),
    re.compile(rf"\b(?P<d>\d{{1,2}})(?!\d)(?:st|nd|rd|th)?\s+(?P<m>{MONTH_RE}){YEAR}", re.I),
]


def dates_from_text(text: str, year: int) -> tuple[list[date], list[str]]:
    """Every date the pasted schedule names, kept to `year`. A range gives its last day (a two-day FOMC meeting
    decides on the second). Returns the dates, sorted and unique, and what was skipped."""
    left, other = text, 0
    found: list[date] = []
    for pattern in PATTERNS:
        for m in list(pattern.finditer(left)):
            g = m.groupdict()
            month = int(g["m"]) if g["m"].isdigit() else MONTHS.get(g["m"].lower().rstrip("."), 0)
            y = int(g["y"]) if g.get("y") else year
            try:
                day = date(y, month, int(g["d"]))
            except ValueError:
                continue
            if day.year == year:
                found.append(day)
            else:
                other += 1
        left = pattern.sub(lambda m: " " * len(m.group(0)), left)
    notes = [f"{other} date(s) outside {year} skipped"] if other else []
    return sorted(set(found)), notes


def spec_problems(kind: str, events: list[ev.Event], year: int) -> list[str]:
    """What is unusual about these events of one kind: the notes of `check` (never a reason to refuse by itself)."""
    spec = ev.KINDS[kind]
    out: list[str] = []
    for e in events:
        if spec.weekdays and e.day.weekday() not in spec.weekdays:
            days = ", ".join("Mon Tue Wed Thu Fri Sat Sun".split()[w] for w in spec.weekdays)
            out.append(f"{e.label}: a {e.day:%A}, not the usual {days}")
        if spec.time and e.time != spec.time:
            out.append(f"{e.label}: {e.time}, not the published {spec.time}")
        lo, hi = spec.days
        if not lo <= e.day.day <= hi:
            out.append(f"{e.label}: day {e.day.day} of the month, outside the usual {lo}-{hi}")
    if spec.a_year and len(events) != spec.a_year:
        out.append(f"{kind} {year}: {len(events)} of {spec.a_year} entered")
    return out


def check(years: list[int] | None = None, root: Path | None = None) -> tuple[list[str], list[str], dict]:
    """(errors, notes, coverage) over those years (default: every file in config/events/)."""
    errors: list[str] = []
    notes: list[str] = []
    coverage: dict[int, dict[str, int]] = {}
    empty: dict[str, list[int]] = {}
    found = ev.known_years(root)
    want = years or found
    if not found:
        errors.append(f"no calendar: {ev.events_dir(root)} has no <year>.yaml file")
    for y in want:
        path = ev.year_file(y, root)
        if not path.exists():
            errors.append(f"{y}: no config/events/{y}.yaml")
            continue
        try:
            events, sources = ev.load_year(y, root)
        except (OSError, ValueError) as exc:
            errors.append(f"{y}: {exc}")
            continue
        seen: set[tuple[str, date]] = set()
        for e in events:
            if (e.kind, e.day) in seen:
                errors.append(f"{y}: {e.kind} on {e.day} twice")
            seen.add((e.kind, e.day))
            if e.day.weekday() > 4:
                errors.append(f"{y}: {e.label} falls on a {e.day:%A}")
        by_kind: dict[str, list[ev.Event]] = {}
        for e in events:
            by_kind.setdefault(e.kind, []).append(e)
        coverage[y] = {k: len(v) for k, v in by_kind.items()}
        want_derived = {(e.kind, e.day, e.time, e.name) for e in ev.derive_year(y)}
        got_derived = {(e.kind, e.day, e.time, e.name) for e in events if e.kind in ev.DERIVED}
        for kind, day, time, name in sorted(want_derived - got_derived, key=lambda x: (x[1], x[0])):
            errors.append(f"{y}: the rule says {kind} {day} {time} {name}".rstrip() +
                          " — the file doesn't (run `tradelab events derive --write`)")
        for kind, day, time, name in sorted(got_derived - want_derived, key=lambda x: (x[1], x[0])):
            errors.append(f"{y}: the file says {kind} {day} {time} {name}".rstrip() + " — the rule doesn't")
        for kind, got in sorted(by_kind.items()):
            if kind in ev.DERIVED:
                continue
            if not sources.get(kind):
                errors.append(f"{y}: {kind} has {len(got)} events and no `sources: {kind}:` URL (where are they from?)")
            notes.extend(spec_problems(kind, got, y))
        for kind in ev.PUBLISHED:
            if kind not in by_kind:
                empty.setdefault(kind, []).append(y)
    for kind, ys in empty.items():                                 # one line a kind, not one a year: 88 lines of noise
        notes.append(f"{kind}: nothing entered yet for {_span(ys)} (its schedule: {ev.KINDS[kind].source})")
    return errors, notes, coverage


def _span(years: list[int]) -> str:
    """"2016-2026", or the years themselves when they are not one run."""
    return f"{years[0]}-{years[-1]}" if years == list(range(years[0], years[-1] + 1)) else \
        ", ".join(str(y) for y in years)


def coverage_table(coverage: dict) -> list[str]:
    """One line per kind: how many events each year has, against how many a full year has."""
    years = sorted(coverage)
    out = [f"{'kind':<16}" + "".join(f"{y:>6}" for y in years) + "   a year"]
    for kind in list(ev.PUBLISHED) + list(ev.DERIVED):
        spec = ev.KINDS[kind]
        row = "".join(f"{coverage[y].get(kind, 0):>6}" for y in years)
        out.append(f"{kind:<16}{row}   {spec.a_year or '-'}")
    return out


def add(kind: str, year: int, text: str, source: str, time: str | None = None, root: Path | None = None,
        force: bool = False) -> tuple[list[date], list[str], Path | None]:
    """Enter one kind's dates for one year from the text of its official schedule.

    Returns the dates read, the problems found, and the file written (None when the problems stopped it:
    `force` writes anyway, for a year the schedule really does have an odd count)."""
    if kind not in ev.KINDS:
        return [], [f"unknown kind {kind!r} (known: {', '.join(sorted(ev.KINDS))})"], None
    if kind in ev.DERIVED:
        return [], [f"{kind} is derived: `tradelab events derive --year {year} --write` writes it"], None
    spec = ev.KINDS[kind]
    if not (time or spec.time):
        return [], [f"{kind} has no published time of its own: give --time HH:MM (the page says it)"], None
    if not source.startswith("http"):
        return [], ["--source must be the URL of the official schedule page"], None
    days, problems = dates_from_text(text, year)
    if not days:
        return [], problems + [f"no date of {year} in the text"], None
    events = [ev.make_event(kind, d, time) for d in days]
    problems += spec_problems(kind, events, year)
    if problems and not force:
        return days, problems, None
    return days, problems, ev.replace_kinds(year, (kind,), events, source, root)
