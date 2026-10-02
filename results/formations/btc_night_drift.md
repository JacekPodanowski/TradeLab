# btc_night_drift · NEEDS_MORE_DATA

BTCUSD rises in the 22:00-24:00 UTC hours (timing). Claim: with the detected side, 0.3 ATR within 2h.
Tracks: BTCUSD × M15. Tested 2026-10-02, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** needs_more_data: inconclusive: excess +0.04 ATR, q 0.699

## Event study

Excess = the move to the horizon's close in the claimed direction, in ATR, minus the baseline's move (bars of the same track at the same local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only). Day-clustered errors.

| group | events | days | excess ATR | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 2269 | 2269 | +0.043 | [-0.029, +0.115] | 0.3243 |
| high | 788 | 788 | +0.015 | [-0.086, +0.117] | 0.8050 |
| low | 818 | 818 | +0.077 | [-0.069, +0.224] | 0.3837 |
| mid | 663 | 663 | +0.034 | [-0.083, +0.151] | 0.6330 |
| long | 2269 | 2269 | +0.043 | [-0.029, +0.115] | 0.3243 |
| 1st half | 1134 | 1134 | +0.048 | [-0.059, +0.155] | 0.4629 |
| 2nd half | 1135 | 1135 | +0.038 | [-0.058, +0.135] | 0.5109 |
| BTCUSD@M15 | 2269 | 2269 | +0.043 | [-0.029, +0.115] | 0.3243 |

Reached 0.3 ATR: 84% of events vs 84% baseline (excess +0.006, 90% CI [-0.007, +0.018]).
FDR: p 0.3243, BH q 0.6985 over 84 tests (every formation ever tested, the untested at p = 1).
Detected on 2269 bars of 237733; 2269 events after the no-overlap rule.

## Mini-backtest

Not run: the event study shows no edge that passes FDR.

_Run time 8 s._
