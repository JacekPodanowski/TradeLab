# crypto_weekend_monday_continuation_wide · REJECTED

Bitcoin and ether continue the weekend move on Monday (widened) (continuation). Claim: with the detected side, 1.0 ATR within 1d.
Tracks: BTCUSD, ETHUSD, AUDUSD, EURJPY, EURUSD, GBPJPY, GBPUSD, GER40, JP225, NAS100, NZDUSD, SOLUSD, UK100, US500, USDCAD, USDCHF, USDJPY, XAGUSD, XAUUSD, XMRUSD, XNGUSD, XRPUSD, XTIUSD × H1, H4. Tested 2026-10-16, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.01 R, 90% CI top +0.04 < 0.1; as a trade -0.18R after costs on 7943

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 8027 | 521 | +0.012 | [-0.018, +0.042] | 0.5182 |
| high | 3331 | 483 | +0.012 | [-0.035, +0.059] | 0.6707 |
| low | 2449 | 450 | +0.040 | [-0.004, +0.084] | 0.1314 |
| mid | 2247 | 488 | -0.020 | [-0.064, +0.025] | 0.4696 |
| long | 4316 | 516 | -0.008 | [-0.048, +0.031] | 0.7224 |
| short | 3711 | 518 | +0.036 | [-0.011, +0.082] | 0.2108 |
| 1st half | 4001 | 280 | -0.021 | [-0.063, +0.021] | 0.4012 |
| 2nd half | 4026 | 241 | +0.045 | [+0.002, +0.088] | 0.0881 |
| AUDUSD@H1 | 357 | 357 | -0.048 | [-0.135, +0.040] | 0.3696 |
| BTCUSD@H1 | 325 | 325 | +0.067 | [-0.024, +0.157] | 0.2266 |
| BTCUSD@H4 | 288 | 288 | +0.130 | [+0.038, +0.221] | 0.0196 |
| ETHUSD@H1 | 314 | 314 | +0.016 | [-0.077, +0.109] | 0.7800 |
| ETHUSD@H4 | 281 | 281 | +0.054 | [-0.042, +0.150] | 0.3535 |
| EURJPY@H1 | 325 | 325 | +0.044 | [-0.048, +0.135] | 0.4309 |
| EURUSD@H1 | 352 | 352 | +0.004 | [-0.084, +0.092] | 0.9398 |
| GBPJPY@H1 | 319 | 319 | +0.027 | [-0.065, +0.120] | 0.6259 |
| GBPUSD@H1 | 347 | 347 | +0.006 | [-0.082, +0.095] | 0.9036 |
| GER40@H1 | 338 | 338 | +0.005 | [-0.084, +0.094] | 0.9281 |
| JP225@H1 | 365 | 365 | +0.002 | [-0.084, +0.089] | 0.9681 |
| NAS100@H1 | 388 | 388 | +0.034 | [-0.050, +0.117] | 0.5035 |
| NZDUSD@H1 | 334 | 334 | -0.002 | [-0.093, +0.089] | 0.9685 |
| SOLUSD@H1 | 123 | 123 | -0.014 | [-0.158, +0.131] | 0.8768 |
| SOLUSD@H4 | 99 | 99 | +0.164 | [+0.003, +0.324] | 0.0929 |
| UK100@H1 | 319 | 319 | -0.029 | [-0.121, +0.063] | 0.6058 |
| US500@H1 | 391 | 391 | +0.003 | [-0.079, +0.086] | 0.9480 |
| USDCAD@H1 | 354 | 354 | -0.074 | [-0.162, +0.014] | 0.1670 |
| USDCHF@H1 | 326 | 326 | -0.011 | [-0.102, +0.081] | 0.8501 |
| USDJPY@H1 | 348 | 348 | +0.063 | [-0.025, +0.152] | 0.2357 |
| XAGUSD@H1 | 363 | 363 | +0.021 | [-0.065, +0.107] | 0.6900 |
| XAUUSD@H1 | 360 | 360 | -0.037 | [-0.124, +0.050] | 0.4834 |
| XMRUSD@H1 | 38 | 38 | -0.064 | [-0.346, +0.219] | 0.7061 |
| XMRUSD@H4 | 33 | 33 | +0.112 | [-0.181, +0.404] | 0.5230 |
| XNGUSD@H1 | 341 | 341 | +0.078 | [-0.010, +0.167] | 0.1451 |
| XRPUSD@H1 | 162 | 162 | -0.095 | [-0.225, +0.035] | 0.2291 |
| XRPUSD@H4 | 130 | 130 | +0.165 | [+0.023, +0.306] | 0.0565 |
| XTIUSD@H1 | 307 | 307 | -0.116 | [-0.210, -0.022] | 0.0419 |

Target before stop: 50% of events vs 49% baseline (excess +0.010, 90% CI [-0.006, +0.025]).
FDR: p 0.5182, BH q 0.9029 over 579 tests (every formation ever tested, the untested at p = 1).
Detected on 8027 bars of 1748739; 8027 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 7943 trades, E -0.182R, 90% CI [-0.211, -0.153], PF 0.68, total -1443.6R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| BTCUSD@H1 | 327 | -40.2 | 0.77 | 2 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| BTCUSD@H4 | 291 | -0.5 | 0.996 | 0 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| ETHUSD@H1 | 313 | -80.6 | 0.575 | 5 | 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10) |
| ETHUSD@H4 | 283 | -36.7 | 0.751 | 0 | 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10) |
| AUDUSD@H1 | 357 | -52.0 | 0.745 | 0 | ok |
| AUDUSD@H4 | 0 | +0.0 | - | 0 | ok |
| EURJPY@H1 | 325 | -16.3 | 0.902 | 0 | ok |
| EURJPY@H4 | 0 | +0.0 | - | 0 | ok |
| EURUSD@H1 | 352 | -24.9 | 0.867 | 0 | ok |
| EURUSD@H4 | 0 | +0.0 | - | 0 | ok |
| GBPJPY@H1 | 319 | -21.9 | 0.868 | 0 | ok |
| GBPJPY@H4 | 0 | +0.0 | - | 0 | ok |
| GBPUSD@H1 | 347 | -23.1 | 0.874 | 0 | ok |
| GBPUSD@H4 | 0 | +0.0 | - | 0 | ok |
| GER40@H1 | 333 | -43.1 | 0.755 | 5 | ok |
| GER40@H4 | 0 | +0.0 | - | 0 | ok |
| JP225@H1 | 365 | -62.8 | 0.688 | 0 | ok |
| JP225@H4 | 0 | +0.0 | - | 0 | ok |
| NAS100@H1 | 388 | -32.7 | 0.827 | 0 | ok |
| NAS100@H4 | 0 | +0.0 | - | 0 | ok |
| NZDUSD@H1 | 334 | -39.6 | 0.787 | 0 | ok |
| NZDUSD@H4 | 0 | +0.0 | - | 0 | ok |
| SOLUSD@H1 | 99 | -58.7 | 0.248 | 24 | 71 of 120 months without bars (2016-04 .. 2022-02); 1 thin months (2022-03) |
| SOLUSD@H4 | 95 | -19.1 | 0.668 | 4 | 71 of 120 months without bars (2016-04 .. 2022-02); 1 thin months (2022-03) |
| UK100@H1 | 313 | -75.2 | 0.588 | 6 | ok |
| UK100@H4 | 0 | +0.0 | - | 0 | ok |
| US500@H1 | 390 | -89.5 | 0.575 | 1 | ok |
| US500@H4 | 0 | +0.0 | - | 0 | ok |
| USDCAD@H1 | 354 | -56.6 | 0.724 | 0 | ok |
| USDCAD@H4 | 0 | +0.0 | - | 0 | ok |
| USDCHF@H1 | 326 | -42.5 | 0.768 | 0 | ok |
| USDCHF@H4 | 0 | +0.0 | - | 0 | ok |
| USDJPY@H1 | 348 | -13.0 | 0.927 | 0 | ok |
| USDJPY@H4 | 0 | +0.0 | - | 0 | ok |
| XAGUSD@H1 | 363 | -145.4 | 0.399 | 0 | ok |
| XAGUSD@H4 | 0 | +0.0 | - | 0 | ok |
| XAUUSD@H1 | 360 | -37.5 | 0.809 | 0 | ok |
| XAUUSD@H4 | 0 | +0.0 | - | 0 | ok |
| XMRUSD@H1 | 35 | -19.4 | 0.249 | 5 | 104 of 120 months without bars (2016-04 .. 2024-11) |
| XMRUSD@H4 | 34 | -11.5 | 0.404 | 0 | 104 of 120 months without bars (2016-04 .. 2024-11) |
| XNGUSD@H1 | 321 | -198.2 | 0.204 | 24 | 15 of 120 months without bars (2016-04 .. 2017-06); 6 thin months (2017-07, 2018-07, 2019-03, 2019-04 ...) |
| XNGUSD@H4 | 0 | +0.0 | - | 0 | 15 of 120 months without bars (2016-04 .. 2017-06); 6 thin months (2017-07, 2018-07, 2019-03, 2019-04 ...) |
| XRPUSD@H1 | 129 | -98.4 | 0.141 | 33 | 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...) |
| XRPUSD@H4 | 129 | -34.7 | 0.535 | 1 | 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...) |
| XTIUSD@H1 | 313 | -69.3 | 0.631 | 0 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |
| XTIUSD@H4 | 0 | +0.0 | - | 0 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |

_Run time 158 s._
