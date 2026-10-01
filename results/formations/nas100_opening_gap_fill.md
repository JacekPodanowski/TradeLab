# nas100_opening_gap_fill · NEEDS_MORE_DATA

NAS100 small opening gap fills during the session (reversal). Claim: with the detected side, 2.0 ATR within 6h, in 60% of cases.
Tracks: NAS100 × M5. Tested 2026-10-01, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** needs_more_data: inconclusive: excess -0.27 ATR, q 1.000

## Event study

Excess = the move to the horizon's close in the claimed direction, in ATR, minus the baseline's move (bars of the same track at the same local hour and ATR tercile of that hour in the year). Day-clustered errors.

| group | events | days | excess ATR | 95% CI | p |
|---|---|---|---|---|---|
| **all** | 1276 | 1276 | -0.268 | [-0.816, +0.280] | 0.3372 |
| high | 370 | 370 | -0.603 | [-1.450, +0.244] | 0.1623 |
| low | 363 | 363 | -0.871 | [-1.988, +0.246] | 0.1262 |
| mid | 543 | 543 | +0.363 | [-0.514, +1.240] | 0.4161 |
| long | 537 | 537 | -0.538 | [-1.295, +0.218] | 0.1626 |
| short | 739 | 739 | -0.071 | [-0.842, +0.699] | 0.8558 |
| 1st half | 638 | 638 | -0.133 | [-0.933, +0.667] | 0.7439 |
| 2nd half | 638 | 638 | -0.403 | [-1.153, +0.348] | 0.2923 |
| NAS100@M5 | 1276 | 1276 | -0.268 | [-0.816, +0.280] | 0.3372 |

Reached 2.0 ATR: 79% of events vs 80% baseline (excess -0.005, 95% CI [-0.027, +0.017]); claimed 60%.
FDR: p 0.3372, BH q 1.0000 over 47 tests (every formation ever tested, the untested at p = 1).
Detected on 1276 bars of 744823; 1276 events after the no-overlap rule.

## Mini-backtest

Not run: the event study shows no edge that passes FDR.

_Run time 9 s._
