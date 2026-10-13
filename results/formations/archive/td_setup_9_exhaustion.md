# td_setup_9_exhaustion · REJECTED

TD Sequential Buy/Sell Setup 9 exhaustion (reversal). Claim: with the detected side, 1.0 ATR within 10 bars.
Tracks: EURUSD, GBPUSD, USDJPY, AUDUSD, USDCAD, USDCHF, XAUUSD, NAS100, XTIUSD × H1, H4. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.01 R, 90% CI top +0.02 < 0.1; as a trade -0.09R after costs on 17299

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 16602 | 2580 | +0.010 | [-0.005, +0.024] | 0.2596 |
| high | 5431 | 1801 | -0.015 | [-0.040, +0.009] | 0.2959 |
| low | 6285 | 1934 | +0.020 | [-0.003, +0.042] | 0.1459 |
| mid | 4886 | 1986 | +0.026 | [+0.001, +0.050] | 0.0900 |
| long | 7644 | 2413 | -0.003 | [-0.023, +0.017] | 0.7942 |
| short | 8958 | 2504 | +0.021 | [+0.003, +0.039] | 0.0580 |
| 1st half | 8301 | 1314 | +0.005 | [-0.015, +0.025] | 0.6585 |
| 2nd half | 8301 | 1266 | +0.014 | [-0.006, +0.035] | 0.2549 |
| AUDUSD@H1 | 1571 | 1411 | +0.058 | [+0.017, +0.098] | 0.0188 |
| AUDUSD@H4 | 352 | 352 | -0.036 | [-0.124, +0.051] | 0.4915 |
| EURUSD@H1 | 1554 | 1381 | +0.035 | [-0.005, +0.075] | 0.1448 |
| EURUSD@H4 | 327 | 327 | -0.061 | [-0.152, +0.030] | 0.2683 |
| GBPUSD@H1 | 1541 | 1389 | -0.024 | [-0.065, +0.016] | 0.3167 |
| GBPUSD@H4 | 351 | 351 | +0.010 | [-0.078, +0.098] | 0.8493 |
| NAS100@H1 | 1566 | 1359 | -0.053 | [-0.092, -0.013] | 0.0278 |
| NAS100@H4 | 350 | 350 | +0.122 | [+0.034, +0.209] | 0.0223 |
| USDCAD@H1 | 1532 | 1354 | +0.001 | [-0.040, +0.042] | 0.9760 |
| USDCAD@H4 | 358 | 358 | -0.050 | [-0.137, +0.036] | 0.3350 |
| USDCHF@H1 | 1467 | 1310 | +0.093 | [+0.052, +0.135] | 0.0002 |
| USDCHF@H4 | 342 | 342 | +0.021 | [-0.066, +0.109] | 0.6916 |
| USDJPY@H1 | 1562 | 1392 | -0.036 | [-0.078, +0.006] | 0.1603 |
| USDJPY@H4 | 362 | 362 | +0.004 | [-0.082, +0.090] | 0.9384 |
| XAUUSD@H1 | 1509 | 1335 | +0.013 | [-0.029, +0.055] | 0.6120 |
| XAUUSD@H4 | 357 | 357 | +0.040 | [-0.047, +0.126] | 0.4468 |
| XTIUSD@H1 | 1220 | 1107 | +0.006 | [-0.041, +0.052] | 0.8361 |
| XTIUSD@H4 | 281 | 281 | +0.045 | [-0.052, +0.142] | 0.4454 |

Target before stop: 47% of events vs 47% baseline (excess +0.004, 90% CI [-0.004, +0.011]).
FDR: p 0.2596, BH q 0.7168 over 381 tests (every formation ever tested, the untested at p = 1).
Detected on 16704 bars of 743863; 16602 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 17299 trades, E -0.094R, 90% CI [-0.109, -0.080], PF 0.82, total -1632.4R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| EURUSD@H1 | 1555 | -101.3 | 0.869 | 3 | ok |
| EURUSD@H4 | 398 | -49.5 | 0.774 | 0 | ok |
| GBPUSD@H1 | 1552 | -177.7 | 0.78 | 4 | ok |
| GBPUSD@H4 | 419 | +2.2 | 1.011 | 0 | ok |
| USDJPY@H1 | 1568 | -255.3 | 0.713 | 2 | ok |
| USDJPY@H4 | 435 | -31.6 | 0.863 | 0 | ok |
| AUDUSD@H1 | 1576 | -76.1 | 0.904 | 3 | ok |
| AUDUSD@H4 | 417 | -52.1 | 0.777 | 1 | ok |
| USDCAD@H1 | 1537 | -162.7 | 0.797 | 4 | ok |
| USDCAD@H4 | 420 | -14.6 | 0.931 | 2 | ok |
| USDCHF@H1 | 1468 | -63.0 | 0.911 | 6 | ok |
| USDCHF@H4 | 405 | -37.6 | 0.823 | 1 | ok |
| XAUUSD@H1 | 1532 | -129.5 | 0.838 | 3 | ok |
| XAUUSD@H4 | 427 | -1.4 | 0.993 | 2 | ok |
| NAS100@H1 | 1588 | -283.1 | 0.671 | 6 | ok |
| NAS100@H4 | 418 | +2.4 | 1.012 | 2 | ok |
| XTIUSD@H1 | 1252 | -188.1 | 0.72 | 3 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |
| XTIUSD@H4 | 332 | -13.2 | 0.921 | 4 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |

_Run time 79 s._
