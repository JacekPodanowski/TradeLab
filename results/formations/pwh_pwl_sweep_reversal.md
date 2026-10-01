# pwh_pwl_sweep_reversal · NEEDS_MORE_DATA

Previous-week high/low sweep and reversal (reversal). Claim: with the detected side, 1.5 ATR within 2d.
Tracks: EURUSD, GBPUSD, USDJPY, XAUUSD × M15, H1. Tested 2026-10-01, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** needs_more_data: inconclusive: excess +0.23 ATR, q 0.326

## Event study

Excess = the move to the horizon's close in the claimed direction, in ATR, minus the baseline's move (bars of the same track at the same local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only). Day-clustered errors.

| group | events | days | excess ATR | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 5257 | 1879 | +0.232 | [-0.011, +0.475] | 0.1161 |
| high | 2384 | 1137 | +0.181 | [-0.125, +0.487] | 0.3302 |
| low | 1326 | 756 | +0.378 | [-0.133, +0.889] | 0.2240 |
| mid | 1547 | 986 | +0.185 | [-0.199, +0.569] | 0.4272 |
| long | 2492 | 1149 | +0.133 | [-0.186, +0.452] | 0.4920 |
| short | 2765 | 1262 | +0.321 | [-0.019, +0.661] | 0.1200 |
| 1st half | 2628 | 935 | +0.188 | [-0.158, +0.534] | 0.3714 |
| 2nd half | 2629 | 944 | +0.276 | [-0.066, +0.617] | 0.1838 |
| EURUSD@H1 | 619 | 615 | +0.512 | [+0.224, +0.800] | 0.0035 |
| EURUSD@M15 | 707 | 702 | +1.000 | [+0.441, +1.560] | 0.0034 |
| GBPUSD@H1 | 612 | 610 | -0.065 | [-0.365, +0.236] | 0.7240 |
| GBPUSD@M15 | 719 | 716 | +0.281 | [-0.327, +0.889] | 0.4468 |
| USDJPY@H1 | 607 | 602 | +0.159 | [-0.163, +0.482] | 0.4156 |
| USDJPY@M15 | 690 | 685 | +0.030 | [-0.570, +0.631] | 0.9336 |
| XAUUSD@H1 | 608 | 605 | -0.045 | [-0.343, +0.254] | 0.8052 |
| XAUUSD@M15 | 695 | 690 | -0.084 | [-0.650, +0.483] | 0.8078 |

Reached 1.5 ATR: 75% of events vs 74% baseline (excess +0.007, 90% CI [-0.005, +0.019]).
FDR: p 0.1161, BH q 0.3261 over 73 tests (every formation ever tested, the untested at p = 1).
Detected on 17359 bars of 1268689; 5257 events after the no-overlap rule.

## Mini-backtest

Not run: the event study shows no edge that passes FDR.

_Run time 30 s._
