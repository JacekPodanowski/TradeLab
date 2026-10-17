# ichimoku_kumo_break · REJECTED

Ichimoku Kumo (cloud) breakout (breakout). Claim: with the detected side, 1.0 ATR within 20 bars.
Tracks: XAUUSD, NAS100, EURUSD, USDJPY, BTCUSD × H1, H4. Tested 2026-10-17, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.02 R, 90% CI top +0.04 < 0.1; as a trade -0.11R after costs on 15099

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 9805 | 2510 | +0.020 | [+0.002, +0.038] | 0.0642 |
| high | 3272 | 1509 | +0.006 | [-0.024, +0.036] | 0.7413 |
| low | 3561 | 1622 | +0.030 | [-0.002, +0.061] | 0.1209 |
| mid | 2972 | 1623 | +0.024 | [-0.006, +0.055] | 0.1937 |
| long | 4987 | 2247 | +0.016 | [-0.010, +0.042] | 0.3112 |
| short | 4818 | 2250 | +0.024 | [-0.001, +0.049] | 0.1074 |
| 1st half | 4902 | 1292 | +0.020 | [-0.006, +0.046] | 0.2105 |
| 2nd half | 4903 | 1219 | +0.020 | [-0.004, +0.045] | 0.1707 |
| BTCUSD@H1 | 1461 | 1146 | +0.080 | [+0.028, +0.131] | 0.0111 |
| BTCUSD@H4 | 398 | 380 | +0.042 | [-0.050, +0.133] | 0.4552 |
| EURUSD@H1 | 1704 | 1315 | -0.017 | [-0.058, +0.024] | 0.4863 |
| EURUSD@H4 | 372 | 347 | +0.041 | [-0.044, +0.127] | 0.4225 |
| NAS100@H1 | 1541 | 1190 | +0.035 | [-0.007, +0.077] | 0.1673 |
| NAS100@H4 | 330 | 306 | +0.051 | [-0.042, +0.145] | 0.3642 |
| USDJPY@H1 | 1654 | 1302 | -0.007 | [-0.048, +0.033] | 0.7585 |
| USDJPY@H4 | 371 | 344 | -0.002 | [-0.088, +0.084] | 0.9689 |
| XAUUSD@H1 | 1623 | 1258 | +0.036 | [-0.004, +0.076] | 0.1382 |
| XAUUSD@H4 | 351 | 327 | -0.108 | [-0.194, -0.022] | 0.0391 |

Target before stop: 51% of events vs 50% baseline (excess +0.011, 90% CI [+0.003, +0.020]).
FDR: p 0.0642, BH q 0.3323 over 580 tests (every formation ever tested, the untested at p = 1).
Detected on 17124 bars of 412645; 9805 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 15099 trades, E -0.106R, 90% CI [-0.120, -0.092], PF 0.81, total -1596.6R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@H1 | 2461 | -213.4 | 0.837 | 0 | ok |
| XAUUSD@H4 | 659 | -86.2 | 0.765 | 0 | ok |
| NAS100@H1 | 2281 | -201.7 | 0.829 | 3 | ok |
| NAS100@H4 | 603 | -17.3 | 0.943 | 2 | ok |
| EURUSD@H1 | 2577 | -225.7 | 0.839 | 4 | ok |
| EURUSD@H4 | 682 | -13.8 | 0.96 | 1 | ok |
| USDJPY@H1 | 2508 | -371.9 | 0.743 | 6 | ok |
| USDJPY@H4 | 652 | -66.0 | 0.817 | 1 | ok |
| BTCUSD@H1 | 2117 | -319.1 | 0.729 | 39 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| BTCUSD@H4 | 559 | -81.7 | 0.744 | 0 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |

_Run time 51 s._
