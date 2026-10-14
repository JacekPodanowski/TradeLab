# opening_week_tuesday_tell_wide · REJECTED

Opening-week Tuesday-close directional tell (widened) (breakout). Claim: with the detected side, 1.0 ATR within 2d.
Tracks: NAS100, US500, AUDUSD, BTCUSD, ETHUSD, EURJPY, EURUSD, GBPJPY, GBPUSD, GER40, JP225, NZDUSD, SOLUSD, UK100, USDCAD, USDCHF, USDJPY, XAGUSD, XAUUSD, XMRUSD, XNGUSD, XRPUSD, XTIUSD × H1, H4. Tested 2026-10-14, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.00 R, 90% CI top +0.02 < 0.1; as a trade -0.20R after costs on 12892

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 11613 | 521 | -0.000 | [-0.023, +0.023] | 0.9982 |
| high | 3632 | 470 | -0.022 | [-0.060, +0.016] | 0.3353 |
| low | 4495 | 487 | +0.023 | [-0.006, +0.052] | 0.1898 |
| mid | 3486 | 502 | -0.007 | [-0.043, +0.029] | 0.7516 |
| long | 5880 | 521 | +0.008 | [-0.023, +0.039] | 0.6683 |
| short | 5733 | 520 | -0.008 | [-0.042, +0.026] | 0.6860 |
| 1st half | 5805 | 288 | -0.008 | [-0.039, +0.023] | 0.6595 |
| 2nd half | 5808 | 234 | +0.008 | [-0.025, +0.042] | 0.6854 |
| AUDUSD@H1 | 432 | 366 | -0.012 | [-0.092, +0.068] | 0.8067 |
| AUDUSD@H4 | 93 | 93 | +0.053 | [-0.121, +0.226] | 0.6148 |
| BTCUSD@H1 | 436 | 366 | -0.002 | [-0.081, +0.076] | 0.9608 |
| BTCUSD@H4 | 126 | 123 | +0.067 | [-0.081, +0.215] | 0.4540 |
| ETHUSD@H1 | 428 | 351 | -0.035 | [-0.117, +0.048] | 0.4883 |
| ETHUSD@H4 | 127 | 125 | +0.164 | [+0.021, +0.307] | 0.0600 |
| EURJPY@H1 | 378 | 331 | -0.002 | [-0.085, +0.081] | 0.9641 |
| EURJPY@H4 | 100 | 100 | +0.248 | [+0.087, +0.409] | 0.0120 |
| EURUSD@H1 | 430 | 366 | -0.025 | [-0.104, +0.055] | 0.6081 |
| EURUSD@H4 | 95 | 95 | +0.159 | [-0.010, +0.328] | 0.1220 |
| GBPJPY@H1 | 391 | 340 | -0.034 | [-0.117, +0.049] | 0.4959 |
| GBPJPY@H4 | 100 | 100 | +0.083 | [-0.083, +0.248] | 0.4103 |
| GBPUSD@H1 | 381 | 333 | -0.032 | [-0.118, +0.053] | 0.5325 |
| GBPUSD@H4 | 106 | 106 | +0.083 | [-0.077, +0.242] | 0.3909 |
| GER40@H1 | 398 | 337 | -0.111 | [-0.194, -0.028] | 0.0275 |
| GER40@H4 | 97 | 97 | +0.129 | [-0.039, +0.296] | 0.2043 |
| JP225@H1 | 499 | 408 | -0.053 | [-0.128, +0.022] | 0.2478 |
| JP225@H4 | 88 | 88 | +0.115 | [-0.063, +0.292] | 0.2848 |
| NAS100@H1 | 582 | 447 | +0.047 | [-0.024, +0.117] | 0.2752 |
| NAS100@H4 | 125 | 125 | +0.003 | [-0.145, +0.150] | 0.9751 |
| NZDUSD@H1 | 402 | 352 | -0.075 | [-0.156, +0.007] | 0.1303 |
| NZDUSD@H4 | 101 | 101 | +0.045 | [-0.119, +0.210] | 0.6485 |
| SOLUSD@H1 | 220 | 166 | -0.031 | [-0.141, +0.079] | 0.6423 |
| SOLUSD@H4 | 69 | 68 | -0.037 | [-0.247, +0.174] | 0.7711 |
| UK100@H1 | 402 | 341 | +0.033 | [-0.047, +0.113] | 0.4962 |
| UK100@H4 | 90 | 90 | +0.025 | [-0.151, +0.201] | 0.8125 |
| US500@H1 | 591 | 435 | -0.013 | [-0.085, +0.059] | 0.7692 |
| US500@H4 | 126 | 126 | +0.091 | [-0.056, +0.239] | 0.3059 |
| USDCAD@H1 | 461 | 390 | -0.032 | [-0.108, +0.045] | 0.4946 |
| USDCAD@H4 | 122 | 122 | +0.165 | [+0.016, +0.314] | 0.0687 |
| USDCHF@H1 | 410 | 348 | +0.031 | [-0.051, +0.112] | 0.5392 |
| USDCHF@H4 | 116 | 116 | +0.249 | [+0.098, +0.399] | 0.0072 |
| USDJPY@H1 | 405 | 352 | +0.005 | [-0.076, +0.086] | 0.9177 |
| USDJPY@H4 | 112 | 112 | -0.014 | [-0.171, +0.143] | 0.8843 |
| XAGUSD@H1 | 466 | 389 | -0.051 | [-0.127, +0.025] | 0.2687 |
| XAGUSD@H4 | 111 | 111 | +0.029 | [-0.126, +0.185] | 0.7556 |
| XAUUSD@H1 | 453 | 383 | +0.011 | [-0.066, +0.087] | 0.8163 |
| XAUUSD@H4 | 111 | 111 | -0.075 | [-0.231, +0.081] | 0.4267 |
| XMRUSD@H1 | 66 | 50 | -0.342 | [-0.529, -0.156] | 0.0035 |
| XMRUSD@H4 | 16 | 16 | -0.056 | [-0.486, +0.373] | 0.8206 |
| XNGUSD@H1 | 337 | 281 | +0.119 | [+0.028, +0.210] | 0.0317 |
| XNGUSD@H4 | 70 | 70 | -0.171 | [-0.369, +0.027] | 0.1548 |
| XRPUSD@H1 | 325 | 258 | -0.105 | [-0.194, -0.016] | 0.0515 |
| XRPUSD@H4 | 101 | 99 | +0.002 | [-0.162, +0.167] | 0.9809 |
| XTIUSD@H1 | 421 | 344 | -0.005 | [-0.085, +0.075] | 0.9194 |
| XTIUSD@H4 | 97 | 97 | +0.107 | [-0.060, +0.275] | 0.2905 |

Target before stop: 50% of events vs 46% baseline (excess +0.044, 90% CI [+0.032, +0.055]).
FDR: p 0.9982, BH q - over 541 tests (every formation ever tested, the untested at p = 1).
Detected on 13656 bars of 1738218; 11613 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 12892 trades, E -0.199R, 90% CI [-0.219, -0.178], PF 0.66, total -2564.4R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| NAS100@H1 | 729 | -48.9 | 0.871 | 1 | ok |
| NAS100@H4 | 126 | -6.3 | 0.902 | 0 | ok |
| US500@H1 | 723 | -123.8 | 0.696 | 0 | ok |
| US500@H4 | 126 | -7.4 | 0.885 | 0 | ok |
| AUDUSD@H1 | 464 | -60.7 | 0.769 | 1 | ok |
| AUDUSD@H4 | 94 | +0.6 | 1.013 | 0 | ok |
| BTCUSD@H1 | 515 | -128.5 | 0.591 | 4 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| BTCUSD@H4 | 146 | -15.5 | 0.796 | 0 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| ETHUSD@H1 | 488 | -161.1 | 0.496 | 15 | 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10) |
| ETHUSD@H4 | 148 | -19.1 | 0.769 | 0 | 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10) |
| EURJPY@H1 | 408 | -63.7 | 0.731 | 0 | ok |
| EURJPY@H4 | 100 | +15.8 | 1.391 | 0 | ok |
| EURUSD@H1 | 469 | -48.8 | 0.811 | 0 | ok |
| EURUSD@H4 | 96 | +10.5 | 1.251 | 0 | ok |
| GBPJPY@H1 | 426 | -77.1 | 0.692 | 0 | ok |
| GBPJPY@H4 | 100 | +0.8 | 1.016 | 0 | ok |
| GBPUSD@H1 | 426 | -34.1 | 0.85 | 0 | ok |
| GBPUSD@H4 | 106 | +4.1 | 1.083 | 0 | ok |
| GER40@H1 | 425 | -88.7 | 0.648 | 0 | ok |
| GER40@H4 | 97 | +6.3 | 1.143 | 0 | ok |
| JP225@H1 | 553 | -146.0 | 0.567 | 0 | ok |
| JP225@H4 | 88 | -3.6 | 0.918 | 0 | ok |
| NZDUSD@H1 | 443 | -106.6 | 0.617 | 0 | ok |
| NZDUSD@H4 | 101 | -7.1 | 0.867 | 0 | ok |
| SOLUSD@H1 | 241 | -117.5 | 0.31 | 35 | 71 of 120 months without bars (2016-04 .. 2022-02); 1 thin months (2022-03) |
| SOLUSD@H4 | 76 | -41.2 | 0.297 | 3 | 71 of 120 months without bars (2016-04 .. 2022-02); 1 thin months (2022-03) |
| UK100@H1 | 447 | -63.0 | 0.742 | 0 | ok |
| UK100@H4 | 90 | -6.7 | 0.858 | 0 | ok |
| USDCAD@H1 | 530 | -83.4 | 0.727 | 2 | ok |
| USDCAD@H4 | 122 | +12.9 | 1.239 | 0 | ok |
| USDCHF@H1 | 454 | -49.3 | 0.804 | 0 | ok |
| USDCHF@H4 | 116 | +20.3 | 1.433 | 0 | ok |
| USDJPY@H1 | 439 | -60.6 | 0.757 | 1 | ok |
| USDJPY@H4 | 112 | -9.0 | 0.85 | 0 | ok |
| XAGUSD@H1 | 532 | -239.2 | 0.36 | 1 | ok |
| XAGUSD@H4 | 111 | -54.5 | 0.35 | 0 | ok |
| XAUUSD@H1 | 508 | -62.6 | 0.777 | 0 | ok |
| XAUUSD@H4 | 111 | -20.0 | 0.691 | 0 | ok |
| XMRUSD@H1 | 75 | -71.2 | 0.065 | 8 | 104 of 120 months without bars (2016-04 .. 2024-11) |
| XMRUSD@H4 | 20 | -12.3 | 0.207 | 0 | 104 of 120 months without bars (2016-04 .. 2024-11) |
| XNGUSD@H1 | 401 | -236.7 | 0.217 | 18 | 15 of 120 months without bars (2016-04 .. 2017-06); 6 thin months (2017-07, 2018-07, 2019-03, 2019-04 ...) |
| XNGUSD@H4 | 71 | -51.1 | 0.2 | 0 | 15 of 120 months without bars (2016-04 .. 2017-06); 6 thin months (2017-07, 2018-07, 2019-03, 2019-04 ...) |
| XRPUSD@H1 | 337 | -211.9 | 0.197 | 66 | 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...) |
| XRPUSD@H4 | 113 | -45.1 | 0.398 | 4 | 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...) |
| XTIUSD@H1 | 491 | -52.1 | 0.803 | 2 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |
| XTIUSD@H4 | 98 | -1.2 | 0.975 | 0 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |

_Run time 160 s._
