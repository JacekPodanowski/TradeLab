# crypto_asian_range_break_continuation · REJECTED

Crypto Asian-range first-break continuation (continuation). Claim: with the detected side, 1.0 ATR within 50 bars.
Tracks: ETHUSD, BTCUSD × M15. Tested 2026-10-12, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: edge +0.06 R (q 0.002) doesn't pay: -0.33R after costs; with a 2.02-ATR stop -0.22R

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 5599 | 2248 | +0.060 | [+0.036, +0.085] | 0.0000 |
| high | 2095 | 1136 | +0.066 | [+0.028, +0.105] | 0.0044 |
| low | 1864 | 1006 | +0.059 | [+0.018, +0.100] | 0.0185 |
| mid | 1640 | 1120 | +0.054 | [+0.011, +0.097] | 0.0382 |
| long | 2826 | 1636 | +0.092 | [+0.058, +0.125] | 0.0000 |
| short | 2773 | 1585 | +0.028 | [-0.007, +0.064] | 0.1840 |
| 1st half | 2799 | 1186 | +0.054 | [+0.019, +0.088] | 0.0100 |
| 2nd half | 2800 | 1063 | +0.067 | [+0.033, +0.101] | 0.0013 |
| BTCUSD@M15 | 2903 | 2187 | +0.044 | [+0.013, +0.075] | 0.0201 |
| ETHUSD@M15 | 2696 | 2107 | +0.078 | [+0.046, +0.109] | 0.0001 |

Target before stop: 53% of events vs 50% baseline (excess +0.030, 90% CI [+0.018, +0.042]).
FDR: p 0.0000, BH q 0.0016 over 249 tests (every formation ever tested, the untested at p = 1).
Detected on 11961 bars of 469078; 5599 events after the no-overlap rule.

## Mini-backtest

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 10275 trades, E -0.325R, 90% CI [-0.344, -0.306], PF 0.49, total -3340.3R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| ETHUSD@M15 | 4750 | -1642.1 | 0.465 | 659 | 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10) |
| BTCUSD@M15 | 5525 | -1698.2 | 0.507 | 316 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |

Costs 0.405 ATR a round trip, so the claim was traded once more with a 2.02-ATR stop (5 x the costs): 9548 trades, E -0.216R, 90% CI [-0.232, -0.201], PF 0.5: rejected.

_Run time 30 s._
