# wide_range_bar_followthrough · REJECTED

Wide-range bar follow-through (continuation). Claim: with the detected side, 0.5 ATR within 1h.
Tracks: XAUUSD, NAS100, GBPUSD, BTCUSD × M15. Tested 2026-10-01, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.02 ATR, 95% CI top +0.04 < 0.1

## Event study

Excess = the move to the horizon's close in the claimed direction, in ATR, minus the baseline's move (bars of the same track at the same local hour and ATR tercile of that hour in the year). Day-clustered errors.

| group | events | days | excess ATR | 95% CI | p |
|---|---|---|---|---|---|
| **all** | 35695 | 2602 | +0.023 | [+0.002, +0.044] | 0.0303 |
| high | 13526 | 2331 | +0.003 | [-0.028, +0.034] | 0.8392 |
| low | 9894 | 2103 | +0.042 | [-0.002, +0.087] | 0.0634 |
| mid | 12275 | 2437 | +0.029 | [-0.007, +0.065] | 0.1096 |
| long | 17722 | 2600 | +0.005 | [-0.029, +0.038] | 0.7855 |
| short | 17973 | 2598 | +0.041 | [+0.007, +0.075] | 0.0186 |
| 1st half | 17847 | 1328 | +0.022 | [-0.007, +0.051] | 0.1322 |
| 2nd half | 17848 | 1275 | +0.024 | [-0.006, +0.054] | 0.1194 |
| BTCUSD@M15 | 7769 | 2248 | +0.078 | [+0.035, +0.120] | 0.0004 |
| GBPUSD@M15 | 9397 | 2578 | -0.027 | [-0.064, +0.010] | 0.1519 |
| NAS100@M15 | 9697 | 2572 | +0.054 | [+0.013, +0.095] | 0.0097 |
| XAUUSD@M15 | 8832 | 2548 | -0.006 | [-0.043, +0.032] | 0.7616 |

Reached 0.5 ATR: 75% of events vs 71% baseline (excess +0.043, 95% CI [+0.038, +0.047]).
FDR: p 0.0303, BH q 0.1186 over 47 tests (every formation ever tested, the untested at p = 1).
Detected on 44897 bars of 991859; 35695 events after the no-overlap rule.

## Mini-backtest

Not run: the event study shows no edge that passes FDR.

_Run time 8 s._
