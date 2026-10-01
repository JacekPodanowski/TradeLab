# nas100_turn_of_month · NEEDS_MORE_DATA

NAS100 turn of the month (last trading day to the third of the next month) (timing). Claim: with the detected side, 0.5 ATR within 4d.
Tracks: NAS100 × H1. Tested 2026-10-01, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** needs_more_data: inconclusive: excess +0.02 ATR, q 1.000

## Event study

Excess = the move to the horizon's close in the claimed direction, in ATR, minus the baseline's move (bars of the same track at the same local hour and ATR tercile of that hour in the year). Day-clustered errors.

| group | events | days | excess ATR | 95% CI | p |
|---|---|---|---|---|---|
| **all** | 108 | 108 | +0.017 | [-0.208, +0.243] | 0.8796 |
| high | 32 | 32 | -0.080 | [-0.540, +0.380] | 0.7262 |
| low | 38 | 38 | +0.091 | [-0.316, +0.497] | 0.6539 |
| mid | 38 | 38 | +0.025 | [-0.324, +0.375] | 0.8834 |
| long | 108 | 108 | +0.017 | [-0.208, +0.243] | 0.8796 |
| 1st half | 54 | 54 | +0.202 | [-0.105, +0.508] | 0.1921 |
| 2nd half | 54 | 54 | -0.167 | [-0.501, +0.166] | 0.3191 |
| NAS100@H1 | 108 | 108 | +0.017 | [-0.208, +0.243] | 0.8796 |

Reached 0.5 ATR: 67% of events vs 62% baseline (excess +0.042, 95% CI [-0.048, +0.132]).
FDR: p 0.8796, BH q 1.0000 over 47 tests (every formation ever tested, the untested at p = 1).
Detected on 108 bars of 62691; 108 events after the no-overlap rule.

## Mini-backtest

Not run: the event study shows no edge that passes FDR.

_Run time 7 s._
