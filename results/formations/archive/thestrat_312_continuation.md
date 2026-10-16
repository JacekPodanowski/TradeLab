# thestrat_312_continuation · REJECTED

TheStrat 3-1-2 continuation (continuation). Claim: with the detected side, 1.0 ATR within 10 bars.
Tracks: XAUUSD, NAS100, EURUSD, GBPUSD, USDJPY, BTCUSD, XTIUSD × M15, M30, H1, H4. Tested 2026-10-16, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.02 R, 90% CI top -0.01 < 0.1; as a trade -0.22R after costs on 13449

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 13278 | 2586 | -0.021 | [-0.036, -0.007] | 0.0137 |
| high | 4421 | 1806 | -0.016 | [-0.042, +0.009] | 0.2995 |
| low | 4909 | 1907 | -0.023 | [-0.047, +0.001] | 0.1127 |
| mid | 3948 | 1894 | -0.025 | [-0.051, -0.000] | 0.0968 |
| long | 6796 | 2402 | -0.019 | [-0.039, +0.000] | 0.1082 |
| short | 6482 | 2375 | -0.024 | [-0.044, -0.003] | 0.0638 |
| 1st half | 6639 | 1345 | -0.033 | [-0.053, -0.012] | 0.0084 |
| 2nd half | 6639 | 1242 | -0.010 | [-0.030, +0.010] | 0.4010 |
| BTCUSD@H1 | 265 | 257 | -0.011 | [-0.115, +0.093] | 0.8633 |
| BTCUSD@H4 | 74 | 73 | +0.027 | [-0.184, +0.239] | 0.8308 |
| BTCUSD@M15 | 1005 | 833 | -0.071 | [-0.136, -0.007] | 0.0698 |
| BTCUSD@M30 | 567 | 524 | -0.021 | [-0.088, +0.047] | 0.6116 |
| EURUSD@H1 | 254 | 247 | -0.121 | [-0.220, -0.021] | 0.0472 |
| EURUSD@H4 | 73 | 73 | +0.170 | [-0.022, +0.361] | 0.1439 |
| EURUSD@M15 | 1062 | 901 | -0.016 | [-0.065, +0.033] | 0.5911 |
| EURUSD@M30 | 555 | 516 | -0.078 | [-0.144, -0.011] | 0.0555 |
| GBPUSD@H1 | 234 | 224 | +0.009 | [-0.095, +0.114] | 0.8852 |
| GBPUSD@H4 | 71 | 71 | +0.134 | [-0.062, +0.329] | 0.2587 |
| GBPUSD@M15 | 1070 | 892 | -0.048 | [-0.097, +0.002] | 0.1114 |
| GBPUSD@M30 | 564 | 514 | -0.102 | [-0.168, -0.037] | 0.0105 |
| NAS100@H1 | 259 | 253 | -0.009 | [-0.107, +0.089] | 0.8756 |
| NAS100@H4 | 85 | 85 | +0.070 | [-0.108, +0.249] | 0.5132 |
| NAS100@M15 | 1046 | 882 | +0.011 | [-0.037, +0.060] | 0.7056 |
| NAS100@M30 | 588 | 535 | -0.010 | [-0.075, +0.056] | 0.8086 |
| USDJPY@H1 | 275 | 267 | -0.029 | [-0.130, +0.072] | 0.6320 |
| USDJPY@H4 | 93 | 93 | -0.005 | [-0.175, +0.165] | 0.9617 |
| USDJPY@M15 | 1050 | 900 | -0.034 | [-0.083, +0.016] | 0.2670 |
| USDJPY@M30 | 541 | 504 | -0.027 | [-0.098, +0.043] | 0.5240 |
| XAUUSD@H1 | 296 | 288 | -0.015 | [-0.111, +0.081] | 0.7971 |
| XAUUSD@H4 | 85 | 85 | +0.088 | [-0.086, +0.263] | 0.4027 |
| XAUUSD@M15 | 1176 | 960 | -0.009 | [-0.054, +0.037] | 0.7587 |
| XAUUSD@M30 | 580 | 534 | +0.068 | [+0.002, +0.134] | 0.0899 |
| XTIUSD@H1 | 243 | 236 | -0.023 | [-0.125, +0.079] | 0.7104 |
| XTIUSD@H4 | 59 | 59 | -0.065 | [-0.279, +0.149] | 0.6138 |
| XTIUSD@M15 | 705 | 607 | +0.029 | [-0.033, +0.090] | 0.4428 |
| XTIUSD@M30 | 403 | 377 | -0.045 | [-0.124, +0.034] | 0.3449 |

Target before stop: 45% of events vs 46% baseline (excess -0.007, 90% CI [-0.014, +0.000]).
FDR: p 0.0137, BH q 0.1536 over 567 tests (every formation ever tested, the untested at p = 1).
Detected on 13581 bars of 3251948; 13278 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 13449 trades, E -0.216R, 90% CI [-0.230, -0.202], PF 0.63, total -2900.5R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@M15 | 1192 | -236.7 | 0.646 | 1 | ok |
| XAUUSD@M30 | 584 | -31.1 | 0.891 | 2 | ok |
| XAUUSD@H1 | 302 | -34.4 | 0.787 | 0 | ok |
| XAUUSD@H4 | 104 | +3.9 | 1.082 | 0 | ok |
| NAS100@M15 | 1040 | -222.9 | 0.609 | 15 | ok |
| NAS100@M30 | 591 | -100.5 | 0.673 | 4 | ok |
| NAS100@H1 | 269 | -29.5 | 0.781 | 1 | ok |
| NAS100@H4 | 104 | -4.4 | 0.915 | 0 | ok |
| EURUSD@M15 | 1065 | -244.7 | 0.611 | 2 | ok |
| EURUSD@M30 | 559 | -114.8 | 0.641 | 1 | ok |
| EURUSD@H1 | 256 | -55.3 | 0.634 | 0 | ok |
| EURUSD@H4 | 95 | +9.0 | 1.211 | 1 | ok |
| GBPUSD@M15 | 1077 | -249.7 | 0.608 | 4 | ok |
| GBPUSD@M30 | 571 | -110.4 | 0.654 | 3 | ok |
| GBPUSD@H1 | 237 | -13.5 | 0.886 | 0 | ok |
| GBPUSD@H4 | 89 | +5.5 | 1.136 | 0 | ok |
| USDJPY@M15 | 1065 | -309.2 | 0.544 | 2 | ok |
| USDJPY@M30 | 543 | -110.9 | 0.652 | 5 | ok |
| USDJPY@H1 | 282 | -40.3 | 0.749 | 0 | ok |
| USDJPY@H4 | 115 | -16.5 | 0.744 | 0 | ok |
| BTCUSD@M15 | 965 | -381.4 | 0.416 | 50 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| BTCUSD@M30 | 561 | -164.4 | 0.513 | 15 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| BTCUSD@H1 | 267 | -85.7 | 0.498 | 5 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| BTCUSD@H4 | 75 | -14.7 | 0.668 | 0 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| XTIUSD@M15 | 709 | -175.8 | 0.568 | 3 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |
| XTIUSD@M30 | 412 | -108.2 | 0.553 | 1 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |
| XTIUSD@H1 | 253 | -54.4 | 0.624 | 0 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |
| XTIUSD@H4 | 67 | -9.8 | 0.734 | 0 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |

_Run time 174 s._
