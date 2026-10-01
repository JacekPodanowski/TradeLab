# asian_range_london_breakout · REJECTED

Asian-range breakout at the London open (breakout). Claim: with the detected side, 1.0 ATR within 3h, in 50% of cases.
Tracks: EURUSD, GBPUSD, XAUUSD × M5, M15. Tested 2026-10-01, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.12 ATR, 95% CI top +0.00 < 0.1

## Event study

Excess = the move to the horizon's close in the claimed direction, in ATR, minus the baseline's move (bars of the same track at the same local hour and ATR tercile of that hour in the year). Day-clustered errors.

| group | events | days | excess ATR | 95% CI | p |
|---|---|---|---|---|---|
| **all** | 13726 | 2550 | -0.119 | [-0.240, +0.001] | 0.0525 |
| high | 4645 | 1559 | -0.071 | [-0.239, +0.097] | 0.4067 |
| low | 4424 | 1499 | -0.067 | [-0.295, +0.162] | 0.5666 |
| mid | 4657 | 1824 | -0.217 | [-0.394, -0.040] | 0.0160 |
| long | 6899 | 1907 | -0.116 | [-0.301, +0.068] | 0.2165 |
| short | 6827 | 1878 | -0.122 | [-0.311, +0.066] | 0.2039 |
| 1st half | 6863 | 1254 | -0.098 | [-0.268, +0.073] | 0.2605 |
| 2nd half | 6863 | 1297 | -0.141 | [-0.312, +0.030] | 0.1063 |
| EURUSD@M15 | 2311 | 2115 | -0.067 | [-0.214, +0.080] | 0.3722 |
| EURUSD@M5 | 2559 | 2254 | -0.114 | [-0.333, +0.105] | 0.3084 |
| GBPUSD@M15 | 2511 | 2251 | -0.149 | [-0.296, -0.001] | 0.0480 |
| GBPUSD@M5 | 2727 | 2343 | -0.134 | [-0.362, +0.095] | 0.2507 |
| XAUUSD@M15 | 1725 | 1674 | -0.115 | [-0.236, +0.007] | 0.0653 |
| XAUUSD@M5 | 1893 | 1822 | -0.135 | [-0.330, +0.060] | 0.1755 |

Reached 1.0 ATR: 78% of events vs 78% baseline (excess -0.005, 95% CI [-0.014, +0.003]); claimed 50%.
FDR: p 0.0525, BH q 0.3779 over 36 tests (every formation ever tested, the untested at p = 1).
Detected on 23657 bars of 3039939; 13726 events after the no-overlap rule.

## Mini-backtest

Not run: the event study shows no edge that passes FDR.

_Run time 32 s._
