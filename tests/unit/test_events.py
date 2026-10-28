"""The event calendar: the derived rules, the files, the queries the engine will ask, the checker and the paste
(src/tradelab/events.py, src/tradelab/eventscheck.py; the Event Lab part 1, T-204)."""
from __future__ import annotations

from datetime import date, datetime
from zoneinfo import ZoneInfo

import pytest

from tradelab import events as ev
from tradelab import eventscheck as evc
from tradelab.paths import repo_root

# The US equity market's closures and early closes of 2016-2026, as `exchange_calendars` 4.13.2 (XNYS) has them:
# the one-time check of our rules against a maintained calendar (2026-10-26), kept here so a change to the rules
# that moves a single day fails the tests.
XNYS_CLOSED = {
    2016: "01-01 01-18 02-15 03-25 05-30 07-04 09-05 11-24 12-26",
    2017: "01-02 01-16 02-20 04-14 05-29 07-04 09-04 11-23 12-25",
    2018: "01-01 01-15 02-19 03-30 05-28 07-04 09-03 11-22 12-05 12-25",
    2019: "01-01 01-21 02-18 04-19 05-27 07-04 09-02 11-28 12-25",
    2020: "01-01 01-20 02-17 04-10 05-25 07-03 09-07 11-26 12-25",
    2021: "01-01 01-18 02-15 04-02 05-31 07-05 09-06 11-25 12-24",
    2022: "01-17 02-21 04-15 05-30 06-20 07-04 09-05 11-24 12-26",
    2023: "01-02 01-16 02-20 04-07 05-29 06-19 07-04 09-04 11-23 12-25",
    2024: "01-01 01-15 02-19 03-29 05-27 06-19 07-04 09-02 11-28 12-25",
    2025: "01-01 01-09 01-20 02-17 04-18 05-26 06-19 07-04 09-01 11-27 12-25",
    2026: "01-01 01-19 02-16 04-03 05-25 06-19 07-03 09-07 11-26 12-25",
}
XNYS_EARLY = {
    2016: "11-25",
    2017: "07-03 11-24",
    2018: "07-03 11-23 12-24",
    2019: "07-03 11-29 12-24",
    2020: "11-27 12-24",
    2021: "11-26",
    2022: "11-25",
    2023: "07-03 11-24",
    2024: "07-03 11-29 12-24",
    2025: "07-03 11-28 12-24",
    2026: "11-27 12-24",
}
YEARS = sorted(XNYS_CLOSED)


def _days(year: int, text: str) -> list[date]:
    return [date.fromisoformat(f"{year}-{d}") for d in text.split()]


@pytest.mark.parametrize("year", YEARS)
def test_us_market_holidays_match_the_exchange_calendar(year):
    assert list(ev.us_market_holidays(year)) == _days(year, XNYS_CLOSED[year])


@pytest.mark.parametrize("year", YEARS)
def test_us_market_half_days_match_the_exchange_calendar(year):
    assert list(ev.us_market_half_days(year)) == _days(year, XNYS_EARLY[year])


def test_the_observed_rules():
    assert "New Year's Day" not in ev.us_market_holidays(2022).values()      # on a Saturday: not observed at all
    assert ev.us_market_holidays(2021)[date(2021, 12, 24)] == "Christmas (observed)"   # Saturday: the Friday before
    assert ev.us_market_holidays(2021)[date(2021, 7, 5)] == "Independence Day (observed)"  # Sunday: the Monday after
    assert date(2021, 6, 18) not in ev.us_market_holidays(2021)              # Juneteenth only from 2022
    assert ev.us_market_holidays(2022)[date(2022, 6, 20)] == "Juneteenth (observed)"
    assert ev.us_market_holidays(2018)[date(2018, 12, 5)].startswith("National Day of Mourning")


def test_good_friday():
    assert ev.easter(2019) == date(2019, 4, 21)
    assert ev.easter(2026) == date(2026, 4, 5)
    assert ev.us_market_holidays(2026)[date(2026, 4, 3)] == "Good Friday"


def test_pre_holiday_is_the_last_trading_day_before_a_closure():
    pre = ev.pre_holidays(2026)
    assert date(2026, 4, 2) in pre and pre[date(2026, 4, 2)] == "before Good Friday"    # Thursday before a Friday
    assert date(2026, 5, 22) in pre                                                    # Friday before Memorial Day
    assert date(2026, 7, 2) in pre                                                     # July 3 is the closure
    assert date(2026, 12, 31) in pre                                                   # before 1 Jan 2027
    assert all(d.weekday() < 5 and d not in ev.us_market_holidays(2026) for d in pre)


def test_pre_holiday_crosses_the_year_and_skips_back_over_closures():
    assert date(2016, 12, 30) in ev.pre_holidays(2016)             # 1 Jan 2017 is a Sunday: the Monday 2nd is shut
    assert date(2016, 12, 30) not in ev.pre_holidays(2017)
    assert not any(d.year == 2015 for d in ev.pre_holidays(2016))  # 2016-01-01's pre day is before our data
    assert date(2018, 12, 4) in ev.pre_holidays(2018)               # Dec 5 2018 national day of mourning
    assert date(2021, 12, 23) in ev.pre_holidays(2021)              # Christmas observed Fri Dec 24


def test_pre_holiday_closes_early_on_a_half_day():
    got = {e.day: e for e in ev.derive_year(2017) if e.kind == "PRE_HOLIDAY"}
    assert got[date(2017, 7, 3)].time == "13:00"                    # the eve of Independence Day
    assert got[date(2017, 2, 17)].time == "16:00"


def test_expiry_is_the_third_friday_and_moves_off_a_holiday():
    opex = {e.day: e for e in ev.derive_year(2019) if e.kind == "OPEX"}
    assert date(2019, 1, 18) in opex and len(opex) == 12
    assert date(2019, 4, 18) in opex and date(2019, 4, 19) not in opex      # Good Friday was the third Friday
    assert "moved to Thursday" in opex[date(2019, 4, 18)].name
    june = [e for e in ev.derive_year(2026) if e.kind == "OPEX" and e.day.month == 6][0]
    assert june.day == date(2026, 6, 18) and "Juneteenth" in june.name
    quarters = [e.day for e in ev.derive_year(2026) if e.kind == "INDEX_REBALANCE"]
    assert [d.month for d in quarters] == [3, 6, 9, 12]
    assert quarters[1] == date(2026, 6, 18)                                 # the rebalance moves with the expiry


def test_the_times_are_local_so_dst_is_handled():
    march, november = (next(e for e in ev.derive_year(2026) if e.kind == "OPEX" and e.day.month == m) for m in (3, 11))
    assert datetime.fromtimestamp(march.ts, ZoneInfo("UTC")).hour == 20      # 16:00 New York, summer time
    assert datetime.fromtimestamp(november.ts, ZoneInfo("UTC")).hour == 21   # 16:00 New York, winter time
    assert march.ts == ev.event_ts(date(2026, 3, 20), "16:00", ev.NY)


# ---------------- the files in config/events/ ----------------

def test_the_repo_calendar_loads_and_its_checker_is_clean():
    errors, _notes, coverage = evc.check(root=repo_root())
    assert errors == []
    assert sorted(coverage) == YEARS
    cal = ev.load_calendar(root=repo_root())
    assert cal.years() == YEARS
    assert len(cal.of("OPEX")) == 12 * len(YEARS)


@pytest.mark.parametrize("year", YEARS)
def test_every_year_file_holds_exactly_what_the_rules_derive(year):
    events, sources = ev.load_year(year, repo_root())
    derived = [e for e in events if e.kind in ev.DERIVED]
    assert derived == ev.derive_year(year)
    assert all(sources.get(k) for k in {e.kind for e in derived})


def test_write_and_read_back_one_year(tmp_path):
    (tmp_path / "config" / "events").mkdir(parents=True)
    ev.write_year(2026, ev.derive_year(2026), {"US_HOLIDAY": "https://www.nyse.com/markets/hours-calendars"}, tmp_path)
    events, sources = ev.load_year(2026, tmp_path)
    assert events == ev.derive_year(2026)
    assert sources["US_HOLIDAY"].startswith("https://")


def test_the_loader_refuses_a_broken_file(tmp_path):
    d = tmp_path / "config" / "events"
    d.mkdir(parents=True)
    path = d / "2026.yaml"
    for text, says in [
        ("year: 2026\nevents:\n  - {kind: NOPE, date: 2026-01-02, time: \"08:30\"}\n", "unknown kind"),
        ("year: 2026\nevents:\n  - {kind: CPI, date: 2025-01-02, time: \"08:30\"}\n", "not in 2026"),
        ("year: 2026\nevents:\n  - {kind: CPI, date: 2026-01-02, time: \"25:30\"}\n", "not HH:MM"),
        ("year: 2026\nevents:\n  - {kind: CPI, date: not-a-date, time: \"08:30\"}\n", "not a date"),
        ("year: 2026\nevents:\n  - {kind: CPI, date: 2026-01-02, tz: Mars/Olympus}\n", "unknown time zone"),
        ("year: 2025\nevents: []\n", "says year"),
    ]:
        path.write_text(text, encoding="utf-8")
        with pytest.raises(ValueError, match=says):
            ev.load_year(2026, tmp_path)


# ---------------- the queries the engine will ask (part 2) ----------------

def _calendar() -> ev.Calendar:
    return ev.Calendar([ev.make_event("FOMC", date(2026, 1, 28)), ev.make_event("FOMC", date(2026, 3, 18)),
                        ev.make_event("US_HOLIDAY", date(2026, 1, 19), name="MLK")])


def test_next_last_and_the_minutes_between():
    cal = _calendar()
    jan = ev.event_ts(date(2026, 1, 28), "14:00", ev.NY)
    assert cal.next(jan - 60, "FOMC").day == date(2026, 1, 28)
    assert cal.next(jan, "FOMC").day == date(2026, 1, 28)                   # at the event: it is the next one
    assert cal.minutes_to(jan, "FOMC") == 0 and cal.minutes_since(jan, "FOMC") == 0
    assert cal.minutes_to(jan - 90 * 60, "FOMC") == 90
    assert cal.minutes_since(jan + 30 * 60, "FOMC") == 30
    assert cal.next(jan + 60, "FOMC").day == date(2026, 3, 18)
    assert cal.last(jan - 60, "FOMC") is None                               # nothing before it: unknown, not zero
    assert cal.minutes_since(jan - 60, "FOMC") is None
    assert cal.minutes_to(ev.event_ts(date(2026, 4, 1), "14:00", ev.NY), "FOMC") is None
    assert cal.minutes_to(jan, "CPI") is None and ev.Calendar([]).minutes_to(jan, "FOMC") is None


def test_on_day_asks_the_events_own_zone():
    cal = _calendar()
    assert cal.on_day(ev.event_ts(date(2026, 1, 19), "10:00", ev.NY), "US_HOLIDAY")
    assert not cal.on_day(ev.event_ts(date(2026, 1, 20), "10:00", ev.NY), "US_HOLIDAY")
    # 04:00 UTC on the 20th is still the 19th in New York: the holiday's own day decides
    assert cal.on_day(datetime(2026, 1, 20, 4, tzinfo=ZoneInfo("UTC")).timestamp(), "US_HOLIDAY")


def test_between_and_the_kinds():
    cal = _calendar()
    t0, t1 = ev.event_ts(date(2026, 1, 1), "00:00", ev.NY), ev.event_ts(date(2026, 2, 1), "00:00", ev.NY)
    assert [e.kind for e in cal.between(t0, t1)] == ["US_HOLIDAY", "FOMC"]
    assert [e.day for e in cal.between(t0, t1, ("FOMC",))] == [date(2026, 1, 28)]
    assert cal.kinds() == ["FOMC", "US_HOLIDAY"]


def test_make_event_needs_a_time_where_the_kind_has_none():
    with pytest.raises(ValueError, match="no published time"):
        ev.make_event("ECB", date(2026, 2, 5))
    assert ev.make_event("ECB", date(2026, 2, 5), "14:15").tz == "Europe/Berlin"
    with pytest.raises(ValueError, match="unknown event kind"):
        ev.make_event("NOPE", date(2026, 2, 5))


# ---------------- the checker ----------------

def _year_file(tmp_path, text: str) -> None:
    d = tmp_path / "config" / "events"
    d.mkdir(parents=True, exist_ok=True)
    (d / "2026.yaml").write_text(text, encoding="utf-8")


def test_the_checker_catches_a_hand_edited_derived_event(tmp_path):
    ev.write_year(2026, ev.derive_year(2026), {k: "https://x" for k in ev.DERIVED}, tmp_path)
    path = tmp_path / "config" / "events" / "2026.yaml"
    path.write_text(path.read_text(encoding="utf-8").replace(
        '{kind: OPEX, date: 2026-01-16, time: "16:00"}', '{kind: OPEX, date: 2026-01-15, time: "16:00"}'),
        encoding="utf-8")
    errors, _notes, _cov = evc.check([2026], tmp_path)
    assert any("the rule says OPEX 2026-01-16" in e for e in errors)
    assert any("the file says OPEX 2026-01-15" in e for e in errors)


def test_the_checker_catches_a_duplicate_a_weekend_and_a_missing_source(tmp_path):
    _year_file(tmp_path, "year: 2026\nevents:\n"
                         "  - {kind: CPI, date: 2026-02-13, time: \"08:30\"}\n"
                         "  - {kind: CPI, date: 2026-02-13, time: \"08:30\"}\n"
                         "  - {kind: CPI, date: 2026-02-14, time: \"08:30\"}\n")
    errors, _notes, cov = evc.check([2026], tmp_path)
    assert any("CPI on 2026-02-13 twice" in e for e in errors)
    assert any("falls on a Saturday" in e for e in errors)
    assert any("no `sources: CPI:` URL" in e for e in errors)
    assert cov[2026]["CPI"] == 3
    assert any("the rule says US_HOLIDAY" in e for e in errors)             # the derived kinds are missing too


def test_the_checker_notes_what_is_unusual_without_failing(tmp_path):
    ev.write_year(2026, ev.derive_year(2026) + [ev.make_event("NFP", date(2026, 1, 20), "09:00")],
                  {k: "https://x" for k in list(ev.DERIVED) + ["NFP"]}, tmp_path)
    errors, notes, _cov = evc.check([2026], tmp_path)
    assert errors == []
    assert any("a Tuesday, not the usual Fri" in n for n in notes)
    assert any("09:00, not the published 08:30" in n for n in notes)
    assert any("day 20 of the month, outside the usual 1-14" in n for n in notes)
    assert any("NFP 2026: 1 of 12 entered" in n for n in notes)
    assert any("FOMC: nothing entered yet for 2026" in n for n in notes)


def test_the_checker_says_when_a_year_is_missing(tmp_path):
    (tmp_path / "config" / "events").mkdir(parents=True)
    errors, _notes, _cov = evc.check([2026], tmp_path)
    assert any("no config/events/2026.yaml" in e for e in errors)
    assert any("has no <year>.yaml file" in e for e in errors)


# ---------------- entering a published schedule ----------------

FED_2026 = """2026 FOMC Meetings
January 27-28
March 17-18*
April 28-29
June 16-17*
July 28-29
September 15-16*
October 27-28
December 8-9*
* Meeting associated with a Summary of Economic Projections.
"""
BLS_ROWS = """Consumer Price Index\tJan. 2026\tFriday, February 13, 2026\t08:30 AM
Consumer Price Index\tFeb. 2026\tWednesday, March 11, 2026\t08:30 AM
"""


def test_a_range_gives_its_last_day_even_across_months():
    days, notes = evc.dates_from_text(FED_2026, 2026)
    assert days == [date(2026, 1, 28), date(2026, 3, 18), date(2026, 4, 29), date(2026, 6, 17),
                    date(2026, 7, 29), date(2026, 9, 16), date(2026, 10, 28), date(2026, 12, 9)]
    assert notes == []
    assert evc.dates_from_text("January 31-February 1\nDecember 12-13", 2023) == (
        [date(2023, 2, 1), date(2023, 12, 13)], [])


def test_a_reference_month_in_a_table_is_not_read_as_a_day():
    assert evc.dates_from_text(BLS_ROWS, 2026)[0] == [date(2026, 2, 13), date(2026, 3, 11)]
    assert evc.dates_from_text("5 February 2026\n19 March 2026", 2026)[0] == [date(2026, 2, 5), date(2026, 3, 19)]
    assert evc.dates_from_text("Thursday 5 February 2026 at 12 noon", 2026)[0] == [date(2026, 2, 5)]
    assert evc.dates_from_text("Sept. 16, 2026 and Dec. 9, 2026 at 2:00 p.m.", 2026)[0] == [
        date(2026, 9, 16), date(2026, 12, 9)]


def test_dates_of_another_year_are_skipped_and_counted():
    days, notes = evc.dates_from_text("2026-01-28 and 2025-12-10", 2026)
    assert days == [date(2026, 1, 28)]
    assert notes == ["1 date(s) outside 2026 skipped"]


FED = ev.KINDS["FOMC"].source


def test_add_writes_the_dates_with_their_source_and_keeps_the_derived_events(tmp_path):
    ev.write_year(2026, ev.derive_year(2026), {k: "https://x" for k in ev.DERIVED}, tmp_path)
    days, problems, path = evc.add("FOMC", 2026, FED_2026, FED, root=tmp_path)
    assert len(days) == 8 and problems == [] and path is not None
    events, sources = ev.load_year(2026, tmp_path)
    assert sources["FOMC"] == FED
    assert [e.day for e in events if e.kind == "FOMC"] == days
    assert all(e.time == "14:00" for e in events if e.kind == "FOMC")
    assert [e for e in events if e.kind in ev.DERIVED] == ev.derive_year(2026)
    errors, _notes, _cov = evc.check([2026], tmp_path)
    assert errors == []


def test_add_replaces_that_kind_only(tmp_path):
    evc.add("FOMC", 2026, FED_2026, FED, root=tmp_path)
    evc.add("FOMC", 2026, "January 27-28\nMarch 17-18", FED, root=tmp_path, force=True)
    events, _sources = ev.load_year(2026, tmp_path)
    assert [e.day for e in events if e.kind == "FOMC"] == [date(2026, 1, 28), date(2026, 3, 18)]


def test_add_refuses_what_looks_wrong(tmp_path):
    days, problems, path = evc.add("FOMC", 2026, "January 27-28", FED, root=tmp_path)
    assert path is None and days == [date(2026, 1, 28)]
    assert any("1 of 8 entered" in p for p in problems)
    assert not (tmp_path / "config" / "events" / "2026.yaml").exists()
    _d, _p, forced = evc.add("FOMC", 2026, "January 27-28", FED, root=tmp_path, force=True)
    assert forced is not None                                               # a year the schedule really cut short
    assert evc.add("FOMC", 2026, "nothing here", FED, root=tmp_path)[1][-1] == "no date of 2026 in the text"
    assert "unknown kind" in evc.add("NOPE", 2026, FED_2026, FED, root=tmp_path)[1][0]
    assert "is derived" in evc.add("OPEX", 2026, FED_2026, FED, root=tmp_path)[1][0]
    assert "--source" in evc.add("FOMC", 2026, FED_2026, "the Fed's page", root=tmp_path)[1][0]
    assert "--time" in evc.add("ECB", 2026, "5 February 2026", ev.KINDS["ECB"].source, root=tmp_path)[1][0]


def test_coverage_table_names_every_kind():
    _errors, _notes, coverage = evc.check(root=repo_root())
    table = evc.coverage_table(coverage)
    assert table[0].split()[1:] == [str(y) for y in YEARS] + ["a", "year"]
    assert len(table) == 1 + len(ev.KINDS)
    assert any(line.startswith("OPEX") and line.endswith("12") for line in table)
