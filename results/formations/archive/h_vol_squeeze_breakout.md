# h_vol_squeeze_breakout · REJECTED

Volatility squeeze breakout (breakout). Claim: with the detected side, 1.0 ATR within 12 bars.
Tracks: XAUUSD, NAS100, EURUSD, GBPUSD × M15, M30, H1. Tested 2026-10-25, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.01 R, 90% CI top +0.01 < 0.1; as a trade -0.17R after costs on 17528

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 17324 | 2586 | -0.005 | [-0.019, +0.008] | 0.5200 |
| high | 5594 | 1823 | +0.003 | [-0.020, +0.027] | 0.8118 |
| low | 6276 | 1896 | -0.022 | [-0.044, +0.001] | 0.1111 |
| mid | 5454 | 2072 | +0.005 | [-0.018, +0.027] | 0.7332 |
| long | 8896 | 2374 | -0.006 | [-0.025, +0.014] | 0.6339 |
| short | 8428 | 2350 | -0.005 | [-0.024, +0.014] | 0.6702 |
| 1st half | 8661 | 1286 | -0.001 | [-0.019, +0.018] | 0.9601 |
| 2nd half | 8663 | 1301 | -0.010 | [-0.030, +0.010] | 0.4058 |
| EURUSD@H1 | 701 | 696 | +0.044 | [-0.017, +0.105] | 0.2362 |
| EURUSD@M15 | 2357 | 1744 | -0.096 | [-0.129, -0.063] | 0.0000 |
| EURUSD@M30 | 1424 | 1323 | -0.087 | [-0.131, -0.044] | 0.0010 |
| GBPUSD@H1 | 699 | 691 | +0.021 | [-0.040, +0.081] | 0.5693 |
| GBPUSD@M15 | 2365 | 1782 | -0.046 | [-0.080, -0.013] | 0.0232 |
| GBPUSD@M30 | 1459 | 1379 | +0.021 | [-0.022, +0.064] | 0.4213 |
| NAS100@H1 | 573 | 562 | +0.045 | [-0.022, +0.112] | 0.2642 |
| NAS100@M15 | 2208 | 1727 | +0.022 | [-0.013, +0.057] | 0.3006 |
| NAS100@M30 | 1306 | 1227 | +0.048 | [+0.003, +0.093] | 0.0813 |
| XAUUSD@H1 | 615 | 606 | +0.067 | [+0.002, +0.133] | 0.0920 |
| XAUUSD@M15 | 2388 | 1742 | +0.013 | [-0.021, +0.047] | 0.5225 |
| XAUUSD@M30 | 1229 | 1154 | +0.067 | [+0.020, +0.113] | 0.0186 |

Target before stop: 48% of events vs 48% baseline (excess +0.003, 90% CI [-0.004, +0.010]).
FDR: p 0.5200, BH q 0.8902 over 605 tests (every formation ever tested, the untested at p = 1).
Detected on 17608 bars of 1880067; 17324 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 17528 trades, E -0.170R, 90% CI [-0.184, -0.157], PF 0.70, total -2986.7R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@M15 | 2427 | -411.0 | 0.698 | 4 | ok |
| XAUUSD@M30 | 1236 | -89.1 | 0.861 | 2 | ok |
| XAUUSD@H1 | 622 | -22.0 | 0.928 | 0 | ok |
| NAS100@M15 | 2193 | -470.6 | 0.612 | 46 | ok |
| NAS100@M30 | 1333 | -126.4 | 0.813 | 2 | ok |
| NAS100@H1 | 580 | -27.5 | 0.901 | 3 | ok |
| EURUSD@M15 | 2392 | -704.5 | 0.546 | 3 | ok |
| EURUSD@M30 | 1448 | -297.2 | 0.658 | 3 | ok |
| EURUSD@H1 | 707 | -40.9 | 0.886 | 0 | ok |
| GBPUSD@M15 | 2395 | -588.6 | 0.6 | 10 | ok |
| GBPUSD@M30 | 1485 | -168.3 | 0.793 | 5 | ok |
| GBPUSD@H1 | 710 | -40.6 | 0.886 | 0 | ok |

_Run time 76 s._
