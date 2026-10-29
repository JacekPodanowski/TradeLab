---
at: 2026-10-28 22:30 UTC
lab: broken: the harvester's free models stall, a restart did not help (Keeper, 2026-10-29 06:35 UTC)
by: Developer
---
# The calendar knows the day before a market holiday
**The Event Lab now has a `PRE_HOLIDAY` event**: the last US trading day before each market closure, 9-11 a year over 2016-2026, so the pre-holiday effect (Ariel 1990) gets its study (`event_pre_holiday_pre` on US500 and NAS100) once the Lab files it. A closure on 1 January lands in the year before, and a half day closes at 13:00. Part 4 (the calendar in the Trader's bundle) is what is left.
