# nas100_down_week_long · NEEDS_MORE_DATA

NAS100 long after a down week (reversal). Claim: with the detected side, 0.5 ATR within 5d.
Tracks: NAS100 × M30. Tested 2026-10-05, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** needs_more_data: inconclusive: excess +0.20 ATR, q 0.108

## Event study

Excess = the move to the horizon's close in the claimed direction, in ATR, minus the baseline's move (bars of the same track at the same local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only). Day-clustered errors.

| group | events | days | excess ATR | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 209 | 209 | +0.198 | [+0.054, +0.341] | 0.0236 |
| high | 102 | 102 | +0.220 | [+0.014, +0.426] | 0.0791 |
| low | 61 | 61 | +0.284 | [+0.011, +0.558] | 0.0875 |
| mid | 46 | 46 | +0.033 | [-0.273, +0.339] | 0.8554 |
| long | 209 | 209 | +0.198 | [+0.054, +0.341] | 0.0236 |
| 1st half | 104 | 104 | +0.195 | [-0.030, +0.420] | 0.1531 |
| 2nd half | 105 | 105 | +0.201 | [+0.019, +0.382] | 0.0696 |
| NAS100@M30 | 209 | 209 | +0.198 | [+0.054, +0.341] | 0.0236 |

Reached 0.5 ATR: 72% of events vs 69% baseline (excess +0.033, 90% CI [-0.018, +0.085]).
FDR: p 0.0236, BH q 0.1076 over 91 tests (every formation ever tested, the untested at p = 1).
Detected on 209 bars of 125092; 209 events after the no-overlap rule.

## Mini-backtest

Not run: the event study shows no edge that passes FDR.

_Run time 9 s._
