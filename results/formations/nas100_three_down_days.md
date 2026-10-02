# nas100_three_down_days · NEEDS_MORE_DATA

NAS100 after three down days, one of them a strong one (reversal). Claim: with the detected side, 0.5 ATR within 5d.
Tracks: NAS100 × M30. Tested 2026-10-02, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** needs_more_data: inconclusive: excess -0.07 ATR, q 0.852

## Event study

Excess = the move to the horizon's close in the claimed direction, in ATR, minus the baseline's move (bars of the same track at the same local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only). Day-clustered errors.

| group | events | days | excess ATR | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 112 | 112 | -0.075 | [-0.278, +0.128] | 0.5404 |
| high | 39 | 39 | -0.034 | [-0.389, +0.321] | 0.8725 |
| low | 50 | 50 | +0.115 | [-0.192, +0.422] | 0.5314 |
| mid | 23 | 23 | -0.558 | [-0.978, -0.139] | 0.0321 |
| long | 112 | 112 | -0.075 | [-0.278, +0.128] | 0.5404 |
| 1st half | 56 | 56 | -0.079 | [-0.390, +0.231] | 0.6702 |
| 2nd half | 56 | 56 | -0.071 | [-0.339, +0.198] | 0.6621 |
| NAS100@M30 | 112 | 112 | -0.075 | [-0.278, +0.128] | 0.5404 |

Reached 0.5 ATR: 71% of events vs 69% baseline (excess +0.021, 90% CI [-0.050, +0.093]).
FDR: p 0.5404, BH q 0.8518 over 88 tests (every formation ever tested, the untested at p = 1).
Detected on 198 bars of 125092; 112 events after the no-overlap rule.

## Mini-backtest

Not run: the event study shows no edge that passes FDR.

_Run time 9 s._
