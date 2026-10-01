# usdjpy_gotobi_prefix_rise · REJECTED

USDJPY rises into the 9:55 Tokyo fix on gotobi days (flow). Claim: with the detected side, 1.0 ATR within 55m.
Tracks: USDJPY × M5. Tested 2026-10-01, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: edge +0.61 ATR (q 0.006) doesn't pay: -0.50R after costs

## Event study

Excess = the move to the horizon's close in the claimed direction, in ATR, minus the baseline's move (bars of the same track at the same local hour and ATR tercile of that hour in the year). Day-clustered errors.

| group | events | days | excess ATR | 95% CI | p |
|---|---|---|---|---|---|
| **all** | 713 | 713 | +0.606 | [+0.266, +0.945] | 0.0005 |
| high | 106 | 106 | +0.251 | [-0.450, +0.951] | 0.4794 |
| low | 425 | 425 | +0.626 | [+0.152, +1.100] | 0.0098 |
| mid | 182 | 182 | +0.766 | [+0.144, +1.388] | 0.0160 |
| long | 713 | 713 | +0.606 | [+0.266, +0.945] | 0.0005 |
| 1st half | 356 | 356 | +0.975 | [+0.477, +1.472] | 0.0001 |
| 2nd half | 357 | 357 | +0.238 | [-0.223, +0.699] | 0.3105 |
| USDJPY@M5 | 713 | 713 | +0.606 | [+0.266, +0.945] | 0.0005 |

Reached 1.0 ATR: 80% of events vs 74% baseline (excess +0.062, 95% CI [+0.033, +0.091]).
FDR: p 0.0005, BH q 0.0057 over 47 tests (every formation ever tested, the untested at p = 1).
Detected on 713 bars of 763782; 713 events after the no-overlap rule.

## Mini-backtest

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 713 trades, E -0.498R, 95% CI [-0.566, -0.431], PF 0.29, total -355.4R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| USDJPY@M5 | 713 | -355.4 | 0.29 | 0 | ok |

_Run time 101 s._
