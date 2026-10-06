# sr_multi_touch_bounce · REJECTED

A level tested three times or more holds on the next touch (reversal). Claim: with the detected side, 1.5 ATR within 20 bars.
Tracks: XAUUSD, NAS100, EURUSD, GBPUSD, USDJPY, BTCUSD, XTIUSD × M15, H1. Tested 2026-10-06, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.00 R, 90% CI top +0.01 < 0.1; as a trade -0.23R after costs on 154612

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.5 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 75234 | 2605 | +0.002 | [-0.005, +0.009] | 0.6669 |
| high | 24665 | 2405 | -0.003 | [-0.015, +0.008] | 0.6442 |
| low | 27809 | 2392 | +0.009 | [-0.002, +0.020] | 0.1991 |
| mid | 22760 | 2510 | -0.001 | [-0.014, +0.011] | 0.8708 |
| long | 37844 | 2604 | -0.010 | [-0.021, +0.001] | 0.1514 |
| short | 37390 | 2603 | +0.013 | [+0.002, +0.024] | 0.0520 |
| 1st half | 37617 | 1361 | +0.003 | [-0.007, +0.013] | 0.6024 |
| 2nd half | 37617 | 1245 | +0.001 | [-0.009, +0.010] | 0.9268 |
| BTCUSD@H1 | 2116 | 1223 | +0.002 | [-0.040, +0.043] | 0.9410 |
| BTCUSD@M15 | 8310 | 1915 | -0.005 | [-0.026, +0.016] | 0.7076 |
| EURUSD@H1 | 2387 | 1424 | -0.006 | [-0.045, +0.032] | 0.7835 |
| EURUSD@M15 | 9140 | 2267 | -0.014 | [-0.033, +0.005] | 0.2117 |
| GBPUSD@H1 | 2425 | 1432 | +0.013 | [-0.026, +0.052] | 0.5832 |
| GBPUSD@M15 | 9507 | 2256 | +0.026 | [+0.008, +0.045] | 0.0212 |
| NAS100@H1 | 1950 | 1207 | +0.043 | [+0.001, +0.085] | 0.0890 |
| NAS100@M15 | 7925 | 2173 | -0.007 | [-0.027, +0.014] | 0.5896 |
| USDJPY@H1 | 2285 | 1319 | +0.051 | [+0.011, +0.091] | 0.0347 |
| USDJPY@M15 | 9021 | 2140 | -0.001 | [-0.020, +0.018] | 0.9340 |
| XAUUSD@H1 | 2222 | 1355 | +0.024 | [-0.016, +0.063] | 0.3184 |
| XAUUSD@M15 | 8921 | 2195 | +0.002 | [-0.017, +0.021] | 0.8596 |
| XTIUSD@H1 | 1836 | 1133 | +0.017 | [-0.028, +0.063] | 0.5318 |
| XTIUSD@M15 | 7189 | 1894 | -0.029 | [-0.051, -0.007] | 0.0288 |

Target before stop: 38% of events vs 38% baseline (excess +0.001, 90% CI [-0.002, +0.004]).
FDR: p 0.6669, BH q 0.8982 over 101 tests (every formation ever tested, the untested at p = 1).
Detected on 429787 bars of 2146976; 75234 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.5 ATR, closed at the horizon), after costs: 154612 trades, E -0.226R, 90% CI [-0.231, -0.220], PF 0.67, total -34926.3R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@M15 | 18888 | -3821.3 | 0.694 | 14 | ok |
| XAUUSD@H1 | 4146 | -537.9 | 0.798 | 3 | ok |
| NAS100@M15 | 16676 | -2623.1 | 0.753 | 11 | ok |
| NAS100@H1 | 3477 | -254.3 | 0.883 | 6 | ok |
| EURUSD@M15 | 19374 | -3977.1 | 0.7 | 23 | ok |
| EURUSD@H1 | 4278 | -470.8 | 0.83 | 1 | ok |
| GBPUSD@M15 | 20754 | -3613.1 | 0.737 | 36 | ok |
| GBPUSD@H1 | 4456 | -408.2 | 0.856 | 7 | ok |
| USDJPY@M15 | 17956 | -4849.8 | 0.626 | 30 | ok |
| USDJPY@H1 | 4370 | -526.6 | 0.817 | 5 | ok |
| BTCUSD@M15 | 16389 | -6775.8 | 0.446 | 1338 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| BTCUSD@H1 | 4054 | -964.8 | 0.651 | 70 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| XTIUSD@M15 | 16284 | -5406.5 | 0.529 | 27 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |
| XTIUSD@H1 | 3510 | -697.0 | 0.704 | 4 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |

_Run time 1026 s._
