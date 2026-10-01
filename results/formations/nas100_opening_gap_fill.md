# nas100_opening_gap_fill · NEEDS_MORE_DATA

NAS100 small opening gap fills during the session (reversal). Claim: with the detected side, 2.0 ATR within 6h, in 60% of cases.
Tracks: NAS100 × M5. Tested 2026-10-01, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** needs_more_data: inconclusive: excess -0.26 ATR, q 0.714

## Event study

Excess = the move to the horizon's close in the claimed direction, in ATR, minus the baseline's move (bars of the same track at the same local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only). Day-clustered errors.

| group | events | days | excess ATR | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 1276 | 1276 | -0.262 | [-0.721, +0.198] | 0.3481 |
| high | 389 | 389 | -0.549 | [-1.253, +0.155] | 0.1992 |
| low | 344 | 344 | -0.958 | [-1.856, -0.060] | 0.0794 |
| mid | 543 | 543 | +0.385 | [-0.382, +1.152] | 0.4085 |
| long | 537 | 537 | -0.511 | [-1.146, +0.124] | 0.1852 |
| short | 739 | 739 | -0.081 | [-0.727, +0.565] | 0.8369 |
| 1st half | 638 | 638 | -0.126 | [-0.796, +0.545] | 0.7572 |
| 2nd half | 638 | 638 | -0.398 | [-1.027, +0.232] | 0.2982 |
| NAS100@M5 | 1276 | 1276 | -0.262 | [-0.721, +0.198] | 0.3481 |

Reached 2.0 ATR: 79% of events vs 80% baseline (excess -0.004, 90% CI [-0.023, +0.015]); claimed 60%.
FDR: p 0.3481, BH q 0.7138 over 66 tests (every formation ever tested, the untested at p = 1).
Detected on 1276 bars of 744823; 1276 events after the no-overlap rule.

## Mini-backtest

Not run: the event study shows no edge that passes FDR.

_Run time 9 s._
