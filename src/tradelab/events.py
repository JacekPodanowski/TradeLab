"""The event calendar: the scheduled market events we want to trade or avoid (the Event Lab part 1, docs/EVENTS.md).

`config/events/<year>.yaml` holds one line per event: its kind (FOMC, CPI, NFP, PCE, GDP, ECB, BOE, BOJ, the US
market's holidays and half days, the monthly option expiry, the quarterly index rebalance), the date and the local
time it is published, and nothing else: **never a forecast and never a value** (IDEAS.md D-02, owner 2026-10-25),
so the calendar is not a second price source.

Two kinds of line live in those files:

* **derived** (US_HOLIDAY, US_HALF_DAY, PRE_HOLIDAY, OPEX, INDEX_REBALANCE): a rule writes them (`derive_year`), so they can be
  rebuilt for any year and a hand edit is caught by `tradelab events check`. The NYSE rules here were checked once,
  on 2026-10-26, against `exchange_calendars` 4.13.2 (XNYS): the 105 closures and 23 early closes of 2016-2026 match
  one for one (docs/EVENTS.md).
* **published** (every other kind): the dates come from the central bank's or statistics office's own schedule, and
  are entered with `tradelab events add` (eventscheck.py) with the URL they came from. We never guess a release date:
  a wrong event time is a wrong test.

The engine (part 2) reads one `Calendar`: `minutes_to`, `minutes_since` and `on_day` are point in time, and the
schedules themselves are published months ahead, so knowing the next FOMC date is no lookahead.
"""
from __future__ import annotations

import bisect
import re
from dataclasses import dataclass
from datetime import UTC, date, datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

import numpy as np
import yaml

NY = "America/New_York"
MIN = 60.0                       # seconds in a minute (the engine counts minutes)
FIRST_YEAR = 2016                # our bars start in 2016 (control/symbols.yaml)


@dataclass(frozen=True)
class Kind:
    """One kind of event: where its clock is, when it normally falls, and which official list its dates come from."""
    label: str
    tz: str
    time: str | None                  # the published local time; None = it varies, every event carries its own
    weekdays: tuple[int, ...]         # the weekdays it normally falls on (Monday 0); () = any working day
    days: tuple[int, int]             # the normal day-of-month window
    a_year: int                       # how many we expect in a full year (0 = it varies)
    source: str                       # the official schedule the dates come from
    derived: bool = False             # written by derive_year() from a rule, not from a published list
    day_event: bool = False           # the day matters, not the minute (a market holiday)


KINDS: dict[str, Kind] = {
    "FOMC": Kind("FOMC rate decision", NY, "14:00", (1, 2, 3), (1, 31), 8,
                 "https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm"),
    "CPI": Kind("US CPI", NY, "08:30", (), (8, 20), 12,
                "https://www.bls.gov/schedule/news_release/cpi.htm"),
    "NFP": Kind("US employment situation (non-farm payrolls)", NY, "08:30", (4,), (1, 14), 12,
                "https://www.bls.gov/schedule/news_release/empsit.htm"),
    "PCE": Kind("US personal income and outlays (PCE prices)", NY, "08:30", (), (18, 31), 12,
                "https://www.bea.gov/news/schedule"),
    "GDP": Kind("US GDP estimate", NY, "08:30", (), (18, 31), 12,
                "https://www.bea.gov/news/schedule"),
    "ECB": Kind("ECB rate decision", "Europe/Berlin", None, (3,), (1, 31), 8,
                "https://www.ecb.europa.eu/press/calendars/mgcgc/html/index.en.html"),
    "BOE": Kind("Bank of England rate decision", "Europe/London", "12:00", (3,), (1, 31), 8,
                "https://www.bankofengland.co.uk/monetary-policy/upcoming-mpc-dates"),
    "BOJ": Kind("Bank of Japan rate decision", "Asia/Tokyo", None, (), (1, 31), 8,
                "https://www.boj.or.jp/en/mopo/mpmsche_minu/index.htm"),
    "US_HOLIDAY": Kind("US equity market closed", NY, "00:00", (), (1, 31), 0,
                       "https://www.nyse.com/markets/hours-calendars", derived=True, day_event=True),
    "US_HALF_DAY": Kind("US equity market closes early (13:00 New York)", NY, "13:00", (), (1, 31), 0,
                        "https://www.nyse.com/markets/hours-calendars", derived=True),
    "PRE_HOLIDAY": Kind("last US trading day before a market closure (closes 16:00 New York)", NY, "16:00", (0, 1, 2, 3, 4),
                        (1, 31), 0, "https://www.nyse.com/markets/hours-calendars", derived=True),
    "OPEX": Kind("monthly option expiry", NY, "16:00", (3, 4), (14, 22), 12,
                 "https://www.cboe.com/exchange_calendar/", derived=True),
    "INDEX_REBALANCE": Kind("quarterly expiry (triple witching) and index rebalance", NY, "16:00", (3, 4), (14, 22), 4,
                            "https://www.cboe.com/exchange_calendar/", derived=True),
}

DERIVED = tuple(k for k, s in KINDS.items() if s.derived)
PUBLISHED = tuple(k for k, s in KINDS.items() if not s.derived)


@dataclass(frozen=True)
class Event:
    """One scheduled event, at one instant: `ts` is epoch seconds UTC (a day event: midnight in its own zone)."""
    kind: str
    day: date
    time: str
    tz: str
    name: str
    ts: float

    @property
    def label(self) -> str:
        return f"{self.day} {self.time} {self.tz} {self.kind}" + (f" ({self.name})" if self.name else "")


def event_ts(day: date, time: str, tz: str) -> float:
    """The instant an event happens, epoch seconds UTC (the zone's own clock, so DST is handled)."""
    h, m = (int(x) for x in time.split(":"))
    return datetime(day.year, day.month, day.day, h, m, tzinfo=ZoneInfo(tz)).timestamp()


def make_event(kind: str, day: date, time: str | None = None, name: str = "", tz: str | None = None) -> Event:
    """One event of a known kind, its time and zone taken from the kind unless given."""
    spec = KINDS.get(kind)
    if spec is None:
        raise ValueError(f"unknown event kind {kind!r} (known: {', '.join(sorted(KINDS))})")
    t = time or spec.time
    if t is None:
        raise ValueError(f"{kind} has no published time of its own: give the event's time")
    zone = tz or spec.tz
    return Event(kind, day, t, zone, name, event_ts(day, t, zone))


# ---------------- the calendar: what the engine asks (part 2) ----------------

class Calendar:
    """Every event we know, asked by kind and by time. Point in time: `minutes_to` looks only at the schedule."""

    def __init__(self, events: list[Event], sources: dict[int, dict[str, str]] | None = None) -> None:
        self.events = sorted(events, key=lambda e: (e.ts, e.kind))
        self.sources = sources or {}
        self._by_kind: dict[str, list[Event]] = {}
        for e in self.events:
            self._by_kind.setdefault(e.kind, []).append(e)
        self._ts: dict[str, list[float]] = {k: [e.ts for e in v] for k, v in self._by_kind.items()}
        self._days: dict[str, set[date]] = {k: {e.day for e in v} for k, v in self._by_kind.items()}

    def __len__(self) -> int:
        return len(self.events)

    def kinds(self) -> list[str]:
        return sorted(self._by_kind)

    def of(self, kind: str) -> list[Event]:
        return list(self._by_kind.get(kind, ()))

    def next(self, ts: float, kind: str) -> Event | None:
        """The first event of `kind` at or after `ts`."""
        times, events = self._ts.get(kind), self._by_kind.get(kind)
        if not times:
            return None
        i = bisect.bisect_left(times, ts)
        return events[i] if i < len(events) else None

    def last(self, ts: float, kind: str) -> Event | None:
        """The last event of `kind` at or before `ts`."""
        times, events = self._ts.get(kind), self._by_kind.get(kind)
        if not times:
            return None
        i = bisect.bisect_right(times, ts)
        return events[i - 1] if i else None

    def minutes_to(self, ts: float, kind: str) -> float | None:
        """Minutes until the next event of `kind` (None when the calendar has none after `ts`: unknown, not zero)."""
        e = self.next(ts, kind)
        return None if e is None else (e.ts - ts) / MIN

    def minutes_since(self, ts: float, kind: str) -> float | None:
        """Minutes since the last event of `kind` (None when the calendar has none before `ts`)."""
        e = self.last(ts, kind)
        return None if e is None else (ts - e.ts) / MIN

    def on_day(self, ts: float, kind: str, tz: str | None = None) -> bool:
        """Is `ts` on the local day of an event of `kind`? (a market holiday, a half day: the day is the event)."""
        days = self._days.get(kind)
        if not days:
            return False
        zone = tz or KINDS[kind].tz if kind in KINDS else tz or "UTC"
        return datetime.fromtimestamp(ts, UTC).astimezone(ZoneInfo(zone)).date() in days

    def between(self, t0: float, t1: float, kinds: tuple[str, ...] | None = None) -> list[Event]:
        """Every event in [t0, t1), of these kinds or of all."""
        return [e for e in self.events if t0 <= e.ts < t1 and (kinds is None or e.kind in kinds)]

    def years(self) -> list[int]:
        return sorted({e.day.year for e in self.events})

    # ---- over a whole series of bar close times (the engine's reading, part 2) ----
    # The calendar is silent on a kind in a year it holds none of: there the answer is unknown (NaN), never 0 or
    # false. `minutes_to` / `minutes_since` are known only when the bar's year, the event's year and every year
    # between hold events of that kind, so a gap (FOMC entered for 2026 only) never makes a 2018 bar look calm.

    def _local(self, ts: np.ndarray, kind: str) -> tuple[np.ndarray, np.ndarray]:
        """Each time's local day number and year in the kind's zone."""
        from .strategy.series import local_time
        day = local_time(np.asarray(ts, dtype=np.int64), KINDS[kind].tz if kind in KINDS else "UTC").day
        return day, day.astype("datetime64[D]").astype("datetime64[Y]").astype(np.int64) + 1970

    def _blocks(self, kind: str, years: np.ndarray) -> np.ndarray:
        """Per year, the id of the run of consecutive covered years it is in (-1: the kind has no event that year)."""
        covered = sorted({e.day.year for e in self._by_kind.get(kind, ())})
        if not covered or not len(years):
            return np.full(len(years), -1, dtype=np.int64)
        lo, hi = covered[0], covered[-1]
        block = np.full(hi - lo + 1, -1, dtype=np.int64)
        run = 0
        for y in covered:
            run += 1 if y - 1 not in covered else 0
            block[y - lo] = run
        inside = (years >= lo) & (years <= hi)
        return np.where(inside, block[np.clip(years - lo, 0, hi - lo)], -1)

    def _gap(self, ts: np.ndarray, kind: str, ahead: bool) -> np.ndarray:
        ts = np.asarray(ts, dtype=np.float64)
        out = np.full(len(ts), np.nan)
        events = self._by_kind.get(kind)
        if not events or not len(ts):
            return out
        times = np.asarray(self._ts[kind])
        ev_year = np.array([e.day.year for e in events], dtype=np.int64)
        if ahead:
            j = np.searchsorted(times, ts, side="left")
            ok = j < len(times)
        else:
            j = np.searchsorted(times, ts, side="right") - 1
            ok = j >= 0
        jj = np.clip(j, 0, len(times) - 1)
        _, bar_year = self._local(ts, kind)
        b_bar, b_ev = self._blocks(kind, bar_year), self._blocks(kind, ev_year[jj])
        ok &= (b_bar >= 0) & (b_bar == b_ev)
        gap = (times[jj] - ts) if ahead else (ts - times[jj])
        out[ok] = gap[ok] / MIN
        return out

    def minutes_to_series(self, ts: np.ndarray, kind: str) -> np.ndarray:
        """Minutes from each time to the next event of `kind` (0 at the event itself); NaN where the calendar is silent."""
        return self._gap(ts, kind, ahead=True)

    def minutes_since_series(self, ts: np.ndarray, kind: str) -> np.ndarray:
        """Minutes from the last event of `kind` to each time (0 at the event itself); NaN where the calendar is silent."""
        return self._gap(ts, kind, ahead=False)

    def on_day_series(self, ts: np.ndarray, kind: str) -> np.ndarray:
        """1.0 on the kind's local day of one of its events, 0.0 on another day of a year it covers, NaN otherwise."""
        ts = np.asarray(ts, dtype=np.float64)
        events = self._by_kind.get(kind)
        if not events or not len(ts):
            return np.full(len(ts), np.nan)
        day, year = self._local(ts, kind)
        days = np.array(sorted({(e.day - date(1970, 1, 1)).days for e in events}), dtype=np.int64)
        hit = np.isin(day, days).astype(np.float64)
        return np.where(self._blocks(kind, year) >= 0, hit, np.nan)


# ---------------- the files ----------------

def events_dir(root: Path | None = None) -> Path:
    """config/events/ (in the repo and in the Trader's image: the bundle carries it, part 4)."""
    from .paths import repo_root
    return Path(root or repo_root()) / "config" / "events"


def year_file(year: int, root: Path | None = None) -> Path:
    return events_dir(root) / f"{year}.yaml"


def read_doc(path: Path) -> dict:
    """One year's file as it stands, nothing checked (the checker reports, the loader refuses)."""
    doc = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    if not isinstance(doc, dict):
        raise ValueError(f"{path.name}: not a mapping")
    return doc


def _as_date(value: object, where: str) -> date:
    if isinstance(value, datetime):
        return value.date()
    if isinstance(value, date):
        return value
    if isinstance(value, str):
        try:
            return date.fromisoformat(value.strip())
        except ValueError:
            pass
    raise ValueError(f"{where}: {value!r} is not a date (YYYY-MM-DD)")


TIME = re.compile(r"^([01]\d|2[0-3]):([0-5]\d)$")


def parse_event(row: object, year: int, where: str) -> Event:
    """One `events:` line into an Event, or ValueError saying what is wrong with it."""
    if not isinstance(row, dict):
        raise ValueError(f"{where}: {row!r} is not a mapping")
    kind = str(row.get("kind", "")).strip()
    spec = KINDS.get(kind)
    if spec is None:
        raise ValueError(f"{where}: unknown kind {kind!r} (known: {', '.join(sorted(KINDS))})")
    day = _as_date(row.get("date"), where)
    if day.year != year:
        raise ValueError(f"{where}: {day} is not in {year}")
    time = str(row.get("time") or spec.time or "").strip()
    if not TIME.match(time):
        raise ValueError(f"{where}: time {row.get('time')!r} is not HH:MM")
    tz = str(row.get("tz") or spec.tz)
    try:
        ZoneInfo(tz)
    except Exception as exc:                                   # noqa: BLE001 - any zoneinfo failure is the same fault
        raise ValueError(f"{where}: unknown time zone {tz!r}") from exc
    return Event(kind, day, time, tz, str(row.get("name") or ""), event_ts(day, time, tz))


def load_year(year: int, root: Path | None = None) -> tuple[list[Event], dict[str, str]]:
    """One year's events and its `sources:` map; ValueError on anything the file gets wrong."""
    path = year_file(year, root)
    doc = read_doc(path)
    if int(doc.get("year", year)) != year:
        raise ValueError(f"{path.name}: says year {doc.get('year')}")
    rows = doc.get("events") or []
    if not isinstance(rows, list):
        raise ValueError(f"{path.name}: events: is not a list")
    events = [parse_event(r, year, f"{path.name} event {n}") for n, r in enumerate(rows, 1)]
    sources = {str(k): str(v) for k, v in (doc.get("sources") or {}).items()}
    return events, sources


_CACHE: dict[tuple[str, tuple[int, ...]], tuple[tuple[int, ...], Calendar]] = {}


def known_years(root: Path | None = None) -> list[int]:
    """Every year config/events/ has a file for."""
    d = events_dir(root)
    return sorted(int(p.stem) for p in d.glob("*.yaml") if p.stem.isdigit()) if d.is_dir() else []


def load_calendar(years: list[int] | None = None, root: Path | None = None) -> Calendar:
    """The calendar of those years (default: every file in config/events/), read again only when a file changed."""
    want = tuple(years) if years else tuple(known_years(root))
    key = (str(events_dir(root)), want)
    stamps = tuple(year_file(y, root).stat().st_mtime_ns if year_file(y, root).exists() else 0 for y in want)
    hit = _CACHE.get(key)
    if hit is not None and hit[0] == stamps:
        return hit[1]
    events: list[Event] = []
    sources: dict[int, dict[str, str]] = {}
    for y in want:
        got, src = load_year(y, root)
        events.extend(got)
        sources[y] = src
    cal = Calendar(events, sources)
    _CACHE[key] = (stamps, cal)
    return cal


HEADER = """# The event calendar for {year} (the Event Lab, docs/EVENTS.md). Times only, never a forecast or a value.
#
# The derived kinds ({derived}) are written by `tradelab events derive --year {year} --write`;
# every other kind is entered from its official schedule with `tradelab events add` and keeps its URL in `sources:`.
# `tradelab events check` must stay clean: it is the guard against a wrong event time, which is a wrong test.
"""


def dump_year(year: int, events: list[Event], sources: dict[str, str]) -> str:
    """One year's file as text: one readable line per event, sorted by time (small diffs, easy review)."""
    out = [HEADER.format(year=year, derived=", ".join(DERIVED)), f"year: {year}\n"]
    if sources:
        out.append("sources:\n")
        out.extend(f"  {k}: {v}\n" for k, v in sorted(sources.items()))
    out.append("events:\n")
    for e in sorted(events, key=lambda e: (e.ts, e.kind)):
        line = f"  - {{kind: {e.kind}, date: {e.day.isoformat()}, time: \"{e.time}\""
        if e.tz != KINDS[e.kind].tz:
            line += f", tz: {e.tz}"
        if e.name:
            line += f", name: \"{e.name}\""
        out.append(line + "}\n")
    return "".join(out)


def write_year(year: int, events: list[Event], sources: dict[str, str], root: Path | None = None) -> Path:
    """Write config/events/<year>.yaml (the whole year: the caller keeps the kinds it is not replacing)."""
    path = year_file(year, root)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(dump_year(year, events, sources), encoding="utf-8", newline="\n")
    _CACHE.clear()
    return path


def replace_kinds(year: int, kinds: tuple[str, ...], events: list[Event], source: str | None = None,
                  root: Path | None = None) -> Path:
    """Replace every event of those kinds in one year's file with `events`, keeping the other kinds and sources."""
    path = year_file(year, root)
    old, sources = (load_year(year, root) if path.exists() else ([], {}))
    kept = [e for e in old if e.kind not in kinds]
    for k in kinds:
        if source:
            sources[k] = source
        elif not events:
            sources.pop(k, None)
    return write_year(year, kept + list(events), sources, root)


# ---------------- the derived kinds: the rules (checked against exchange_calendars XNYS, 2026-10-26) ----------------

def _nth_weekday(year: int, month: int, weekday: int, n: int) -> date:
    """The n-th `weekday` (Monday 0) of that month."""
    first = date(year, month, 1)
    return first + timedelta(days=(weekday - first.weekday()) % 7 + 7 * (n - 1))


def _last_weekday(year: int, month: int, weekday: int) -> date:
    """The last `weekday` of that month."""
    d = date(year, month, 1) + timedelta(days=31)
    d = date(d.year, d.month, 1) - timedelta(days=1)            # the month's last day
    return d - timedelta(days=(d.weekday() - weekday) % 7)


def easter(year: int) -> date:
    """Easter Sunday (the anonymous Gregorian algorithm); Good Friday is two days before it."""
    a, b, c = year % 19, year // 100, year % 100
    d, e = b // 4, b % 4
    f = (b + 8) // 25
    g = (b - f + 1) // 3
    h = (19 * a + b - d - g + 15) % 30
    i, k = c // 4, c % 4
    l = (32 + 2 * e + 2 * i - h - k) % 7                        # noqa: E741 - the algorithm's own names
    m = (a + 11 * h + 22 * l) // 451
    month = (h + l - 7 * m + 114) // 31
    return date(year, month, (h + l - 7 * m + 114) % 31 + 1)


# A holiday on Saturday closes the Friday before, on Sunday the Monday after; New Year's Day on Saturday is not
# observed at all (the Friday before is the last business day of the previous year: the NYSE's rule).
def _observed(day: date) -> date | None:
    if day.weekday() == 5:
        return None if (day.month, day.day) == (1, 1) else day - timedelta(days=1)
    if day.weekday() == 6:
        return day + timedelta(days=1)
    return day


# Closures that no rule gives: a national day of mourning (the NYSE announces each one).
SPECIAL_CLOSURES: dict[date, str] = {
    date(2018, 12, 5): "National Day of Mourning (George H. W. Bush)",
    date(2025, 1, 9): "National Day of Mourning (Jimmy Carter)",
}

JUNETEENTH_FROM = 2022            # a NYSE holiday since 2022


def us_market_holidays(year: int) -> dict[date, str]:
    """The days the US equity market is closed, by the NYSE's rules. A holiday with a fixed date that the market
    keeps on another day says "(observed)"."""
    fixed = [(date(year, 1, 1), "New Year's Day"), (date(year, 7, 4), "Independence Day"),
             (date(year, 12, 25), "Christmas")]
    if year >= JUNETEENTH_FROM:
        fixed.append((date(year, 6, 19), "Juneteenth"))
    out: dict[date, str] = {}
    for day, name in fixed:
        kept = _observed(day)
        if kept is not None:
            out[kept] = name if kept == day else f"{name} (observed)"
    for day, name in [(_nth_weekday(year, 1, 0, 3), "Martin Luther King Jr. Day"),
                      (_nth_weekday(year, 2, 0, 3), "Washington's Birthday"),
                      (easter(year) - timedelta(days=2), "Good Friday"),
                      (_last_weekday(year, 5, 0), "Memorial Day"),
                      (_nth_weekday(year, 9, 0, 1), "Labor Day"),
                      (_nth_weekday(year, 11, 3, 4), "Thanksgiving")]:
        out[day] = name
    out.update({d: why for d, why in SPECIAL_CLOSURES.items() if d.year == year})
    return dict(sorted(out.items()))


def us_market_half_days(year: int) -> dict[date, str]:
    """The days the US equity market closes at 13:00 New York: the day after Thanksgiving, and the eve of
    Independence Day and of Christmas when that eve is a working day and not itself the closure."""
    out: dict[date, str] = {}
    out[_nth_weekday(year, 11, 3, 4) + timedelta(days=1)] = "the day after Thanksgiving"
    if date(year, 7, 4).weekday() in (1, 2, 3, 4):              # July 4 Tue-Fri: July 3 is a working eve
        out[date(year, 7, 3)] = "the eve of Independence Day"
    eve = date(year, 12, 24)
    if eve.weekday() < 5 and date(year, 12, 25).weekday() != 5:  # Christmas on Saturday closes the 24th instead
        out[eve] = "Christmas Eve"
    closed = us_market_holidays(year)
    return {d: why for d, why in sorted(out.items()) if d not in closed}


def pre_holidays(year: int) -> dict[date, str]:
    """The last trading day before each closure that falls in or just after `year` (the Ariel 1990 pre-holiday
    effect): the closure's day minus the weekends and the closures before it. A closure on 1 January belongs to the
    previous year's file, so the neighbouring years' closures are read too. Two closures in a row give one day."""
    closed: dict[date, str] = {}
    for y in (year - 1, year, year + 1):
        closed.update(us_market_holidays(y))
    out: dict[date, str] = {}
    for holiday, why in closed.items():
        d = holiday - timedelta(days=1)
        while d.weekday() >= 5 or d in closed:
            d -= timedelta(days=1)
        if d.year == year:
            out.setdefault(d, f"before {why}")
    return dict(sorted(out.items()))


def _expiry_friday(year: int, month: int, closed: dict[date, str]) -> tuple[date, str]:
    """The third Friday and why it moved: a holiday on it (Good Friday, Juneteenth) expires the Thursday before."""
    d = _nth_weekday(year, month, 4, 3)
    return (d - timedelta(days=1), f"moved to Thursday ({closed[d]})") if d in closed else (d, "")


def derive_year(year: int) -> list[Event]:
    """Every derived event of that year: the US market's holidays, half days and pre-holiday days, the option expiries, the
    quarterly expiry and index rebalance."""
    closed = us_market_holidays(year)
    events = [make_event("US_HOLIDAY", d, name=why) for d, why in closed.items()]
    events += [make_event("US_HALF_DAY", d, name=why) for d, why in us_market_half_days(year).items()]
    halves = us_market_half_days(year)
    events += [make_event("PRE_HOLIDAY", d, "13:00" if d in halves else None, name=why)
               for d, why in pre_holidays(year).items()]
    for month in range(1, 13):
        d, moved = _expiry_friday(year, month, closed)
        events.append(make_event("OPEX", d, name=moved))
        if month in (3, 6, 9, 12):
            events.append(make_event("INDEX_REBALANCE", d, name="triple witching; the S&P rebalance takes effect"))
    return sorted(events, key=lambda e: (e.ts, e.kind))


def derive_into_files(years: list[int], root: Path | None = None) -> list[Path]:
    """Write (or rewrite) the derived kinds of those years, keeping every published kind already entered."""
    return [replace_kinds(y, DERIVED, derive_year(y), KINDS["US_HOLIDAY"].source, root) for y in years]
