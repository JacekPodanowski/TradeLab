# h_zscore_extreme_reversion · REJECTED

Extreme Z-score mean reversion (reversal). Claim: with the detected side, 1.0 ATR within 10 bars.
Tracks: XAUUSD, NAS100, EURUSD, GBPUSD, USDJPY, BTCUSD, XTIUSD × M15, H1. Tested 2026-11-03, period 2016-05 .. 2026-05 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.00 R, 90% CI top +0.01 < 0.1; as a trade -0.19R after costs on 71170

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 51277 | 2608 | -0.002 | [-0.010, +0.006] | 0.7078 |
| high | 18891 | 2448 | +0.004 | [-0.010, +0.017] | 0.6593 |
| low | 16901 | 2344 | +0.000 | [-0.013, +0.014] | 0.9641 |
| mid | 15485 | 2516 | -0.011 | [-0.024, +0.003] | 0.1979 |
| long | 25111 | 2596 | +0.012 | [+0.001, +0.023] | 0.0825 |
| short | 26166 | 2600 | -0.015 | [-0.026, -0.004] | 0.0219 |
| 1st half | 25638 | 1362 | -0.010 | [-0.021, +0.001] | 0.1443 |
| 2nd half | 25639 | 1247 | +0.006 | [-0.005, +0.017] | 0.3656 |
| BTCUSD@H1 | 1332 | 1142 | -0.092 | [-0.137, -0.047] | 0.0008 |
| BTCUSD@M15 | 5270 | 2254 | -0.050 | [-0.073, -0.028] | 0.0002 |
| EURUSD@H1 | 1512 | 1370 | +0.030 | [-0.012, +0.072] | 0.2420 |
| EURUSD@M15 | 6445 | 2584 | +0.058 | [+0.039, +0.078] | 0.0000 |
| GBPUSD@H1 | 1507 | 1373 | +0.011 | [-0.030, +0.052] | 0.6532 |
| GBPUSD@M15 | 6529 | 2578 | +0.037 | [+0.016, +0.057] | 0.0029 |
| NAS100@H1 | 1379 | 1272 | -0.105 | [-0.148, -0.062] | 0.0001 |
| NAS100@M15 | 5906 | 2554 | -0.001 | [-0.022, +0.020] | 0.9416 |
| USDJPY@H1 | 1492 | 1323 | -0.023 | [-0.065, +0.019] | 0.3693 |
| USDJPY@M15 | 6044 | 2552 | +0.001 | [-0.020, +0.022] | 0.9351 |
| XAUUSD@H1 | 1430 | 1308 | -0.087 | [-0.131, -0.044] | 0.0009 |
| XAUUSD@M15 | 5896 | 2541 | -0.011 | [-0.032, +0.010] | 0.3742 |
| XTIUSD@H1 | 1241 | 1154 | -0.019 | [-0.065, +0.027] | 0.5058 |
| XTIUSD@M15 | 5294 | 2242 | +0.002 | [-0.020, +0.024] | 0.8690 |

Target before stop: 48% of events vs 47% baseline (excess +0.008, 90% CI [+0.004, +0.012]).
FDR: p 0.7078, BH q 0.9755 over 633 tests (every formation ever tested, the untested at p = 1).
Detected on 77682 bars of 2246227; 51277 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 71170 trades, E -0.195R, 90% CI [-0.202, -0.188], PF 0.66, total -13871.0R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@M15 | 8236 | -1553.2 | 0.669 | 6 | ok |
| XAUUSD@H1 | 1908 | -264.8 | 0.749 | 0 | ok |
| NAS100@M15 | 8190 | -1592.2 | 0.653 | 94 | ok |
| NAS100@H1 | 1810 | -376.2 | 0.636 | 9 | ok |
| EURUSD@M15 | 9252 | -1052.1 | 0.788 | 19 | ok |
| EURUSD@H1 | 2032 | -123.9 | 0.878 | 2 | ok |
| GBPUSD@M15 | 9480 | -1275.3 | 0.755 | 15 | ok |
| GBPUSD@H1 | 2009 | -124.9 | 0.876 | 3 | ok |
| USDJPY@M15 | 8433 | -1889.7 | 0.624 | 10 | ok |
| USDJPY@H1 | 1969 | -265.1 | 0.759 | 3 | ok |
| BTCUSD@M15 | 6872 | -2554.1 | 0.434 | 398 | 13 of 120 months without bars (2016-05 .. 2017-05); 1 thin months (2017-06) |
| BTCUSD@H1 | 1731 | -497.6 | 0.542 | 33 | 13 of 120 months without bars (2016-05 .. 2017-05); 1 thin months (2017-06) |
| XTIUSD@M15 | 7596 | -2007.8 | 0.563 | 13 | 14 of 120 months without bars (2016-05 .. 2017-06); 1 thin months (2017-07) |
| XTIUSD@H1 | 1652 | -294.2 | 0.685 | 4 | 14 of 120 months without bars (2016-05 .. 2017-06); 1 thin months (2017-07) |

_Run time 104 s._
