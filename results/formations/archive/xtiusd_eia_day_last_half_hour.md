# xtiusd_eia_day_last_half_hour · REJECTED

XTIUSD on EIA Wednesdays, the 10:30-11:00 move continues into the afternoon (timing). Claim: with the detected side, 0.3 ATR within 3h.
Tracks: XTIUSD × M30. Tested 2026-10-06, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.06 R, 90% CI top -0.01 < 0.1; as a trade -0.33R after costs on 239

**Claim warning:** random bars reach the 0.3-ATR target first 76% of the time (> 60%): a wider target makes it a real claim.

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 0.3 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 299 | 299 | -0.064 | [-0.120, -0.007] | 0.0647 |
| high | 93 | 93 | -0.045 | [-0.147, +0.056] | 0.4607 |
| low | 114 | 114 | -0.123 | [-0.219, -0.027] | 0.0361 |
| mid | 92 | 92 | -0.009 | [-0.107, +0.089] | 0.8803 |
| long | 143 | 143 | -0.010 | [-0.088, +0.068] | 0.8336 |
| short | 156 | 156 | -0.113 | [-0.195, -0.031] | 0.0240 |
| 1st half | 149 | 149 | -0.117 | [-0.201, -0.034] | 0.0213 |
| 2nd half | 150 | 150 | -0.010 | [-0.087, +0.066] | 0.8244 |
| XTIUSD@M30 | 299 | 299 | -0.064 | [-0.120, -0.007] | 0.0647 |

Target before stop: 71% of events vs 76% baseline (excess -0.049, 90% CI [-0.093, -0.005]).
FDR: p 0.0647, BH q - over 124 tests (every formation ever tested, the untested at p = 1).
Detected on 299 bars of 102331; 299 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 0.3 ATR, closed at the horizon), after costs: 239 trades, E -0.331R, 90% CI [-0.405, -0.258], PF 0.29, total -79.2R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XTIUSD@M30 | 239 | -79.2 | 0.286 | 61 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |

_Run time 11 s._
