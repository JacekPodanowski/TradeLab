# xtiusd_eia_day_last_half_hour_inverse · REJECTED

XTIUSD on EIA Wednesdays, the 10:30-11:00 move continues into the afternoon (inverse) (timing). Claim: against the detected side, 0.3 ATR within 3h.
Tracks: XTIUSD × M30. Tested 2026-10-06, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: edge +0.23 R (q 0.000) doesn't pay: -0.23R after costs

## How it was tested

Together with [xtiusd_eia_day_last_half_hour](xtiusd_eia_day_last_half_hour.md), on the same events and baseline with the claim reversed, so its event study is that one's, negated: 299 events, excess +0.227 R, 90% CI [+0.165, +0.289], p 0.0000, BH q 0.0000 (the same trial: its p-value is two-sided, so the inverse adds no test to the FDR total).

## Mini-backtest

The claim as a trade (1-ATR stop, target 0.3 ATR, closed at the horizon), after costs: 241 trades, E -0.228R, 90% CI [-0.297, -0.158], PF 0.40, total -54.8R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XTIUSD@M30 | 241 | -54.8 | 0.401 | 59 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |
