# crypto_extreme_drop_no_recovery · REJECTED

Crypto extreme bar no-recovery continuation (continuation). Claim: with the detected side, 1.0 ATR within 10 bars.
Tracks: BTCUSD, ETHUSD, SOLUSD, XRPUSD × M15, H1. Tested 2026-11-10, period 2016-05 .. 2026-05 (the 6-month holdout untouched).

**Verdict:** rejected: edge +0.12 R (q 0.000) doesn't pay: -0.36R after costs; with a 2.52-ATR stop -0.23R

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 8786 | 2050 | +0.118 | [+0.095, +0.141] | 0.0000 |
| high | 3624 | 1220 | +0.073 | [+0.038, +0.108] | 0.0006 |
| low | 2581 | 981 | +0.182 | [+0.144, +0.219] | 0.0000 |
| mid | 2581 | 1196 | +0.118 | [+0.081, +0.154] | 0.0000 |
| long | 4373 | 1586 | +0.144 | [+0.114, +0.174] | 0.0000 |
| short | 4413 | 1440 | +0.092 | [+0.058, +0.126] | 0.0000 |
| 1st half | 4393 | 1198 | +0.153 | [+0.122, +0.183] | 0.0000 |
| 2nd half | 4393 | 852 | +0.084 | [+0.050, +0.117] | 0.0000 |
| BTCUSD@H1 | 731 | 647 | +0.243 | [+0.184, +0.303] | 0.0000 |
| BTCUSD@M15 | 2287 | 1530 | +0.137 | [+0.101, +0.172] | 0.0000 |
| ETHUSD@H1 | 642 | 582 | +0.244 | [+0.180, +0.307] | 0.0000 |
| ETHUSD@M15 | 2311 | 1522 | +0.107 | [+0.073, +0.142] | 0.0000 |
| SOLUSD@H1 | 251 | 237 | +0.157 | [+0.055, +0.260] | 0.0117 |
| SOLUSD@M15 | 875 | 635 | +0.045 | [-0.011, +0.101] | 0.1870 |
| XRPUSD@H1 | 414 | 384 | +0.076 | [-0.005, +0.157] | 0.1247 |
| XRPUSD@M15 | 1275 | 911 | +0.026 | [-0.020, +0.072] | 0.3564 |

Target before stop: 55% of events vs 47% baseline (excess +0.075, 90% CI [+0.064, +0.086]).
FDR: p 0.0000, BH q 0.0000 over 676 tests (every formation ever tested, the untested at p = 1).
Detected on 9878 bars of 1012595; 8786 events after the no-overlap rule.

## Mini-backtest

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 8785 trades, E -0.361R, 90% CI [-0.382, -0.339], PF 0.44, total -3168.3R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| BTCUSD@M15 | 2453 | -592.9 | 0.579 | 134 | 13 of 120 months without bars (2016-05 .. 2017-05); 1 thin months (2017-06) |
| BTCUSD@H1 | 795 | -6.9 | 0.981 | 10 | 13 of 120 months without bars (2016-05 .. 2017-05); 1 thin months (2017-06) |
| ETHUSD@M15 | 2374 | -868.2 | 0.434 | 257 | 16 of 120 months without bars (2016-05 .. 2017-08); 2 thin months (2017-09, 2018-10) |
| ETHUSD@H1 | 695 | -77.3 | 0.782 | 22 | 16 of 120 months without bars (2016-05 .. 2017-08); 2 thin months (2017-09, 2018-10) |
| SOLUSD@M15 | 730 | -501.7 | 0.148 | 245 | 70 of 120 months without bars (2016-05 .. 2022-02); 1 thin months (2022-03) |
| SOLUSD@H1 | 247 | -96.0 | 0.365 | 32 | 70 of 120 months without bars (2016-05 .. 2022-02); 1 thin months (2022-03) |
| XRPUSD@M15 | 1098 | -795.7 | 0.126 | 367 | 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...) |
| XRPUSD@H1 | 393 | -229.7 | 0.228 | 66 | 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...) |

Costs 0.504 ATR a round trip, so the claim was traded once more with a 2.52-ATR stop (5 x the costs): 9565 trades, E -0.234R, 90% CI [-0.248, -0.219], PF 0.39: rejected.

_Run time 53 s._
