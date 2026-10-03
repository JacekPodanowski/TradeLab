# round_number_stop_run_fx · REJECTED

Round-number (00/50) break acceleration in FX (continuation). Claim: with the detected side, 0.5 ATR within 1h.
Tracks: EURUSD, GBPUSD, USDJPY × M5, M15. Tested 2026-10-01, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.00 ATR, 90% CI top +0.03 < 0.1

## Event study

Excess = the move to the horizon's close in the claimed direction, in ATR, minus the baseline's move (bars of the same track at the same local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only). Day-clustered errors.

| group | events | days | excess ATR | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 17886 | 2393 | +0.004 | [-0.027, +0.034] | 0.8389 |
| high | 12615 | 1906 | +0.001 | [-0.033, +0.035] | 0.9638 |
| low | 1493 | 821 | +0.011 | [-0.112, +0.134] | 0.8825 |
| mid | 3778 | 1513 | +0.010 | [-0.051, +0.072] | 0.7844 |
| long | 8811 | 2096 | -0.034 | [-0.078, +0.010] | 0.2003 |
| short | 9075 | 2133 | +0.041 | [-0.007, +0.088] | 0.1585 |
| 1st half | 8943 | 1406 | +0.004 | [-0.039, +0.048] | 0.8764 |
| 2nd half | 8943 | 988 | +0.003 | [-0.039, +0.046] | 0.8953 |
| EURUSD@M15 | 2158 | 1226 | -0.017 | [-0.077, +0.043] | 0.6363 |
| EURUSD@M5 | 1326 | 826 | +0.063 | [-0.053, +0.180] | 0.3701 |
| GBPUSD@M15 | 4398 | 1816 | +0.002 | [-0.036, +0.040] | 0.9293 |
| GBPUSD@M5 | 3087 | 1442 | -0.048 | [-0.121, +0.025] | 0.2816 |
| USDJPY@M15 | 4023 | 1505 | +0.009 | [-0.032, +0.049] | 0.7186 |
| USDJPY@M5 | 2894 | 1178 | +0.043 | [-0.033, +0.119] | 0.3519 |

Reached 0.5 ATR: 75% of events vs 73% baseline (excess +0.018, 90% CI [+0.012, +0.024]).
FDR: p 0.8389, BH q 0.9555 over 75 tests (every formation ever tested, the untested at p = 1).
Detected on 19712 bars of 3055521; 17886 events after the no-overlap rule.

## Mini-backtest

Not run: the event study shows no edge that passes FDR.

_Run time 26 s._
