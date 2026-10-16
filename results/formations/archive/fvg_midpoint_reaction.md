# fvg_midpoint_reaction · REJECTED

Fair value gap retrace (3-candle imbalance) (reversal). Claim: against the detected side, 1.0 ATR within 12 bars.
Tracks: NAS100, US500, XAUUSD, XAGUSD × M15, H1. Tested 2026-10-16, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.01 R, 90% CI top +0.01 < 0.1; as a trade -0.34R after costs on 174936

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 102382 | 2592 | +0.008 | [+0.003, +0.014] | 0.0130 |
| high | 36055 | 2287 | +0.005 | [-0.004, +0.015] | 0.3532 |
| low | 35992 | 2238 | +0.006 | [-0.003, +0.015] | 0.2799 |
| mid | 30335 | 2474 | +0.015 | [+0.005, +0.025] | 0.0107 |
| long | 49617 | 2583 | +0.007 | [-0.002, +0.016] | 0.2090 |
| short | 52765 | 2591 | +0.010 | [+0.001, +0.019] | 0.0700 |
| 1st half | 51191 | 1298 | +0.006 | [-0.001, +0.014] | 0.1805 |
| 2nd half | 51191 | 1295 | +0.010 | [+0.003, +0.018] | 0.0290 |
| NAS100@H1 | 5191 | 2533 | -0.020 | [-0.042, +0.001] | 0.1209 |
| NAS100@M15 | 20697 | 2586 | -0.007 | [-0.018, +0.003] | 0.2587 |
| US500@H1 | 5154 | 2538 | -0.005 | [-0.027, +0.017] | 0.7283 |
| US500@M15 | 20585 | 2586 | +0.012 | [+0.001, +0.023] | 0.0675 |
| XAGUSD@H1 | 4928 | 2515 | +0.014 | [-0.008, +0.037] | 0.2953 |
| XAGUSD@M15 | 20493 | 2585 | +0.032 | [+0.021, +0.043] | 0.0000 |
| XAUUSD@H1 | 4944 | 2526 | -0.026 | [-0.049, -0.004] | 0.0564 |
| XAUUSD@M15 | 20390 | 2586 | +0.014 | [+0.003, +0.025] | 0.0300 |

Target before stop: 47% of events vs 47% baseline (excess +0.004, 90% CI [+0.001, +0.007]).
FDR: p 0.0130, BH q 0.1458 over 570 tests (every formation ever tested, the untested at p = 1).
Detected on 248488 bars of 1304555; 102382 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 174936 trades, E -0.339R, 90% CI [-0.344, -0.333], PF 0.46, total -59228.2R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| NAS100@M15 | 36000 | -9317.0 | 0.554 | 1178 | ok |
| NAS100@H1 | 8899 | -1279.0 | 0.732 | 29 | ok |
| US500@M15 | 35544 | -14149.4 | 0.379 | 2921 | ok |
| US500@H1 | 8863 | -1998.3 | 0.603 | 74 | ok |
| XAUUSD@M15 | 35461 | -6418.5 | 0.678 | 47 | ok |
| XAUUSD@H1 | 8503 | -929.6 | 0.796 | 11 | ok |
| XAGUSD@M15 | 33198 | -21554.3 | 0.179 | 4858 | ok |
| XAGUSD@H1 | 8468 | -3582.2 | 0.375 | 25 | ok |

_Run time 103 s._
