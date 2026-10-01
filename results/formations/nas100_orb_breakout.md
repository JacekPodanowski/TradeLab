# nas100_orb_breakout · NEEDS_MORE_DATA

NY opening-range breakout (5/15/30 min) (breakout). Claim: with the detected side, 1.0 ATR within 5h, in 55% of cases.
Tracks: NAS100 × M5. Tested 2026-10-01, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** needs_more_data: inconclusive: excess +0.44 ATR, q 0.104

## Event study

Excess = the move to the horizon's close in the claimed direction, in ATR, minus the baseline's move (bars of the same track at the same local hour and ATR tercile of that hour in the year). Day-clustered errors.

| group | events | days | excess ATR | 95% CI | p |
|---|---|---|---|---|---|
| **all** | 2565 | 2565 | +0.438 | [+0.093, +0.782] | 0.0127 |
| high | 832 | 832 | +0.292 | [-0.222, +0.806] | 0.2653 |
| low | 685 | 685 | +0.280 | [-0.467, +1.027] | 0.4622 |
| mid | 1048 | 1048 | +0.657 | [+0.103, +1.211] | 0.0200 |
| long | 1350 | 1350 | +0.364 | [-0.095, +0.822] | 0.1198 |
| short | 1215 | 1215 | +0.520 | [+0.001, +1.039] | 0.0494 |
| 1st half | 1282 | 1282 | +0.745 | [+0.237, +1.253] | 0.0040 |
| 2nd half | 1283 | 1283 | +0.131 | [-0.334, +0.596] | 0.5809 |
| NAS100@M5 | 2565 | 2565 | +0.438 | [+0.093, +0.782] | 0.0127 |

Reached 1.0 ATR: 90% of events vs 89% baseline (excess +0.013, 95% CI [+0.001, +0.024]); claimed 55%.
FDR: p 0.0127, BH q 0.1043 over 47 tests (every formation ever tested, the untested at p = 1).
Detected on 2565 bars of 744823; 2565 events after the no-overlap rule.

## Mini-backtest

Not run: the event study shows no edge that passes FDR.

_Run time 2 s._
