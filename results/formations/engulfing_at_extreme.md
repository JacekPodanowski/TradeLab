# engulfing_at_extreme · REJECTED

Engulfing bar at a 20-bar extreme (reversal). Claim: with the detected side, 1.0 ATR within 10 bars, in 50% of cases.
Tracks: XAUUSD, NAS100, EURUSD, GBPUSD, USDJPY, BTCUSD × M15, H1. Tested 2026-10-01, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.04 ATR, 90% CI top -0.01 < 0.1

## Event study

Excess = the move to the horizon's close in the claimed direction, in ATR, minus the baseline's move (bars of the same track at the same local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only). Day-clustered errors.

| group | events | days | excess ATR | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 32010 | 2603 | -0.039 | [-0.066, -0.012] | 0.0170 |
| high | 10815 | 2256 | -0.018 | [-0.057, +0.021] | 0.4542 |
| low | 11458 | 2219 | -0.071 | [-0.119, -0.022] | 0.0167 |
| mid | 9737 | 2416 | -0.025 | [-0.072, +0.022] | 0.3870 |
| long | 15222 | 2588 | -0.014 | [-0.053, +0.025] | 0.5491 |
| short | 16788 | 2591 | -0.061 | [-0.102, -0.021] | 0.0130 |
| 1st half | 16005 | 1402 | -0.032 | [-0.070, +0.005] | 0.1568 |
| 2nd half | 16005 | 1202 | -0.045 | [-0.083, -0.007] | 0.0503 |
| BTCUSD@H1 | 812 | 740 | -0.171 | [-0.325, -0.018] | 0.0661 |
| BTCUSD@M15 | 3531 | 1879 | -0.099 | [-0.188, -0.010] | 0.0664 |
| EURUSD@H1 | 1091 | 994 | -0.026 | [-0.157, +0.104] | 0.7385 |
| EURUSD@M15 | 4545 | 2258 | +0.027 | [-0.037, +0.091] | 0.4916 |
| GBPUSD@H1 | 1173 | 1060 | -0.070 | [-0.184, +0.045] | 0.3177 |
| GBPUSD@M15 | 4698 | 2271 | -0.003 | [-0.066, +0.059] | 0.9337 |
| NAS100@H1 | 1015 | 941 | +0.050 | [-0.083, +0.184] | 0.5365 |
| NAS100@M15 | 4294 | 2235 | -0.041 | [-0.117, +0.035] | 0.3741 |
| USDJPY@H1 | 1078 | 973 | -0.029 | [-0.148, +0.091] | 0.6942 |
| USDJPY@M15 | 4373 | 2237 | -0.062 | [-0.124, +0.000] | 0.1012 |
| XAUUSD@H1 | 1065 | 972 | -0.116 | [-0.240, +0.007] | 0.1214 |
| XAUUSD@M15 | 4335 | 2233 | -0.046 | [-0.112, +0.020] | 0.2472 |

Reached 1.0 ATR: 61% of events vs 60% baseline (excess +0.004, 90% CI [-0.000, +0.009]); claimed 50%.
FDR: p 0.0170, BH q 0.1021 over 57 tests (every formation ever tested, the untested at p = 1).
Detected on 35687 bars of 1877318; 32010 events after the no-overlap rule.

## Mini-backtest

Not run: the event study shows no edge that passes FDR.

_Run time 53 s._
