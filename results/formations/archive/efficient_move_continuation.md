# efficient_move_continuation · REJECTED

A one-way, efficient H1 path keeps going (a large order worked over hours) (continuation). Claim: with the detected side, 1.0 ATR within 12 bars.
Tracks: EURUSD, GBPUSD, USDJPY, AUDUSD, USDCAD, USDCHF, GER40, UK100, JP225, XTIUSD × H1, H4. Tested 2026-10-26, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.01 R, 90% CI top +0.02 < 0.1; as a trade -0.11R after costs on 21590

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 18155 | 2589 | +0.006 | [-0.009, +0.020] | 0.5250 |
| high | 6149 | 1830 | +0.012 | [-0.013, +0.036] | 0.4459 |
| low | 6625 | 1947 | -0.024 | [-0.047, -0.001] | 0.0799 |
| mid | 5381 | 2074 | +0.036 | [+0.012, +0.060] | 0.0144 |
| long | 9716 | 2475 | +0.000 | [-0.019, +0.019] | 0.9716 |
| short | 8439 | 2440 | +0.012 | [-0.009, +0.033] | 0.3532 |
| 1st half | 9076 | 1325 | +0.011 | [-0.009, +0.032] | 0.3652 |
| 2nd half | 9079 | 1265 | +0.000 | [-0.021, +0.021] | 0.9969 |
| AUDUSD@H1 | 1385 | 1317 | -0.052 | [-0.097, -0.007] | 0.0547 |
| AUDUSD@H4 | 314 | 314 | +0.054 | [-0.039, +0.147] | 0.3365 |
| EURUSD@H1 | 1499 | 1418 | -0.019 | [-0.061, +0.023] | 0.4529 |
| EURUSD@H4 | 349 | 349 | +0.000 | [-0.088, +0.088] | 0.9962 |
| GBPUSD@H1 | 1560 | 1474 | -0.022 | [-0.063, +0.018] | 0.3650 |
| GBPUSD@H4 | 358 | 358 | +0.035 | [-0.052, +0.122] | 0.5025 |
| GER40@H1 | 1550 | 1461 | +0.033 | [-0.008, +0.075] | 0.1860 |
| GER40@H4 | 330 | 330 | +0.059 | [-0.036, +0.153] | 0.3056 |
| JP225@H1 | 1475 | 1389 | +0.005 | [-0.037, +0.048] | 0.8356 |
| JP225@H4 | 279 | 279 | +0.011 | [-0.088, +0.110] | 0.8561 |
| UK100@H1 | 1505 | 1419 | +0.030 | [-0.013, +0.072] | 0.2495 |
| UK100@H4 | 291 | 291 | +0.093 | [-0.003, +0.190] | 0.1112 |
| USDCAD@H1 | 1471 | 1381 | -0.022 | [-0.065, +0.020] | 0.3871 |
| USDCAD@H4 | 354 | 354 | +0.000 | [-0.087, +0.088] | 0.9928 |
| USDCHF@H1 | 1500 | 1425 | -0.038 | [-0.080, +0.003] | 0.1292 |
| USDCHF@H4 | 371 | 371 | +0.007 | [-0.078, +0.092] | 0.8926 |
| USDJPY@H1 | 1488 | 1432 | +0.073 | [+0.030, +0.115] | 0.0052 |
| USDJPY@H4 | 357 | 357 | +0.025 | [-0.062, +0.112] | 0.6387 |
| XTIUSD@H1 | 1385 | 1302 | +0.025 | [-0.020, +0.069] | 0.3603 |
| XTIUSD@H4 | 334 | 334 | -0.025 | [-0.115, +0.065] | 0.6513 |

Target before stop: 49% of events vs 48% baseline (excess +0.004, 90% CI [-0.004, +0.011]).
FDR: p 0.5250, BH q 0.8912 over 609 tests (every formation ever tested, the untested at p = 1).
Detected on 22176 bars of 826873; 18155 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 21590 trades, E -0.114R, 90% CI [-0.127, -0.100], PF 0.79, total -2452.0R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| EURUSD@H1 | 1792 | -199.5 | 0.792 | 1 | ok |
| EURUSD@H4 | 436 | -28.3 | 0.878 | 0 | ok |
| GBPUSD@H1 | 1840 | -209.1 | 0.788 | 2 | ok |
| GBPUSD@H4 | 462 | -36.6 | 0.852 | 0 | ok |
| USDJPY@H1 | 1739 | -107.1 | 0.882 | 1 | ok |
| USDJPY@H4 | 447 | -27.9 | 0.881 | 0 | ok |
| AUDUSD@H1 | 1598 | -251.5 | 0.726 | 0 | ok |
| AUDUSD@H4 | 391 | -16.0 | 0.921 | 0 | ok |
| USDCAD@H1 | 1728 | -248.8 | 0.743 | 0 | ok |
| USDCAD@H4 | 428 | -37.0 | 0.839 | 0 | ok |
| USDCHF@H1 | 1776 | -328.7 | 0.68 | 2 | ok |
| USDCHF@H4 | 465 | -15.7 | 0.934 | 0 | ok |
| GER40@H1 | 1815 | -65.5 | 0.926 | 4 | ok |
| GER40@H4 | 406 | -1.1 | 0.994 | 0 | ok |
| UK100@H1 | 1754 | -187.9 | 0.795 | 2 | ok |
| UK100@H4 | 369 | -11.3 | 0.938 | 1 | ok |
| JP225@H1 | 1690 | -376.2 | 0.612 | 1 | ok |
| JP225@H4 | 346 | -62.3 | 0.68 | 0 | ok |
| XTIUSD@H1 | 1677 | -198.2 | 0.779 | 0 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |
| XTIUSD@H4 | 431 | -43.5 | 0.812 | 0 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |

_Run time 81 s._
