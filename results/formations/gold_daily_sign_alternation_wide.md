# gold_daily_sign_alternation_wide · REJECTED

Gold daily sign alternation (widened) (reversal). Claim: with the detected side, 1.0 ATR within 1d.
Tracks: XAUUSD, AUDUSD, BTCUSD, ETHUSD, EURJPY, EURUSD, GBPJPY, GBPUSD, GER40, JP225, NAS100, NZDUSD, SOLUSD, UK100, US500, USDCAD, USDCHF, USDJPY, XAGUSD, XMRUSD, XNGUSD, XRPUSD, XTIUSD × M30, H1, H4. Tested 2026-11-09, period 2016-05 .. 2026-05 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.02 R, 90% CI top -0.01 < 0.1; as a trade -0.25R after costs on 62773

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 44868 | 2606 | -0.019 | [-0.031, -0.006] | 0.0141 |
| high | 15187 | 2064 | +0.011 | [-0.011, +0.032] | 0.4064 |
| low | 16052 | 2199 | -0.044 | [-0.063, -0.026] | 0.0001 |
| mid | 13629 | 2364 | -0.021 | [-0.040, -0.002] | 0.0651 |
| long | 22632 | 2585 | +0.022 | [+0.004, +0.040] | 0.0485 |
| short | 22236 | 2584 | -0.060 | [-0.077, -0.043] | 0.0000 |
| 1st half | 22408 | 1434 | -0.036 | [-0.053, -0.019] | 0.0006 |
| 2nd half | 22460 | 1172 | -0.001 | [-0.019, +0.017] | 0.9101 |
| AUDUSD@H1 | 1855 | 1855 | -0.051 | [-0.089, -0.014] | 0.0242 |
| AUDUSD@M30 | 1850 | 1850 | -0.026 | [-0.064, +0.011] | 0.2472 |
| BTCUSD@H1 | 1613 | 1613 | -0.059 | [-0.099, -0.018] | 0.0184 |
| BTCUSD@M30 | 1634 | 1634 | -0.049 | [-0.089, -0.008] | 0.0480 |
| ETHUSD@H1 | 1590 | 1590 | +0.000 | [-0.041, +0.041] | 0.9964 |
| ETHUSD@M30 | 1593 | 1593 | -0.028 | [-0.069, +0.013] | 0.2596 |
| EURJPY@H1 | 1846 | 1846 | -0.007 | [-0.045, +0.031] | 0.7644 |
| EURJPY@M30 | 1864 | 1864 | -0.025 | [-0.063, +0.013] | 0.2766 |
| EURUSD@H1 | 1841 | 1841 | +0.008 | [-0.030, +0.046] | 0.7357 |
| EURUSD@M30 | 1853 | 1853 | +0.021 | [-0.017, +0.059] | 0.3648 |
| GBPJPY@H1 | 1840 | 1840 | -0.025 | [-0.063, +0.013] | 0.2868 |
| GBPJPY@M30 | 1845 | 1845 | -0.041 | [-0.079, -0.004] | 0.0709 |
| GBPUSD@H1 | 1860 | 1860 | -0.001 | [-0.039, +0.037] | 0.9712 |
| GBPUSD@M30 | 1861 | 1861 | +0.016 | [-0.022, +0.053] | 0.4953 |
| GER40@M30 | 105 | 105 | +0.035 | [-0.129, +0.198] | 0.7252 |
| JP225@M30 | 119 | 119 | +0.110 | [-0.042, +0.263] | 0.2335 |
| NAS100@M30 | 120 | 120 | -0.035 | [-0.185, +0.115] | 0.7006 |
| NZDUSD@H1 | 1829 | 1829 | -0.046 | [-0.083, -0.008] | 0.0469 |
| NZDUSD@M30 | 1850 | 1850 | -0.013 | [-0.050, +0.024] | 0.5691 |
| SOLUSD@H1 | 752 | 752 | +0.057 | [-0.009, +0.123] | 0.1585 |
| SOLUSD@M30 | 752 | 752 | +0.058 | [-0.007, +0.122] | 0.1438 |
| UK100@M30 | 98 | 98 | +0.066 | [-0.100, +0.232] | 0.5110 |
| US500@M30 | 114 | 114 | -0.067 | [-0.222, +0.088] | 0.4741 |
| USDCAD@H1 | 1854 | 1854 | +0.018 | [-0.020, +0.056] | 0.4319 |
| USDCAD@M30 | 1854 | 1854 | -0.037 | [-0.075, +0.001] | 0.1081 |
| USDCHF@H1 | 1848 | 1848 | -0.050 | [-0.087, -0.013] | 0.0273 |
| USDCHF@M30 | 1863 | 1863 | +0.010 | [-0.027, +0.047] | 0.6550 |
| USDJPY@H1 | 1860 | 1860 | -0.055 | [-0.093, -0.017] | 0.0169 |
| USDJPY@M30 | 1845 | 1845 | -0.086 | [-0.124, -0.048] | 0.0002 |
| XAGUSD@M30 | 123 | 123 | +0.007 | [-0.144, +0.157] | 0.9429 |
| XAUUSD@M30 | 112 | 112 | +0.072 | [-0.085, +0.229] | 0.4509 |
| XMRUSD@H1 | 244 | 244 | -0.031 | [-0.136, +0.075] | 0.6340 |
| XMRUSD@M30 | 262 | 262 | +0.009 | [-0.093, +0.111] | 0.8830 |
| XNGUSD@M30 | 88 | 88 | +0.087 | [-0.091, +0.266] | 0.4178 |
| XRPUSD@H1 | 1118 | 1118 | -0.022 | [-0.071, +0.027] | 0.4620 |
| XRPUSD@M30 | 1013 | 1013 | +0.015 | [-0.038, +0.067] | 0.6478 |
| XTIUSD@M30 | 100 | 100 | +0.042 | [-0.124, +0.208] | 0.6754 |

Target before stop: 49% of events vs 50% baseline (excess -0.009, 90% CI [-0.015, -0.003]).
FDR: p 0.0141, BH q 0.1402 over 665 tests (every formation ever tested, the untested at p = 1).
Detected on 62517 bars of 4539231; 44868 events after the no-overlap rule; 21 left out (too few baseline bars in their stratum).

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 62773 trades, E -0.248R, 90% CI [-0.258, -0.237], PF 0.59, total -15562.0R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@M30 | 163 | +6.6 | 1.086 | 0 | ok |
| XAUUSD@H1 | 163 | -5.0 | 0.94 | 0 | ok |
| XAUUSD@H4 | 0 | +0.0 | - | 0 | ok |
| AUDUSD@M30 | 2585 | -539.0 | 0.647 | 1 | ok |
| AUDUSD@H1 | 2587 | -471.7 | 0.689 | 1 | ok |
| AUDUSD@H4 | 0 | +0.0 | - | 0 | ok |
| BTCUSD@M30 | 2192 | -807.2 | 0.451 | 57 | 13 of 120 months without bars (2016-05 .. 2017-05); 1 thin months (2017-06) |
| BTCUSD@H1 | 2227 | -794.5 | 0.471 | 33 | 13 of 120 months without bars (2016-05 .. 2017-05); 1 thin months (2017-06) |
| BTCUSD@H4 | 0 | +0.0 | - | 0 | 13 of 120 months without bars (2016-05 .. 2017-05); 1 thin months (2017-06) |
| ETHUSD@M30 | 2093 | -883.3 | 0.402 | 120 | 16 of 120 months without bars (2016-05 .. 2017-08); 2 thin months (2017-09, 2018-10) |
| ETHUSD@H1 | 2176 | -828.3 | 0.444 | 50 | 16 of 120 months without bars (2016-05 .. 2017-08); 2 thin months (2017-09, 2018-10) |
| ETHUSD@H4 | 0 | +0.0 | - | 0 | 16 of 120 months without bars (2016-05 .. 2017-08); 2 thin months (2017-09, 2018-10) |
| EURJPY@M30 | 2578 | -598.1 | 0.612 | 5 | ok |
| EURJPY@H1 | 2583 | -415.2 | 0.718 | 3 | ok |
| EURJPY@H4 | 0 | +0.0 | - | 0 | ok |
| EURUSD@M30 | 2583 | -392.2 | 0.731 | 1 | ok |
| EURUSD@H1 | 2585 | -225.6 | 0.838 | 1 | ok |
| EURUSD@H4 | 0 | +0.0 | - | 0 | ok |
| GBPJPY@M30 | 2578 | -639.8 | 0.582 | 8 | ok |
| GBPJPY@H1 | 2588 | -496.5 | 0.669 | 0 | ok |
| GBPJPY@H4 | 0 | +0.0 | - | 0 | ok |
| GBPUSD@M30 | 2587 | -339.1 | 0.761 | 0 | ok |
| GBPUSD@H1 | 2589 | -244.7 | 0.824 | 0 | ok |
| GBPUSD@H4 | 0 | +0.0 | - | 0 | ok |
| GER40@M30 | 143 | -28.9 | 0.644 | 0 | ok |
| GER40@H1 | 153 | -6.6 | 0.912 | 0 | ok |
| GER40@H4 | 0 | +0.0 | - | 0 | ok |
| JP225@M30 | 165 | -20.3 | 0.763 | 0 | ok |
| JP225@H1 | 194 | -37.3 | 0.653 | 2 | ok |
| JP225@H4 | 0 | +0.0 | - | 0 | ok |
| NAS100@M30 | 160 | -21.3 | 0.747 | 2 | ok |
| NAS100@H1 | 195 | -33.7 | 0.686 | 3 | ok |
| NAS100@H4 | 0 | +0.0 | - | 0 | ok |
| NZDUSD@M30 | 2578 | -609.8 | 0.606 | 6 | ok |
| NZDUSD@H1 | 2581 | -516.1 | 0.663 | 3 | ok |
| NZDUSD@H4 | 0 | +0.0 | - | 0 | ok |
| SOLUSD@M30 | 888 | -539.6 | 0.22 | 169 | 70 of 120 months without bars (2016-05 .. 2022-02); 1 thin months (2022-03) |
| SOLUSD@H1 | 913 | -462.4 | 0.304 | 143 | 70 of 120 months without bars (2016-05 .. 2022-02); 1 thin months (2022-03) |
| SOLUSD@H4 | 0 | +0.0 | - | 0 | 70 of 120 months without bars (2016-05 .. 2022-02); 1 thin months (2022-03) |
| UK100@M30 | 140 | -39.4 | 0.503 | 2 | ok |
| UK100@H1 | 169 | -43.4 | 0.56 | 6 | ok |
| UK100@H4 | 0 | +0.0 | - | 0 | ok |
| US500@M30 | 161 | -44.6 | 0.52 | 2 | ok |
| US500@H1 | 190 | -17.4 | 0.81 | 4 | ok |
| US500@H4 | 0 | +0.0 | - | 0 | ok |
| USDCAD@M30 | 2581 | -584.0 | 0.626 | 3 | ok |
| USDCAD@H1 | 2585 | -350.3 | 0.759 | 2 | ok |
| USDCAD@H4 | 0 | +0.0 | - | 0 | ok |
| USDCHF@M30 | 2566 | -440.3 | 0.698 | 14 | ok |
| USDCHF@H1 | 2582 | -560.6 | 0.642 | 3 | ok |
| USDCHF@H4 | 0 | +0.0 | - | 0 | ok |
| USDJPY@M30 | 2574 | -720.6 | 0.562 | 10 | ok |
| USDJPY@H1 | 2582 | -501.8 | 0.673 | 4 | ok |
| USDJPY@H4 | 0 | +0.0 | - | 0 | ok |
| XAGUSD@M30 | 157 | -71.3 | 0.346 | 5 | ok |
| XAGUSD@H1 | 169 | -63.9 | 0.404 | 9 | ok |
| XAGUSD@H4 | 0 | +0.0 | - | 0 | ok |
| XMRUSD@M30 | 287 | -228.4 | 0.046 | 69 | 103 of 120 months without bars (2016-05 .. 2024-11) |
| XMRUSD@H1 | 310 | -217.1 | 0.133 | 46 | 103 of 120 months without bars (2016-05 .. 2024-11) |
| XMRUSD@H4 | 0 | +0.0 | - | 0 | 103 of 120 months without bars (2016-05 .. 2024-11) |
| XNGUSD@M30 | 102 | -54.4 | 0.234 | 19 | 14 of 120 months without bars (2016-05 .. 2017-06); 6 thin months (2017-07, 2018-07, 2019-03, 2019-04 ...) |
| XNGUSD@H1 | 137 | -70.0 | 0.245 | 15 | 14 of 120 months without bars (2016-05 .. 2017-06); 6 thin months (2017-07, 2018-07, 2019-03, 2019-04 ...) |
| XNGUSD@H4 | 0 | +0.0 | - | 0 | 14 of 120 months without bars (2016-05 .. 2017-06); 6 thin months (2017-07, 2018-07, 2019-03, 2019-04 ...) |
| XRPUSD@M30 | 1082 | -721.8 | 0.172 | 327 | 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...) |
| XRPUSD@H1 | 1285 | -836.7 | 0.19 | 270 | 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...) |
| XRPUSD@H4 | 0 | +0.0 | - | 0 | 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...) |
| XTIUSD@M30 | 144 | -16.9 | 0.782 | 0 | 14 of 120 months without bars (2016-05 .. 2017-06); 1 thin months (2017-07) |
| XTIUSD@H1 | 143 | -29.1 | 0.656 | 0 | 14 of 120 months without bars (2016-05 .. 2017-06); 1 thin months (2017-07) |
| XTIUSD@H4 | 0 | +0.0 | - | 0 | 14 of 120 months without bars (2016-05 .. 2017-06); 1 thin months (2017-07) |

_Run time 256 s._
