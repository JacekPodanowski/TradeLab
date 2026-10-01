# pwh_pwl_sweep_reversal · NEEDS_MORE_DATA

Previous-week high/low sweep and reversal (reversal). Claim: with the detected side, 1.5 ATR within 2d.
Tracks: EURUSD, GBPUSD, USDJPY, XAUUSD × M15, H1. Tested 2026-10-01, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** needs_more_data: inconclusive: excess +0.25 ATR, q 0.320

## Event study

Excess = the move to the horizon's close in the claimed direction, in ATR, minus the baseline's move (bars of the same track at the same local hour and ATR tercile of that hour in the year). Day-clustered errors.

| group | events | days | excess ATR | 95% CI | p |
|---|---|---|---|---|---|
| **all** | 5258 | 1879 | +0.246 | [-0.043, +0.534] | 0.0953 |
| high | 2376 | 1113 | +0.515 | [+0.145, +0.885] | 0.0063 |
| low | 1213 | 699 | -0.183 | [-0.847, +0.481] | 0.5882 |
| mid | 1669 | 1004 | +0.173 | [-0.249, +0.596] | 0.4204 |
| long | 2493 | 1149 | +0.165 | [-0.216, +0.545] | 0.3960 |
| short | 2765 | 1262 | +0.319 | [-0.085, +0.722] | 0.1215 |
| 1st half | 2629 | 935 | +0.202 | [-0.209, +0.614] | 0.3351 |
| 2nd half | 2629 | 944 | +0.289 | [-0.117, +0.695] | 0.1628 |
| EURUSD@H1 | 619 | 615 | +0.493 | [+0.152, +0.835] | 0.0047 |
| EURUSD@M15 | 707 | 702 | +0.974 | [+0.306, +1.642] | 0.0043 |
| GBPUSD@H1 | 612 | 610 | -0.081 | [-0.438, +0.275] | 0.6548 |
| GBPUSD@M15 | 719 | 716 | +0.262 | [-0.458, +0.982] | 0.4750 |
| USDJPY@H1 | 607 | 602 | +0.172 | [-0.212, +0.555] | 0.3793 |
| USDJPY@M15 | 690 | 685 | +0.161 | [-0.554, +0.877] | 0.6583 |
| XAUUSD@H1 | 609 | 606 | +0.001 | [-0.355, +0.356] | 0.9970 |
| XAUUSD@M15 | 695 | 690 | -0.082 | [-0.756, +0.592] | 0.8105 |

Reached 1.5 ATR: 75% of events vs 75% baseline (excess +0.005, 95% CI [-0.009, +0.020]).
FDR: p 0.0953, BH q 0.3199 over 47 tests (every formation ever tested, the untested at p = 1).
Detected on 17360 bars of 1268689; 5258 events after the no-overlap rule.

## Mini-backtest

Not run: the event study shows no edge that passes FDR.

_Run time 35 s._
