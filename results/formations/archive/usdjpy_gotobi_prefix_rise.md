# usdjpy_gotobi_prefix_rise · REJECTED

USDJPY rises into the 9:55 Tokyo fix on gotobi days (flow). Claim: with the detected side, 1.0 ATR within 55m.
Tracks: USDJPY × M5. Tested 2026-10-01, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: edge +0.60 ATR (q 0.005) doesn't pay: -0.50R after costs

## Event study

Excess = the move to the horizon's close in the claimed direction, in ATR, minus the baseline's move (bars of the same track at the same local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only). Day-clustered errors.

| group | events | days | excess ATR | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 713 | 713 | +0.599 | [+0.315, +0.884] | 0.0006 |
| high | 107 | 107 | +0.373 | [-0.159, +0.905] | 0.2474 |
| low | 450 | 450 | +0.764 | [+0.375, +1.153] | 0.0013 |
| mid | 156 | 156 | +0.279 | [-0.274, +0.832] | 0.4050 |
| long | 713 | 713 | +0.599 | [+0.315, +0.884] | 0.0006 |
| 1st half | 356 | 356 | +0.965 | [+0.548, +1.382] | 0.0002 |
| 2nd half | 357 | 357 | +0.235 | [-0.152, +0.621] | 0.3172 |
| USDJPY@M5 | 713 | 713 | +0.599 | [+0.315, +0.884] | 0.0006 |

Reached 1.0 ATR: 80% of events vs 74% baseline (excess +0.062, 90% CI [+0.038, +0.086]).
FDR: p 0.0006, BH q 0.0054 over 78 tests (every formation ever tested, the untested at p = 1).
Detected on 713 bars of 763782; 713 events after the no-overlap rule.

## Mini-backtest

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 713 trades, E -0.498R, 90% CI [-0.555, -0.442], PF 0.29, total -355.4R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| USDJPY@M5 | 713 | -355.4 | 0.29 | 0 | ok |

_Run time 83 s._
