# breakout_retest_pd_level · REJECTED

Breakout of the previous day's high/low, retest holds (continuation). Claim: with the detected side, 1.0 ATR within 4h.
Tracks: EURUSD, GBPUSD, USDJPY, XAUUSD, NAS100 × M15. Tested 2026-10-01, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.01 ATR, 90% CI top +0.06 < 0.1

## Event study

Excess = the move to the horizon's close in the claimed direction, in ATR, minus the baseline's move (bars of the same track at the same local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only). Day-clustered errors.

| group | events | days | excess ATR | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 6315 | 2330 | -0.010 | [-0.083, +0.062] | 0.8131 |
| high | 2414 | 1365 | -0.062 | [-0.160, +0.037] | 0.3008 |
| low | 1983 | 1175 | +0.116 | [-0.031, +0.263] | 0.1922 |
| mid | 1918 | 1293 | -0.077 | [-0.204, +0.051] | 0.3211 |
| long | 3488 | 1789 | -0.013 | [-0.111, +0.085] | 0.8255 |
| short | 2827 | 1557 | -0.007 | [-0.110, +0.096] | 0.9099 |
| 1st half | 3157 | 1183 | -0.119 | [-0.213, -0.025] | 0.0367 |
| 2nd half | 3158 | 1148 | +0.098 | [-0.013, +0.209] | 0.1453 |
| EURUSD@M15 | 1252 | 1027 | -0.029 | [-0.189, +0.130] | 0.7614 |
| GBPUSD@M15 | 1310 | 1081 | -0.097 | [-0.239, +0.045] | 0.2593 |
| NAS100@M15 | 1320 | 1078 | -0.075 | [-0.244, +0.093] | 0.4609 |
| USDJPY@M15 | 1244 | 1009 | +0.069 | [-0.078, +0.217] | 0.4409 |
| XAUUSD@M15 | 1189 | 972 | +0.094 | [-0.058, +0.246] | 0.3077 |

Reached 1.0 ATR: 63% of events vs 65% baseline (excess -0.017, 90% CI [-0.027, -0.008]).
FDR: p 0.8131, BH q 0.9191 over 52 tests (every formation ever tested, the untested at p = 1).
Detected on 10038 bars of 1263541; 6315 events after the no-overlap rule.

## Mini-backtest

Not run: the event study shows no edge that passes FDR.

_Run time 37 s._
