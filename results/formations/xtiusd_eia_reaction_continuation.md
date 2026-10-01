# xtiusd_eia_reaction_continuation · NEEDS_MORE_DATA

WTI after the Wednesday EIA inventory report, first reaction continues (timing). Claim: with the detected side, 0.5 ATR within 2h.
Tracks: XTIUSD × M15. Tested 2026-10-01, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** needs_more_data: inconclusive: excess +0.06 ATR, q 0.845

## Event study

Excess = the move to the horizon's close in the claimed direction, in ATR, minus the baseline's move (bars of the same track at the same local hour and ATR tercile of that hour in the year). Day-clustered errors.

| group | events | days | excess ATR | 95% CI | p |
|---|---|---|---|---|---|
| **all** | 373 | 373 | +0.062 | [-0.188, +0.313] | 0.6247 |
| high | 149 | 149 | +0.220 | [-0.181, +0.621] | 0.2804 |
| low | 99 | 99 | -0.494 | [-0.993, +0.005] | 0.0521 |
| mid | 125 | 125 | +0.315 | [-0.103, +0.734] | 0.1382 |
| long | 199 | 199 | +0.014 | [-0.324, +0.353] | 0.9328 |
| short | 174 | 174 | +0.117 | [-0.259, +0.494] | 0.5395 |
| 1st half | 186 | 186 | +0.075 | [-0.299, +0.450] | 0.6917 |
| 2nd half | 187 | 187 | +0.050 | [-0.288, +0.387] | 0.7723 |
| XTIUSD@M15 | 373 | 373 | +0.062 | [-0.188, +0.313] | 0.6247 |

Reached 0.5 ATR: 83% of events vs 82% baseline (excess +0.010, 95% CI [-0.028, +0.049]).
FDR: p 0.6247, BH q 0.8449 over 47 tests (every formation ever tested, the untested at p = 1).
Detected on 373 bars of 204595; 373 events after the no-overlap rule.

## Mini-backtest

Not run: the event study shows no edge that passes FDR.

_Run time 5 s._
