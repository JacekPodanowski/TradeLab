# fib_control_0700_retracement_bounce · REJECTED

Control: the first touch of a swing's 70% retracement in a trend bounces (continuation). Claim: with the detected side, 1.5 ATR within 20 bars.
Tracks: XAUUSD, NAS100, US500, GER40, EURUSD, GBPUSD, USDJPY, BTCUSD × H1, H4. Tested 2026-10-16, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.02 R, 90% CI top -0.01 < 0.1; as a trade -0.15R after costs on 19583

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.5 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 15012 | 2590 | -0.024 | [-0.042, -0.006] | 0.0259 |
| high | 5004 | 1828 | -0.011 | [-0.042, +0.020] | 0.5614 |
| low | 5623 | 1968 | -0.045 | [-0.073, -0.017] | 0.0085 |
| mid | 4385 | 1959 | -0.013 | [-0.045, +0.019] | 0.5081 |
| long | 7360 | 2423 | -0.051 | [-0.077, -0.024] | 0.0020 |
| short | 7652 | 2423 | +0.001 | [-0.025, +0.026] | 0.9600 |
| 1st half | 7506 | 1320 | -0.049 | [-0.075, -0.024] | 0.0014 |
| 2nd half | 7506 | 1271 | +0.001 | [-0.025, +0.026] | 0.9661 |
| BTCUSD@H1 | 1415 | 1323 | -0.090 | [-0.146, -0.034] | 0.0079 |
| BTCUSD@H4 | 368 | 368 | -0.033 | [-0.142, +0.075] | 0.6126 |
| EURUSD@H1 | 1592 | 1456 | +0.049 | [-0.002, +0.100] | 0.1120 |
| EURUSD@H4 | 357 | 356 | +0.031 | [-0.076, +0.138] | 0.6375 |
| GBPUSD@H1 | 1592 | 1436 | -0.006 | [-0.056, +0.044] | 0.8376 |
| GBPUSD@H4 | 356 | 355 | -0.032 | [-0.139, +0.075] | 0.6179 |
| GER40@H1 | 1518 | 1387 | -0.060 | [-0.111, -0.009] | 0.0530 |
| GER40@H4 | 350 | 349 | -0.011 | [-0.120, +0.097] | 0.8615 |
| NAS100@H1 | 1444 | 1320 | -0.006 | [-0.060, +0.047] | 0.8411 |
| NAS100@H4 | 343 | 342 | -0.017 | [-0.128, +0.093] | 0.7964 |
| US500@H1 | 1485 | 1364 | +0.033 | [-0.021, +0.088] | 0.3089 |
| US500@H4 | 339 | 339 | +0.046 | [-0.065, +0.156] | 0.4964 |
| USDJPY@H1 | 1608 | 1464 | -0.089 | [-0.137, -0.040] | 0.0028 |
| USDJPY@H4 | 354 | 352 | -0.050 | [-0.156, +0.056] | 0.4371 |
| XAUUSD@H1 | 1536 | 1408 | -0.051 | [-0.102, -0.001] | 0.0963 |
| XAUUSD@H4 | 355 | 353 | -0.029 | [-0.136, +0.078] | 0.6547 |

Target before stop: 39% of events vs 40% baseline (excess -0.009, 90% CI [-0.016, -0.002]).
FDR: p 0.0259, BH q 0.2240 over 563 tests (every formation ever tested, the untested at p = 1).
Detected on 24433 bars of 662807; 15012 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.5 ATR, closed at the horizon), after costs: 19583 trades, E -0.154R, 90% CI [-0.169, -0.139], PF 0.77, total -3022.4R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@H1 | 1927 | -260.8 | 0.792 | 1 | ok |
| XAUUSD@H4 | 515 | -50.2 | 0.848 | 0 | ok |
| NAS100@H1 | 1811 | -266.4 | 0.771 | 7 | ok |
| NAS100@H4 | 512 | -34.7 | 0.89 | 1 | ok |
| US500@H1 | 1895 | -398.8 | 0.684 | 11 | ok |
| US500@H4 | 524 | -33.0 | 0.896 | 2 | ok |
| GER40@H1 | 2001 | -328.8 | 0.749 | 6 | ok |
| GER40@H4 | 543 | -22.0 | 0.934 | 1 | ok |
| EURUSD@H1 | 2039 | -178.2 | 0.864 | 1 | ok |
| EURUSD@H4 | 527 | -46.5 | 0.863 | 0 | ok |
| GBPUSD@H1 | 2036 | -216.2 | 0.836 | 2 | ok |
| GBPUSD@H4 | 559 | -46.2 | 0.87 | 1 | ok |
| USDJPY@H1 | 1982 | -429.4 | 0.69 | 3 | ok |
| USDJPY@H4 | 531 | -61.0 | 0.824 | 0 | ok |
| BTCUSD@H1 | 1728 | -544.4 | 0.567 | 41 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| BTCUSD@H4 | 453 | -105.9 | 0.674 | 1 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |

_Run time 68 s._
