# breakout_retest_pd_level · REJECTED

Breakout of the previous day's high/low, retest holds (continuation). Claim: with the detected side, 1.0 ATR within 4h.
Tracks: EURUSD, GBPUSD, USDJPY, XAUUSD, NAS100 × M15. Tested 2026-10-01, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.01 ATR, 95% CI top +0.07 < 0.1

## Event study

Excess = the move to the horizon's close in the claimed direction, in ATR, minus the baseline's move (bars of the same track at the same local hour and ATR tercile of that hour in the year). Day-clustered errors.

| group | events | days | excess ATR | 95% CI | p |
|---|---|---|---|---|---|
| **all** | 6315 | 2330 | -0.014 | [-0.101, +0.073] | 0.7496 |
| high | 2405 | 1354 | -0.081 | [-0.201, +0.039] | 0.1865 |
| low | 1807 | 1115 | +0.187 | [+0.000, +0.373] | 0.0492 |
| mid | 2103 | 1352 | -0.110 | [-0.249, +0.028] | 0.1184 |
| long | 3488 | 1789 | -0.018 | [-0.136, +0.099] | 0.7568 |
| short | 2827 | 1557 | -0.009 | [-0.132, +0.115] | 0.8900 |
| 1st half | 3157 | 1183 | -0.118 | [-0.229, -0.006] | 0.0391 |
| 2nd half | 3158 | 1148 | +0.089 | [-0.043, +0.222] | 0.1864 |
| EURUSD@M15 | 1252 | 1027 | -0.025 | [-0.215, +0.166] | 0.7990 |
| GBPUSD@M15 | 1310 | 1081 | -0.099 | [-0.269, +0.071] | 0.2532 |
| NAS100@M15 | 1320 | 1078 | -0.077 | [-0.278, +0.124] | 0.4516 |
| USDJPY@M15 | 1244 | 1009 | +0.055 | [-0.121, +0.231] | 0.5393 |
| XAUUSD@M15 | 1189 | 972 | +0.088 | [-0.093, +0.269] | 0.3402 |

Reached 1.0 ATR: 63% of events vs 65% baseline (excess -0.018, 95% CI [-0.029, -0.007]).
FDR: p 0.7496, BH q 1.0000 over 39 tests (every formation ever tested, the untested at p = 1).
Detected on 10038 bars of 1263541; 6315 events after the no-overlap rule.

## Mini-backtest

Not run: the event study shows no edge that passes FDR.

_Run time 65 s._
