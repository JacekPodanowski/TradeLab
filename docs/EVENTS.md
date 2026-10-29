# EVENTS.md: the event calendar (the Event Lab)

The biggest scheduled moves of the year are the central-bank and data releases (FOMC, CPI, NFP, ECB …), and until
now no strategy could see them: none could trade the pre-FOMC drift, none could stand aside in the news minutes our
costs hate (research/TOOLS_AUDIT.md A-24), and the Formationer could not study a move around an event. The **Event
Lab** (IDEAS.md D-02, owner-approved 2026-10-25) fixes that in four parts:

| Part | What | State |
|---|---|---|
| 1 | **the calendar**: `config/events/<year>.yaml`, the loader (`src/tradelab/events.py`), the checker and the way dates get in (`src/tradelab/eventscheck.py`) | **done** 2026-10-26 (T-204) |
| 2 | **the engine**: `event(name)`, `minutes_to(name)`, `minutes_since(name)` in expressions, the same in the backtest and the Trader | **done** 2026-10-27 (T-207) |
| 3 | **the Formationer** (an event study per event kind and symbol) and a **news-avoid filter job** for every family (`src/tradelab/formations/eventlab.py`) | **done** 2026-10-27 |
| 4 | **the Trader**: the calendar in the settings bundle | last |

**The calendar holds times, never values** (owner, 2026-10-25): a date and the local time it is published, and
nothing else — no forecast, no consensus, no released number. It is therefore not a second price source, and the
one-data-source rule (research/DATA_SOURCES.md) is untouched.

## The files

One file a year, `config/events/<year>.yaml`, 2016 (where our bars start) to this year:

```yaml
year: 2026
sources:
  FOMC: https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm
  US_HOLIDAY: https://www.nyse.com/markets/hours-calendars
events:
  - {kind: US_HOLIDAY, date: 2026-01-01, time: "00:00", name: "New Year's Day"}
  - {kind: OPEX, date: 2026-01-16, time: "16:00"}
  - {kind: FOMC, date: 2026-01-28, time: "14:00"}
```

`time` is the **local** time of the event's own zone (the kind's, below), so daylight saving is handled by
`zoneinfo`: the loader turns each line into one instant (epoch seconds UTC). `tz` may override a kind's zone;
`name` is free text for the reader. **`sources:` names the official page every published kind came from**: an event
without it is an error, because a date nobody can trace is a date we may have invented.

### The kinds

| Kind | Zone | Time | A year | Where its dates come from |
|---|---|---|---|---|
| `FOMC` | New York | 14:00 | 8 | federalreserve.gov FOMC calendars |
| `CPI` | New York | 08:30 | 12 | bls.gov release schedule |
| `NFP` | New York | 08:30 | 12 | bls.gov (Employment Situation) |
| `PCE` · `GDP` | New York | 08:30 | 12 | bea.gov release schedule |
| `ECB` | Berlin | varies (13:45 to 2022-06, then 14:15) | 8 | ecb.europa.eu Governing Council calendar |
| `BOE` | London | 12:00 | 8 | bankofengland.co.uk MPC dates |
| `BOJ` | Tokyo | varies | 8 | boj.or.jp MPM schedule |
| `US_HOLIDAY` | New York | the day | ~10 | **derived**: the NYSE's rules |
| `US_HALF_DAY` | New York | 13:00 | 1-3 | **derived** |
| `PRE_HOLIDAY` | New York | 16:00 (13:00 on a half day) | ~9-11 | **derived**: the last trading day before a closure (a 1 January closure sits in the year before) |
| `OPEX` | New York | 16:00 | 12 | **derived**: the third Friday |
| `INDEX_REBALANCE` | New York | 16:00 | 4 | **derived**: the quarterly expiry (triple witching) |

**Derived kinds are written by a rule** (`events.derive_year`), so any year can be rebuilt and a hand edit is
caught by the checker: the US market's closures (the ten yearly holidays, a holiday on Saturday closing the Friday
before — New Year's Day aside — and on Sunday the Monday after, Juneteenth from 2022, plus the days of mourning the
NYSE announced), its 13:00 early closes (the day after Thanksgiving, a working Independence Day eve, a working
Christmas Eve), and the monthly expiry (the third Friday, moved to the Thursday before when that Friday is a
closure: April 2019, April 2022, April 2025, June 2026). **Checked once against a maintained calendar**
(`exchange_calendars` 4.13.2, XNYS, 2026-10-26): the 105 closures and 23 early closes of 2016-2026 match one for
one, and those lists are the expectation in `tests/unit/test_events.py`, so a change to the rules that moves a
single day fails the tests.

**Published kinds are never typed from memory.** A wrong event time is a wrong test, so the dates are read off the
official page and entered with their URL (below). The cloud routines cannot reach those pages (the agent proxy
denies federalreserve.gov, bls.gov, ecb.europa.eu, bankofengland.co.uk, bea.gov, boj.or.jp: measured 2026-10-26),
so a year is entered from the owner's PC or the Lab.

## The commands

```
tradelab events check [--year 2026] [--strict]   every file: ERRORs (the file is wrong) and notes (unusual, or not entered yet)
tradelab events show [--year] [--kind] [--limit]  the events themselves
tradelab events derive [--year] [--write]         the derived kinds: print them, or write them into the year files
tradelab events add --kind FOMC --year 2026 --source <url> [--file page.txt] [--time HH:MM] [--force]
```

`check` **errors** fail (exit 2): an unknown kind, a date in the wrong year, the same event twice, an event on a
weekend, a derived event that no longer matches its rule, a published kind with no source URL. Its **notes** only
say what is unusual (a weekday or time the kind doesn't normally have, a day outside its usual part of the month, a
year not fully entered); `--strict` fails on those too, which is how we demand a complete year once its dates are
in. Its first lines are the coverage table: how many events of each kind each year holds.

### Entering a year's releases

1. Open the kind's page (the table above), for the year you want.
2. Copy the schedule text (the whole table is fine: `add` ignores everything that is not a date) into a file, or
   pipe it in.
3. `tradelab events add --kind CPI --year 2026 --source https://www.bls.gov/schedule/news_release/cpi.htm --file cpi2026.txt`

`add` reads every date in the text, keeps the ones in that year, and gives a **range its last day** (a two-day FOMC
meeting decides on the second). It understands `2026-01-28`, `January 27-28`, `January 31-February 1`,
`Friday, February 13, 2026` and `5 February 2026`, and will not read the reference month of a BLS row (`Jan. 2026`)
as a day. It then checks the dates against the kind (weekday, time, part of the month, how many a year) and
**writes nothing while anything looks wrong** — `--force` is for a year whose schedule really is unusual. It
replaces that one kind in that one year and keeps everything else in the file.

A kind whose time varies (`ECB`, `BOJ`) needs `--time`, the time the page itself gives: the ECB moved its decision
from 13:45 to 14:15 Berlin time in July 2022, so 2016-2022 and 2022-2026 go in as two calls.

## In code

```python
from tradelab.events import load_calendar
cal = load_calendar()                      # every config/events/<year>.yaml, re-read only when a file changes
cal.minutes_to(ts, "FOMC")                 # minutes until the next one (None: the calendar doesn't know)
cal.minutes_since(ts, "CPI")               # minutes since the last one
cal.on_day(ts, "US_HOLIDAY")               # is this bar on a closure's local day?
cal.between(t0, t1, ("NFP", "CPI"))        # every event in a window
```

Everything is point in time, and the schedules themselves are published months ahead, so knowing the next FOMC date
is no lookahead. `None` means *unknown*, never zero.

## In strategies (part 2)

`minutes_to(FOMC)`, `minutes_since(CPI)` and `event(US_HOLIDAY)` are expression functions (STRATEGY_FORMAT.md §3.6),
read at each bar's close through `Calendar.minutes_to_series` / `minutes_since_series` / `on_day_series`, so the
backtest, validate's examples and the Trader read the same thing (one engine; the Trader's image carries `config/`,
so it reads the calendar its image was built with until part 4 puts it in the bundle).

```yaml
filters:
  - minutes_to(FOMC) > 240 and minutes_since(FOMC) > 60     # out of the decision's hours
  - not event(US_HOLIDAY)                                   # no entries on a US market holiday
```

**Unknown, never false or far away:** an answer is known only when the bar's year, the event's year and every year
between hold events of that kind; elsewhere it is unknown (the engine's third truth value), so a condition on it
opens nothing and `not` keeps it unknown. Until T-206 enters the release dates, `minutes_to(FOMC)` is unknown on
every bar and a rule using it trades nothing: the derived kinds (US_HOLIDAY, US_HALF_DAY, PRE_HOLIDAY, OPEX, INDEX_REBALANCE) are
already in for 2016-2026. A calendar file that doesn't load leaves every event unknown (and a warning in the log);
`tradelab events check` is the guard.

## The studies and the news-avoid jobs (part 3)

`src/tradelab/formations/eventlab.py` runs in the research worker every 10 minutes and writes only what is missing,
so each kind enters by itself the day its dates do (T-206, T-208). A kind counts as **covered** when the calendar
holds it in every year of the Formationer's 10-year period; anything else would be unknown on some bars.

- **Event studies:** `formations/event_<kind>_<window>.yaml` (`status: untested`, H1, the kind's symbols), tested by
  the Formationer like any formation, each one ledger trial. The windows are fixed in advance and never swept:
  `pre` (long from 24 h before the event until just before it, closed 0-60 min ahead of it: the pre-FOMC drift,
  Lucca & Moench 2015) and `post` (the hour bar holding the release closes up or down: 4 hours its way). The
  falling-into-the-event and the fade are the Formationer's own inverse tests. Which kind gets which window and on
  which symbols is `eventlab.STUDIES` (FOMC, ECB, BOE, BOJ: both; CPI, NFP, PCE, GDP: post; OPEX and PRE_HOLIDAY: pre). A kind with
  fewer than 100 events over its symbols in the period is not filed (no trial spent), nor a file that exists or is
  archived. Filed today: `event_opex_pre` and `event_pre_holiday_pre` (US500, NAS100; the pre-holiday session of Ariel 1990:
  PRE_HOLIDAY is the last trading day before a closure, since a window counted back from a Monday holiday's midnight
  finds no bars).
- **News-avoid jobs:** `control/jobs/auto-news-<family>-v<N>.yaml`, a filter job (RESEARCH.md → Research jobs) for
  every family with a candidate version (research/candidates.py: profitable in every period; its pin, else its
  newest): `avoid_<kind>` (`minutes_to(K) > 30 and minutes_since(K) > 30`) per covered release, `avoid_releases`
  all of them at once, and `no_holiday_day` / `no_opex_day` (`not event(K)`). On 5Y and 10Y when it fits the job
  limit (200 runs), else 10Y, else every filter as one `avoid_events`. The file is rewritten when the covered
  kinds change (a new question: it runs again), never otherwise. The answer is results/jobs/<id>.md: the `+`
  variant beating the base and the `-` variant below it means standing aside pays.

**Topping up:** each new year's derived events are one command (`tradelab events derive --year <next> --write`);
its releases are the recipe above, once the central banks publish their schedules (usually the summer before).
