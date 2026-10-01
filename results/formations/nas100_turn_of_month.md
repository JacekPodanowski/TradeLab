# nas100_turn_of_month · NEEDS_MORE_DATA

NAS100 turn of the month (last trading day to the third of the next month) (timing). Claim: with the detected side, 0.5 ATR within 4d.
Tracks: NAS100 × H1. Tested 2026-10-01, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** needs_more_data: inconclusive: excess +0.02 ATR, q 0.960

## Event study

Excess = the move to the horizon's close in the claimed direction, in ATR, minus the baseline's move (bars of the same track at the same local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only). Day-clustered errors.

| group | events | days | excess ATR | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 108 | 108 | +0.019 | [-0.169, +0.207] | 0.8663 |
| high | 42 | 42 | -0.117 | [-0.501, +0.267] | 0.6112 |
| low | 44 | 44 | +0.117 | [-0.106, +0.341] | 0.3832 |
| mid | 22 | 22 | +0.083 | [-0.308, +0.473] | 0.7193 |
| long | 108 | 108 | +0.019 | [-0.169, +0.207] | 0.8663 |
| 1st half | 54 | 54 | +0.203 | [-0.054, +0.459] | 0.1916 |
| 2nd half | 54 | 54 | -0.164 | [-0.440, +0.111] | 0.3226 |
| NAS100@H1 | 108 | 108 | +0.019 | [-0.169, +0.207] | 0.8663 |

Reached 0.5 ATR: 67% of events vs 62% baseline (excess +0.044, 90% CI [-0.032, +0.119]).
FDR: p 0.8663, BH q 0.9602 over 69 tests (every formation ever tested, the untested at p = 1).
Detected on 108 bars of 62691; 108 events after the no-overlap rule.

## Mini-backtest

Not run: the event study shows no edge that passes FDR.

_Run time 7 s._
