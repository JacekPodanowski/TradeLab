# nas100_last_half_hour_momentum · REJECTED

NAS100 first half hour predicts the last half hour (timing). Claim: with the detected side, 0.3 ATR within 30m, in 55% of cases.
Tracks: NAS100 × M5, M15, M30. Tested 2026-10-01, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.05 ATR, 90% CI top +0.00 < 0.1

## Event study

Excess = the move to the horizon's close in the claimed direction, in ATR, minus the baseline's move (bars of the same track at the same local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only). Day-clustered errors.

| group | events | days | excess ATR | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 6691 | 2346 | -0.045 | [-0.094, +0.003] | 0.1223 |
| high | 2293 | 948 | -0.047 | [-0.123, +0.030] | 0.3191 |
| low | 2431 | 968 | -0.056 | [-0.138, +0.025] | 0.2565 |
| mid | 1967 | 942 | -0.030 | [-0.109, +0.048] | 0.5242 |
| long | 3767 | 1316 | -0.027 | [-0.092, +0.037] | 0.4840 |
| short | 2924 | 1031 | -0.068 | [-0.141, +0.004] | 0.1215 |
| 1st half | 3344 | 1171 | +0.012 | [-0.059, +0.082] | 0.7837 |
| 2nd half | 3347 | 1175 | -0.102 | [-0.168, -0.036] | 0.0106 |
| NAS100@M15 | 2225 | 2225 | -0.039 | [-0.080, +0.002] | 0.1139 |
| NAS100@M30 | 2122 | 2122 | -0.031 | [-0.063, +0.001] | 0.1064 |
| NAS100@M5 | 2344 | 2344 | -0.064 | [-0.136, +0.008] | 0.1449 |

Reached 0.3 ATR: 76% of events vs 76% baseline (excess +0.004, 90% CI [-0.009, +0.017]); claimed 55%.
FDR: p 0.1223, BH q 0.3456 over 65 tests (every formation ever tested, the untested at p = 1).
Detected on 6691 bars of 1118563; 6691 events after the no-overlap rule.

## Mini-backtest

Not run: the event study shows no edge that passes FDR.

_Run time 23 s._
