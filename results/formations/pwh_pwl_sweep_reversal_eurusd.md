# pwh_pwl_sweep_reversal_eurusd · REJECTED

Previous-week high/low sweep and reversal, EURUSD only (reversal). Claim: with the detected side, 1.5 ATR within 2d.
Tracks: EURUSD × H1. Tested 2026-10-06, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: edge +0.51 ATR (q 0.037) doesn't pay: -0.04R after costs

## Event study

Excess = the move to the horizon's close in the claimed direction, in ATR, minus the baseline's move (bars of the same track at the same local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only). Day-clustered errors.

| group | events | days | excess ATR | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 619 | 615 | +0.512 | [+0.224, +0.800] | 0.0035 |
| high | 230 | 228 | +0.032 | [-0.407, +0.472] | 0.9039 |
| low | 180 | 180 | +0.904 | [+0.304, +1.504] | 0.0136 |
| mid | 209 | 209 | +0.704 | [+0.222, +1.185] | 0.0167 |
| long | 330 | 330 | +0.518 | [+0.144, +0.891] | 0.0229 |
| short | 289 | 289 | +0.506 | [+0.056, +0.956] | 0.0644 |
| 1st half | 309 | 306 | +0.442 | [+0.054, +0.830] | 0.0611 |
| 2nd half | 310 | 309 | +0.582 | [+0.155, +1.010] | 0.0251 |
| EURUSD@H1 | 619 | 615 | +0.512 | [+0.224, +0.800] | 0.0035 |

Reached 1.5 ATR: 71% of events vs 67% baseline (excess +0.043, 90% CI [+0.014, +0.073]).
FDR: p 0.0035, BH q 0.0369 over 95 tests (every formation ever tested, the untested at p = 1).
Detected on 1449 bars of 63688; 619 events after the no-overlap rule.

## Mini-backtest

The claim as a trade (1-ATR stop, target 1.5 ATR, closed at the horizon), after costs: 1201 trades, E -0.036R, 90% CI [-0.095, +0.023], PF 0.94, total -43.4R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| EURUSD@H1 | 1201 | -43.4 | 0.94 | 0 | ok |

_Run time 455 s._
