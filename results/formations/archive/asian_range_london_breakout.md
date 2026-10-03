# asian_range_london_breakout · REJECTED

Asian-range breakout at the London open (breakout). Claim: with the detected side, 1.0 ATR within 3h, in 50% of cases.
Tracks: EURUSD, GBPUSD, XAUUSD × M5, M15. Tested 2026-10-01, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.12 ATR, 90% CI top -0.02 < 0.1

## Event study

Excess = the move to the horizon's close in the claimed direction, in ATR, minus the baseline's move (bars of the same track at the same local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only). Day-clustered errors.

| group | events | days | excess ATR | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 13726 | 2550 | -0.120 | [-0.221, -0.019] | 0.0504 |
| high | 4684 | 1601 | -0.101 | [-0.243, +0.042] | 0.2442 |
| low | 4700 | 1582 | -0.088 | [-0.269, +0.093] | 0.4243 |
| mid | 4342 | 1814 | -0.176 | [-0.333, -0.020] | 0.0640 |
| long | 6899 | 1907 | -0.117 | [-0.272, +0.038] | 0.2133 |
| short | 6827 | 1878 | -0.124 | [-0.282, +0.035] | 0.1994 |
| 1st half | 6863 | 1254 | -0.099 | [-0.242, +0.043] | 0.2518 |
| 2nd half | 6863 | 1297 | -0.141 | [-0.285, +0.002] | 0.1055 |
| EURUSD@M15 | 2311 | 2115 | -0.067 | [-0.191, +0.056] | 0.3683 |
| EURUSD@M5 | 2559 | 2254 | -0.117 | [-0.301, +0.067] | 0.2949 |
| GBPUSD@M15 | 2511 | 2251 | -0.146 | [-0.270, -0.022] | 0.0523 |
| GBPUSD@M5 | 2727 | 2343 | -0.141 | [-0.333, +0.050] | 0.2250 |
| XAUUSD@M15 | 1725 | 1674 | -0.115 | [-0.217, -0.013] | 0.0639 |
| XAUUSD@M5 | 1893 | 1822 | -0.130 | [-0.293, +0.034] | 0.1927 |

Reached 1.0 ATR: 78% of events vs 78% baseline (excess -0.005, 90% CI [-0.013, +0.002]); claimed 50%.
FDR: p 0.0504, BH q 0.1715 over 49 tests (every formation ever tested, the untested at p = 1).
Detected on 23657 bars of 3039939; 13726 events after the no-overlap rule.

## Mini-backtest

Not run: the event study shows no edge that passes FDR.

_Run time 13 s._
