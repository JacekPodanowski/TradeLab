# xtiusd_eia_reaction_continuation · NEEDS_MORE_DATA

WTI after the Wednesday EIA inventory report, first reaction continues (timing). Claim: with the detected side, 0.5 ATR within 2h.
Tracks: XTIUSD × M15. Tested 2026-10-01, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** needs_more_data: inconclusive: excess +0.06 ATR, q 0.860

## Event study

Excess = the move to the horizon's close in the claimed direction, in ATR, minus the baseline's move (bars of the same track at the same local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only). Day-clustered errors.

| group | events | days | excess ATR | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 372 | 372 | +0.065 | [-0.146, +0.275] | 0.6129 |
| high | 142 | 142 | +0.121 | [-0.210, +0.453] | 0.5450 |
| low | 98 | 98 | -0.224 | [-0.673, +0.226] | 0.4104 |
| mid | 132 | 132 | +0.217 | [-0.123, +0.558] | 0.2923 |
| long | 198 | 198 | +0.020 | [-0.263, +0.303] | 0.9066 |
| short | 174 | 174 | +0.115 | [-0.200, +0.431] | 0.5473 |
| 1st half | 186 | 186 | +0.083 | [-0.231, +0.397] | 0.6621 |
| 2nd half | 186 | 186 | +0.046 | [-0.236, +0.327] | 0.7880 |
| XTIUSD@M15 | 372 | 372 | +0.065 | [-0.146, +0.275] | 0.6129 |

Reached 0.5 ATR: 82% of events vs 81% baseline (excess +0.011, 90% CI [-0.021, +0.043]).
FDR: p 0.6129, BH q 0.8599 over 82 tests (every formation ever tested, the untested at p = 1).
Detected on 372 bars of 204595; 372 events after the no-overlap rule.

## Mini-backtest

Not run: the event study shows no edge that passes FDR.

_Run time 6 s._
