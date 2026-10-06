# level_magnet_approach · REJECTED

Price moving toward a thrice-touched level runs through it (the stop run) (continuation). Claim: with the detected side, 1.5 ATR within 20 bars.
Tracks: XAUUSD, NAS100, EURUSD, GBPUSD, USDJPY, BTCUSD, XTIUSD × H1, H4. Tested 2026-10-06, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.00 R, 90% CI top +0.02 < 0.1; as a trade -0.10R after costs on 21541

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.5 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 14428 | 2571 | +0.003 | [-0.013, +0.020] | 0.7426 |
| high | 4624 | 1750 | -0.002 | [-0.031, +0.026] | 0.8860 |
| low | 5401 | 1845 | +0.008 | [-0.018, +0.035] | 0.6087 |
| mid | 4403 | 1938 | +0.003 | [-0.027, +0.034] | 0.8599 |
| long | 7312 | 2461 | -0.016 | [-0.041, +0.009] | 0.2855 |
| short | 7116 | 2448 | +0.023 | [-0.002, +0.048] | 0.1258 |
| 1st half | 7214 | 1352 | -0.007 | [-0.030, +0.016] | 0.6201 |
| 2nd half | 7214 | 1220 | +0.013 | [-0.010, +0.037] | 0.3386 |
| BTCUSD@H1 | 1683 | 1191 | +0.034 | [-0.013, +0.080] | 0.2310 |
| BTCUSD@H4 | 346 | 324 | +0.037 | [-0.070, +0.144] | 0.5699 |
| EURUSD@H1 | 1809 | 1329 | +0.020 | [-0.027, +0.067] | 0.4882 |
| EURUSD@H4 | 453 | 422 | +0.018 | [-0.076, +0.112] | 0.7551 |
| GBPUSD@H1 | 1867 | 1356 | -0.006 | [-0.051, +0.038] | 0.8184 |
| GBPUSD@H4 | 418 | 390 | -0.071 | [-0.167, +0.025] | 0.2224 |
| NAS100@H1 | 1506 | 1138 | -0.008 | [-0.060, +0.044] | 0.8026 |
| NAS100@H4 | 397 | 379 | +0.027 | [-0.076, +0.130] | 0.6615 |
| USDJPY@H1 | 1763 | 1271 | +0.017 | [-0.030, +0.063] | 0.5528 |
| USDJPY@H4 | 360 | 333 | -0.017 | [-0.125, +0.091] | 0.7928 |
| XAUUSD@H1 | 1738 | 1276 | -0.008 | [-0.054, +0.038] | 0.7662 |
| XAUUSD@H4 | 380 | 359 | -0.075 | [-0.174, +0.025] | 0.2154 |
| XTIUSD@H1 | 1402 | 1039 | +0.001 | [-0.051, +0.053] | 0.9804 |
| XTIUSD@H4 | 306 | 289 | -0.018 | [-0.132, +0.096] | 0.7954 |

Target before stop: 39% of events vs 39% baseline (excess +0.001, 90% CI [-0.006, +0.007]).
FDR: p 0.7426, BH q 0.9052 over 128 tests (every formation ever tested, the untested at p = 1).
Detected on 42934 bars of 559060; 14428 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.5 ATR, closed at the horizon), after costs: 21541 trades, E -0.104R, 90% CI [-0.118, -0.090], PF 0.84, total -2238.6R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@H1 | 2475 | -276.2 | 0.825 | 4 | ok |
| XAUUSD@H4 | 676 | -82.2 | 0.812 | 0 | ok |
| NAS100@H1 | 2081 | -183.9 | 0.86 | 6 | ok |
| NAS100@H4 | 720 | -21.0 | 0.952 | 2 | ok |
| EURUSD@H1 | 2549 | -231.9 | 0.859 | 5 | ok |
| EURUSD@H4 | 822 | -7.8 | 0.984 | 2 | ok |
| GBPUSD@H1 | 2638 | -249.8 | 0.853 | 4 | ok |
| GBPUSD@H4 | 779 | -3.3 | 0.993 | 2 | ok |
| USDJPY@H1 | 2605 | -282.4 | 0.835 | 5 | ok |
| USDJPY@H4 | 640 | -2.1 | 0.995 | 2 | ok |
| BTCUSD@H1 | 2460 | -445.8 | 0.725 | 80 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| BTCUSD@H4 | 522 | -77.7 | 0.773 | 0 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| XTIUSD@H1 | 2003 | -298.2 | 0.768 | 4 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |
| XTIUSD@H4 | 571 | -76.3 | 0.793 | 0 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |

_Run time 252 s._
