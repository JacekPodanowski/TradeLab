# london_fix_reversal · REJECTED

London 4 pm WM/R fix, reversal of the pre-fix move (flow). Claim: with the detected side, 0.5 ATR within 1h.
Tracks: EURUSD, GBPUSD, USDJPY, XAUUSD × M5. Tested 2026-10-01, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.02 ATR, 95% CI top +0.09 < 0.1

## Event study

Excess = the move to the horizon's close in the claimed direction, in ATR, minus the baseline's move (bars of the same track at the same local hour and ATR tercile of that hour in the year). Day-clustered errors.

| group | events | days | excess ATR | 95% CI | p |
|---|---|---|---|---|---|
| **all** | 5492 | 2375 | +0.025 | [-0.037, +0.087] | 0.4298 |
| high | 2275 | 1310 | -0.045 | [-0.133, +0.043] | 0.3181 |
| low | 1359 | 875 | +0.019 | [-0.113, +0.150] | 0.7795 |
| mid | 1858 | 1270 | +0.114 | [+0.024, +0.205] | 0.0130 |
| long | 2729 | 1776 | +0.025 | [-0.055, +0.105] | 0.5347 |
| short | 2763 | 1820 | +0.024 | [-0.052, +0.100] | 0.5302 |
| 1st half | 2746 | 1164 | +0.039 | [-0.048, +0.125] | 0.3814 |
| 2nd half | 2746 | 1211 | +0.011 | [-0.077, +0.099] | 0.8041 |
| EURUSD@M5 | 1441 | 1441 | +0.044 | [-0.047, +0.136] | 0.3436 |
| GBPUSD@M5 | 1430 | 1430 | +0.001 | [-0.091, +0.092] | 0.9906 |
| USDJPY@M5 | 1425 | 1425 | +0.076 | [-0.019, +0.171] | 0.1173 |
| XAUUSD@M5 | 1196 | 1196 | -0.030 | [-0.136, +0.076] | 0.5770 |

Reached 0.5 ATR: 78% of events vs 75% baseline (excess +0.028, 95% CI [+0.015, +0.041]).
FDR: p 0.4298, BH q 1.0000 over 47 tests (every formation ever tested, the untested at p = 1).
Detected on 5492 bars of 3043530; 5492 events after the no-overlap rule.

## Mini-backtest

Not run: the event study shows no edge that passes FDR.

_Run time 35 s._
