# pdh_sweep_reversal · NEEDS_MORE_DATA

Previous-day high/low sweep and reversal (reversal). Claim: with the detected side, 1.0 ATR within 4h, in 55% of cases.
Tracks: EURUSD, GBPUSD, USDJPY, XAUUSD × M5, M15. Tested 2026-10-01, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** needs_more_data: inconclusive: excess +0.03 ATR, q 1.000

## Event study

Excess = the move to the horizon's close in the claimed direction, in ATR, minus the baseline's move (bars of the same track at the same local hour and ATR tercile of that hour in the year). Day-clustered errors.

| group | events | days | excess ATR | 95% CI | p |
|---|---|---|---|---|---|
| **all** | 26831 | 2574 | +0.030 | [-0.048, +0.107] | 0.4531 |
| high | 11143 | 2127 | +0.050 | [-0.049, +0.149] | 0.3243 |
| low | 6972 | 1717 | +0.105 | [-0.053, +0.263] | 0.1926 |
| mid | 8716 | 2177 | -0.057 | [-0.176, +0.063] | 0.3537 |
| long | 12887 | 2222 | -0.001 | [-0.107, +0.105] | 0.9868 |
| short | 13944 | 2273 | +0.058 | [-0.047, +0.162] | 0.2790 |
| 1st half | 13415 | 1292 | +0.055 | [-0.052, +0.161] | 0.3140 |
| 2nd half | 13416 | 1283 | +0.004 | [-0.108, +0.116] | 0.9383 |
| EURUSD@M15 | 3329 | 1899 | +0.037 | [-0.074, +0.147] | 0.5160 |
| EURUSD@M5 | 3587 | 1985 | +0.162 | [-0.021, +0.345] | 0.0824 |
| GBPUSD@M15 | 3283 | 1847 | -0.069 | [-0.179, +0.041] | 0.2180 |
| GBPUSD@M5 | 3611 | 1964 | -0.035 | [-0.216, +0.145] | 0.7009 |
| USDJPY@M15 | 3143 | 1766 | +0.010 | [-0.098, +0.117] | 0.8559 |
| USDJPY@M5 | 3457 | 1862 | +0.070 | [-0.107, +0.248] | 0.4380 |
| XAUUSD@M15 | 3077 | 1762 | +0.022 | [-0.090, +0.133] | 0.7051 |
| XAUUSD@M5 | 3344 | 1865 | +0.031 | [-0.149, +0.210] | 0.7364 |

Reached 1.0 ATR: 74% of events vs 74% baseline (excess +0.001, 95% CI [-0.005, +0.007]); claimed 55%.
FDR: p 0.4531, BH q 1.0000 over 47 tests (every formation ever tested, the untested at p = 1).
Detected on 136405 bars of 4058423; 26831 events after the no-overlap rule.

## Mini-backtest

Not run: the event study shows no edge that passes FDR.

_Run time 38 s._
