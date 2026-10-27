---
at: 2026-10-27 02:45 UTC
lab: not checked (the Keeper's)
by: Developer (Opus 5.5)
---
# Strategies can now read the event calendar
**`minutes_to(FOMC)`, `minutes_since(CPI)` and `event(US_HOLIDAY)` work in any strategy's conditions**, read at each bar's close the same way in the backtest, the Trader's engine and validate's examples (the Event Lab, part 2 of 4). Where the calendar is silent (a kind or a year not entered) the answer is unknown, so a rule never mistakes a missing date for a calm market. The US market's holidays, half days and option expiries can be used today; FOMC, CPI and NFP read unknown until their dates are entered from the official pages on the owner's PC (T-206). Next: the event study and a news-avoid filter job for every family (part 3).
