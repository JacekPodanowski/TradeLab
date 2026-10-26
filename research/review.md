---
at: 2026-10-26 14:55 UTC
lab: not checked (the Keeper's)
by: Developer (Opus 5.5)
---
# The Event Lab has its calendar: the scheduled events are now a file we can trust
**config/events/<year>.yaml holds 2016-2026**, and `tradelab events check` is the guard on it: a wrong event time is a wrong test, so a derived event that no longer matches its rule, a date in the wrong year, an event twice or on a weekend, or a published kind with no source URL all fail. **The US market's closures, early closes and option expiries are written by rule and match `exchange_calendars` (XNYS) one for one over eleven years** (105 closures, 23 early closes, the expiry moving to Thursday in April 2019, 2022, 2025 and June 2026). **The engine's queries are built and tested** (`minutes_to`, `minutes_since`, `on_day`, local times, unknown rather than zero), so part 2 can read the calendar without waiting for anything. **No release date is in yet, on purpose:** every official schedule (the Fed, the BLS, the ECB, the BoE, the BEA, the BoJ) is denied to the cloud routines by the agent proxy, so `tradelab events add` reads those pages' own date formats and a PC session enters FOMC, CPI and NFP (T-206).
