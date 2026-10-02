# xtiusd_last_half_hour_momentum · REJECTED

XTIUSD first half hour predicts the last half hour (timing). Claim: with the detected side, 0.3 ATR within 30m, in 55% of cases.
Tracks: XTIUSD × M5, M15, M30. Tested 2026-10-02, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.02 ATR, 90% CI top -0.00 < 0.1

## Event study

Excess = the move to the horizon's close in the claimed direction, in ATR, minus the baseline's move (bars of the same track at the same local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only). Day-clustered errors.

| group | events | days | excess ATR | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 5847 | 2052 | -0.023 | [-0.046, -0.000] | 0.0951 |
| high | 1758 | 739 | -0.017 | [-0.061, +0.026] | 0.5138 |
| low | 2377 | 974 | -0.037 | [-0.068, -0.006] | 0.0509 |
| mid | 1712 | 861 | -0.009 | [-0.048, +0.029] | 0.6858 |
| long | 3081 | 1078 | -0.035 | [-0.067, -0.003] | 0.0690 |
| short | 2766 | 974 | -0.010 | [-0.042, +0.023] | 0.6215 |
| 1st half | 2921 | 1031 | -0.004 | [-0.037, +0.029] | 0.8475 |
| 2nd half | 2926 | 1021 | -0.042 | [-0.074, -0.011] | 0.0269 |
| XTIUSD@M15 | 1944 | 1944 | -0.018 | [-0.035, -0.000] | 0.0937 |
| XTIUSD@M30 | 1853 | 1853 | -0.013 | [-0.026, -0.000] | 0.0971 |
| XTIUSD@M5 | 2050 | 2050 | -0.037 | [-0.074, +0.000] | 0.1005 |

Reached 0.3 ATR: 51% of events vs 51% baseline (excess -0.003, 90% CI [-0.018, +0.012]); claimed 55%.
FDR: p 0.0951, BH q 0.2893 over 85 tests (every formation ever tested, the untested at p = 1).
Detected on 5847 bars of 918776; 5847 events after the no-overlap rule.

## Mini-backtest

Not run: the event study shows no edge that passes FDR.

_Run time 18 s._
