# eurjpy_donchian_breakout_wide · REJECTED

EURJPY H4 Donchian channel breakout (carry-cross trend) (widened) (breakout). Claim: with the detected side, 1.0 ATR within 80h.
Tracks: EURJPY, AUDUSD, BTCUSD, ETHUSD, EURUSD, GBPJPY, GBPUSD, GER40, JP225, NAS100, NZDUSD, SOLUSD, UK100, US500, USDCAD, USDCHF, USDJPY, XAGUSD, XAUUSD, XMRUSD, XNGUSD, XRPUSD, XTIUSD × H4. Tested 2026-10-28, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: edge +0.04 R (q 0.008) doesn't pay: -0.11R after costs

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 11799 | 2294 | +0.042 | [+0.023, +0.060] | 0.0003 |
| high | 3984 | 1519 | +0.046 | [+0.014, +0.078] | 0.0185 |
| low | 4476 | 1610 | +0.054 | [+0.027, +0.081] | 0.0009 |
| mid | 3339 | 1572 | +0.020 | [-0.013, +0.053] | 0.3142 |
| long | 6406 | 2002 | +0.038 | [+0.014, +0.062] | 0.0098 |
| short | 5393 | 1834 | +0.046 | [+0.018, +0.075] | 0.0069 |
| 1st half | 5899 | 1215 | +0.072 | [+0.046, +0.098] | 0.0000 |
| 2nd half | 5900 | 1080 | +0.011 | [-0.016, +0.038] | 0.4926 |
| AUDUSD@H4 | 580 | 578 | -0.024 | [-0.092, +0.044] | 0.5585 |
| BTCUSD@H4 | 563 | 563 | +0.127 | [+0.058, +0.196] | 0.0026 |
| ETHUSD@H4 | 551 | 551 | +0.109 | [+0.037, +0.181] | 0.0134 |
| EURJPY@H4 | 550 | 549 | +0.088 | [+0.018, +0.157] | 0.0382 |
| EURUSD@H4 | 568 | 564 | -0.030 | [-0.098, +0.039] | 0.4756 |
| GBPJPY@H4 | 556 | 554 | +0.055 | [-0.014, +0.124] | 0.1915 |
| GBPUSD@H4 | 554 | 553 | +0.046 | [-0.023, +0.116] | 0.2707 |
| GER40@H4 | 552 | 549 | -0.003 | [-0.075, +0.068] | 0.9383 |
| JP225@H4 | 544 | 542 | +0.088 | [+0.019, +0.158] | 0.0367 |
| NAS100@H4 | 587 | 585 | +0.116 | [+0.049, +0.184] | 0.0047 |
| NZDUSD@H4 | 583 | 579 | -0.006 | [-0.073, +0.061] | 0.8853 |
| SOLUSD@H4 | 257 | 256 | +0.065 | [-0.037, +0.167] | 0.2963 |
| UK100@H4 | 542 | 539 | -0.036 | [-0.107, +0.035] | 0.4059 |
| US500@H4 | 581 | 577 | +0.062 | [-0.006, +0.130] | 0.1364 |
| USDCAD@H4 | 565 | 562 | +0.078 | [+0.010, +0.146] | 0.0610 |
| USDCHF@H4 | 560 | 557 | -0.046 | [-0.115, +0.022] | 0.2669 |
| USDJPY@H4 | 566 | 561 | +0.087 | [+0.019, +0.155] | 0.0364 |
| XAGUSD@H4 | 539 | 538 | -0.029 | [-0.099, +0.040] | 0.4878 |
| XAUUSD@H4 | 534 | 532 | +0.130 | [+0.061, +0.200] | 0.0022 |
| XMRUSD@H4 | 82 | 82 | -0.233 | [-0.410, -0.056] | 0.0310 |
| XNGUSD@H4 | 483 | 481 | +0.007 | [-0.069, +0.083] | 0.8775 |
| XRPUSD@H4 | 407 | 403 | +0.069 | [-0.010, +0.149] | 0.1506 |
| XTIUSD@H4 | 495 | 490 | +0.018 | [-0.056, +0.093] | 0.6848 |

Target before stop: 51% of events vs 49% baseline (excess +0.023, 90% CI [+0.013, +0.032]).
FDR: p 0.0003, BH q 0.0078 over 617 tests (every formation ever tested, the untested at p = 1).
Detected on 32260 bars of 356409; 11799 events after the no-overlap rule.

## Mini-backtest

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 28370 trades, E -0.110R, 90% CI [-0.124, -0.095], PF 0.80, total -3115.5R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| EURJPY@H4 | 1383 | -30.8 | 0.956 | 5 | ok |
| AUDUSD@H4 | 1400 | -77.8 | 0.893 | 1 | ok |
| BTCUSD@H4 | 1185 | -49.5 | 0.917 | 0 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| ETHUSD@H4 | 1202 | -119.1 | 0.811 | 0 | 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10) |
| EURUSD@H4 | 1363 | -96.9 | 0.866 | 3 | ok |
| GBPJPY@H4 | 1415 | -94.6 | 0.871 | 3 | ok |
| GBPUSD@H4 | 1345 | -59.5 | 0.914 | 1 | ok |
| GER40@H4 | 1347 | -36.2 | 0.946 | 9 | ok |
| JP225@H4 | 1392 | -119.7 | 0.832 | 5 | ok |
| NAS100@H4 | 1463 | -53.4 | 0.925 | 7 | ok |
| NZDUSD@H4 | 1432 | -106.1 | 0.862 | 1 | ok |
| SOLUSD@H4 | 530 | -165.4 | 0.504 | 12 | 71 of 120 months without bars (2016-04 .. 2022-02); 1 thin months (2022-03) |
| UK100@H4 | 1295 | -148.7 | 0.788 | 5 | ok |
| US500@H4 | 1408 | -114.4 | 0.838 | 10 | ok |
| USDCAD@H4 | 1390 | -74.4 | 0.897 | 3 | ok |
| USDCHF@H4 | 1355 | -87.7 | 0.877 | 2 | ok |
| USDJPY@H4 | 1491 | -54.2 | 0.929 | 3 | ok |
| XAGUSD@H4 | 1311 | -453.6 | 0.469 | 26 | ok |
| XAUUSD@H4 | 1371 | -27.6 | 0.959 | 2 | ok |
| XMRUSD@H4 | 160 | -95.0 | 0.226 | 0 | 104 of 120 months without bars (2016-04 .. 2024-11) |
| XNGUSD@H4 | 1165 | -641.5 | 0.279 | 69 | 15 of 120 months without bars (2016-04 .. 2017-06); 6 thin months (2017-07, 2018-07, 2019-03, 2019-04 ...) |
| XRPUSD@H4 | 758 | -298.1 | 0.395 | 17 | 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...) |
| XTIUSD@H4 | 1209 | -111.4 | 0.826 | 4 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |

_Run time 137 s._
