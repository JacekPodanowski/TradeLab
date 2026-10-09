# cp_symmetrical_triangle_wide · REJECTED

Symmetrical triangle breakout (chart-pattern catalogue, #49) (widened) (continuation). Claim: with the detected side, 1.0 ATR within 1d.
Tracks: XAUUSD, NAS100, EURUSD, GBPUSD, USDJPY, BTCUSD, XTIUSD, US500, GER40, AUDUSD, ETHUSD, SOLUSD, USDCAD, XAGUSD, XMRUSD, XRPUSD × M30, H1, H4. Tested 2026-10-09, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.02 R, 90% CI top +0.06 < 0.1; as a trade -0.24R after costs on 1303

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 1298 | 945 | +0.015 | [-0.033, +0.064] | 0.6054 |
| high | 398 | 327 | -0.002 | [-0.088, +0.083] | 0.9615 |
| low | 518 | 443 | -0.004 | [-0.079, +0.072] | 0.9351 |
| mid | 382 | 330 | +0.059 | [-0.031, +0.149] | 0.2775 |
| long | 683 | 546 | +0.016 | [-0.050, +0.082] | 0.6898 |
| short | 615 | 526 | +0.014 | [-0.055, +0.084] | 0.7356 |
| 1st half | 649 | 487 | +0.006 | [-0.062, +0.073] | 0.8918 |
| 2nd half | 649 | 458 | +0.025 | [-0.045, +0.094] | 0.5564 |
| AUDUSD@H1 | 8 | 8 | -0.257 | [-0.975, +0.461] | 0.5193 |
| AUDUSD@M30 | 17 | 17 | +0.532 | [+0.174, +0.890] | 0.0195 |
| BTCUSD@H1 | 17 | 16 | -0.055 | [-0.467, +0.356] | 0.8164 |
| BTCUSD@H4 | 7 | 7 | -0.318 | [-1.005, +0.369] | 0.4026 |
| BTCUSD@M30 | 49 | 49 | -0.140 | [-0.381, +0.101] | 0.3348 |
| ETHUSD@H1 | 13 | 13 | -0.246 | [-0.745, +0.253] | 0.3964 |
| ETHUSD@H4 | 4 | 4 | +0.019 | [-1.320, +1.358] | 0.9757 |
| ETHUSD@M30 | 52 | 52 | -0.026 | [-0.261, +0.209] | 0.8547 |
| EURUSD@H1 | 6 | 6 | -0.330 | [-1.186, +0.526] | 0.4720 |
| EURUSD@H4 | 1 | 1 | +0.954 | - | - |
| EURUSD@M30 | 86 | 85 | +0.215 | [+0.033, +0.397] | 0.0523 |
| GBPUSD@H1 | 14 | 14 | -0.171 | [-0.642, +0.300] | 0.5313 |
| GBPUSD@H4 | 2 | 2 | -0.020 | [-6.253, +6.213] | 0.9869 |
| GBPUSD@M30 | 100 | 97 | -0.061 | [-0.225, +0.103] | 0.5390 |
| GER40@H1 | 15 | 15 | +0.468 | [+0.046, +0.891] | 0.0712 |
| GER40@H4 | 1 | 1 | -0.985 | - | - |
| GER40@M30 | 105 | 104 | +0.014 | [-0.149, +0.176] | 0.8892 |
| NAS100@H1 | 12 | 12 | -0.176 | [-0.713, +0.362] | 0.5685 |
| NAS100@M30 | 145 | 143 | +0.102 | [-0.035, +0.239] | 0.2185 |
| SOLUSD@H1 | 1 | 1 | +1.072 | - | - |
| SOLUSD@H4 | 5 | 5 | -0.156 | [-1.134, +0.823] | 0.7517 |
| SOLUSD@M30 | 19 | 18 | +0.079 | [-0.311, +0.469] | 0.7297 |
| US500@H1 | 11 | 11 | -0.468 | [-0.997, +0.061] | 0.1396 |
| US500@H4 | 1 | 1 | -0.986 | - | - |
| US500@M30 | 115 | 112 | -0.105 | [-0.256, +0.047] | 0.2546 |
| USDCAD@H1 | 11 | 11 | +0.268 | [-0.285, +0.821] | 0.4002 |
| USDCAD@H4 | 6 | 6 | +0.096 | [-0.823, +1.014] | 0.8418 |
| USDCAD@M30 | 80 | 79 | +0.024 | [-0.162, +0.210] | 0.8296 |
| USDJPY@H1 | 12 | 12 | -0.000 | [-0.538, +0.537] | 0.9988 |
| USDJPY@H4 | 1 | 1 | +0.255 | - | - |
| USDJPY@M30 | 50 | 50 | +0.171 | [-0.065, +0.406] | 0.2296 |
| XAGUSD@H1 | 13 | 13 | -0.089 | [-0.606, +0.429] | 0.7656 |
| XAGUSD@M30 | 62 | 61 | -0.101 | [-0.309, +0.108] | 0.4239 |
| XAUUSD@H1 | 16 | 16 | +0.367 | [-0.049, +0.784] | 0.1432 |
| XAUUSD@H4 | 2 | 2 | -0.822 | [-1.475, -0.170] | 0.0796 |
| XAUUSD@M30 | 59 | 57 | -0.083 | [-0.310, +0.143] | 0.5415 |
| XMRUSD@M30 | 4 | 4 | +0.015 | [-1.437, +1.467] | 0.9819 |
| XRPUSD@H1 | 15 | 15 | +0.352 | [-0.104, +0.807] | 0.1951 |
| XRPUSD@H4 | 5 | 5 | +0.463 | [-0.356, +1.283] | 0.2945 |
| XRPUSD@M30 | 37 | 37 | +0.191 | [-0.078, +0.460] | 0.2391 |
| XTIUSD@H1 | 14 | 14 | +0.050 | [-0.423, +0.523] | 0.8549 |
| XTIUSD@M30 | 105 | 104 | -0.068 | [-0.232, +0.096] | 0.4936 |

Target before stop: 50% of events vs 50% baseline (excess +0.009, 90% CI [-0.015, +0.033]).
FDR: p 0.6054, BH q 0.9098 over 201 tests (every formation ever tested, the untested at p = 1).
Detected on 1369 bars of 2991351; 1298 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 1303 trades, E -0.236R, 90% CI [-0.283, -0.190], PF 0.60, total -307.9R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@M30 | 59 | -12.0 | 0.65 | 0 | ok |
| XAUUSD@H1 | 16 | +4.9 | 1.931 | 0 | ok |
| XAUUSD@H4 | 2 | -4.1 | - | 0 | ok |
| NAS100@M30 | 150 | -22.4 | 0.706 | 1 | ok |
| NAS100@H1 | 12 | -3.1 | 0.557 | 0 | ok |
| NAS100@H4 | 0 | +0.0 | - | 0 | ok |
| EURUSD@M30 | 86 | +7.0 | 1.178 | 0 | ok |
| EURUSD@H1 | 6 | -2.5 | 0.42 | 0 | ok |
| EURUSD@H4 | 1 | +1.0 | - | 0 | ok |
| GBPUSD@M30 | 105 | -20.5 | 0.673 | 0 | ok |
| GBPUSD@H1 | 15 | -3.0 | 0.655 | 0 | ok |
| GBPUSD@H4 | 2 | -0.1 | 0.915 | 0 | ok |
| USDJPY@M30 | 53 | -0.9 | 0.967 | 0 | ok |
| USDJPY@H1 | 12 | -1.0 | 0.845 | 0 | ok |
| USDJPY@H4 | 1 | +0.2 | - | 0 | ok |
| BTCUSD@M30 | 48 | -15.2 | 0.52 | 1 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| BTCUSD@H1 | 17 | -2.8 | 0.716 | 0 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| BTCUSD@H4 | 7 | -3.0 | 0.38 | 0 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| XTIUSD@M30 | 109 | -25.9 | 0.606 | 0 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |
| XTIUSD@H1 | 14 | -2.9 | 0.607 | 0 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |
| XTIUSD@H4 | 3 | +1.8 | 51.314 | 0 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |
| US500@M30 | 116 | -43.8 | 0.391 | 4 | ok |
| US500@H1 | 11 | -4.2 | 0.436 | 0 | ok |
| US500@H4 | 1 | -1.2 | - | 0 | ok |
| GER40@M30 | 107 | -28.2 | 0.543 | 1 | ok |
| GER40@H1 | 15 | +6.4 | 2.57 | 0 | ok |
| GER40@H4 | 1 | -1.0 | - | 0 | ok |
| AUDUSD@M30 | 19 | +1.1 | 1.128 | 0 | ok |
| AUDUSD@H1 | 8 | -2.7 | 0.497 | 0 | ok |
| AUDUSD@H4 | 0 | +0.0 | - | 0 | ok |
| ETHUSD@M30 | 49 | -18.0 | 0.456 | 6 | 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10) |
| ETHUSD@H1 | 12 | -10.8 | 0.128 | 1 | 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10) |
| ETHUSD@H4 | 4 | -0.6 | 0.723 | 0 | 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10) |
| SOLUSD@M30 | 16 | -10.3 | 0.16 | 3 | 71 of 120 months without bars (2016-04 .. 2022-02); 1 thin months (2022-03) |
| SOLUSD@H1 | 1 | -0.5 | - | 0 | 71 of 120 months without bars (2016-04 .. 2022-02); 1 thin months (2022-03) |
| SOLUSD@H4 | 3 | -1.0 | 0.445 | 2 | 71 of 120 months without bars (2016-04 .. 2022-02); 1 thin months (2022-03) |
| USDCAD@M30 | 81 | -13.9 | 0.705 | 0 | ok |
| USDCAD@H1 | 11 | +1.7 | 1.386 | 0 | ok |
| USDCAD@H4 | 8 | +0.2 | 1.064 | 0 | ok |
| XAGUSD@M30 | 60 | -41.5 | 0.169 | 2 | ok |
| XAGUSD@H1 | 13 | -9.7 | 0.183 | 0 | ok |
| XAGUSD@H4 | 0 | +0.0 | - | 0 | ok |
| XMRUSD@M30 | 3 | -2.7 | - | 1 | 104 of 120 months without bars (2016-04 .. 2024-11) |
| XMRUSD@H1 | 0 | +0.0 | - | 0 | 104 of 120 months without bars (2016-04 .. 2024-11) |
| XMRUSD@H4 | 0 | +0.0 | - | 0 | 104 of 120 months without bars (2016-04 .. 2024-11) |
| XRPUSD@M30 | 28 | -16.7 | 0.221 | 9 | 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...) |
| XRPUSD@H1 | 12 | -4.9 | 0.333 | 3 | 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...) |
| XRPUSD@H4 | 6 | -1.1 | 0.584 | 0 | 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...) |

_Run time 565 s._
