# Energy: XTIUSD (WTI crude oil)

### K-energy-001 · The Wednesday EIA report is a scheduled oil shock
**Rule:** The EIA Weekly Petroleum Status Report comes out at 10:30 New York, most Wednesdays (moved by US holidays); WTI jumps on the surprise against expectations (a build when a draw was expected is bearish, whatever the size).
**Applies to:** XTIUSD, M5-M15, Wednesday 10:30-11:00 New York.
**Source:** US EIA, Weekly Petroleum Status Report schedule (eia.gov/petroleum/supply/weekly/schedule.php). The size of the reaction: practitioner reports only.
**Evidence:** practitioner (the schedule is fact) → formations/xtiusd_eia_reaction_continuation.yaml (untested)
**Tested by:** formation xtiusd_eia_reaction_continuation (needs_more_data)
**Use:** no entries into 10:30 New York on Wednesdays for the XTIUSD tracks of donchian_trend, squeeze_breakout, ema_pullback and supertrend_adx (an optional filter: `not (weekday_in(wed) and time_in("10:15", "11:00"))`); test whether the first reaction continues.
