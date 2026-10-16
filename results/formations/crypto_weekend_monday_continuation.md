# crypto_weekend_monday_continuation · NEEDS_MORE_DATA

Bitcoin and ether continue the weekend move on Monday (continuation). Claim: with the detected side, 1.0 ATR within 1d.
Tracks: BTCUSD, ETHUSD × H4. Tested 2026-10-16, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** needs_more_data: inconclusive: excess +0.09 R, q 0.324; as a trade -0.06R after costs on 574

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 569 | 354 | +0.092 | [+0.012, +0.172] | 0.0584 |
| high | 192 | 141 | +0.127 | [+0.004, +0.250] | 0.0900 |
| low | 251 | 178 | +0.067 | [-0.051, +0.186] | 0.3507 |
| mid | 126 | 108 | +0.090 | [-0.065, +0.244] | 0.3396 |
| long | 318 | 201 | +0.092 | [-0.013, +0.197] | 0.1511 |
| short | 251 | 156 | +0.093 | [-0.032, +0.218] | 0.2209 |
| 1st half | 284 | 176 | +0.060 | [-0.053, +0.174] | 0.3788 |
| 2nd half | 285 | 178 | +0.124 | [+0.010, +0.238] | 0.0739 |
| BTCUSD@H4 | 288 | 288 | +0.130 | [+0.038, +0.221] | 0.0196 |
| ETHUSD@H4 | 281 | 281 | +0.054 | [-0.042, +0.150] | 0.3535 |

Target before stop: 50% of events vs 42% baseline (excess +0.074, 90% CI [+0.033, +0.116]).
FDR: p 0.0584, BH q 0.3243 over 578 tests (every formation ever tested, the untested at p = 1).
Detected on 569 bars of 30160; 569 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 574 trades, E -0.065R, 90% CI [-0.142, +0.012], PF 0.86, total -37.3R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| BTCUSD@H4 | 291 | -0.5 | 0.996 | 0 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| ETHUSD@H4 | 283 | -36.7 | 0.751 | 0 | 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10) |

_Run time 8 s._
