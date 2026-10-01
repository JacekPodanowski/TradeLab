# london_fix_reversal · REJECTED

London 4 pm WM/R fix, reversal of the pre-fix move (flow). Claim: with the detected side, 0.5 ATR within 1h.
Tracks: EURUSD, GBPUSD, USDJPY, XAUUSD × M5. Tested 2026-10-01, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.03 ATR, 90% CI top +0.08 < 0.1

## Event study

Excess = the move to the horizon's close in the claimed direction, in ATR, minus the baseline's move (bars of the same track at the same local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only). Day-clustered errors.

| group | events | days | excess ATR | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 5492 | 2375 | +0.025 | [-0.026, +0.077] | 0.4187 |
| high | 2310 | 1348 | -0.016 | [-0.091, +0.058] | 0.7181 |
| low | 1495 | 933 | +0.055 | [-0.046, +0.155] | 0.3728 |
| mid | 1687 | 1158 | +0.057 | [-0.021, +0.134] | 0.2261 |
| long | 2729 | 1776 | +0.023 | [-0.044, +0.090] | 0.5683 |
| short | 2763 | 1820 | +0.028 | [-0.036, +0.091] | 0.4771 |
| 1st half | 2746 | 1164 | +0.039 | [-0.034, +0.111] | 0.3798 |
| 2nd half | 2746 | 1211 | +0.012 | [-0.062, +0.086] | 0.7853 |
| EURUSD@M5 | 1441 | 1441 | +0.045 | [-0.032, +0.121] | 0.3403 |
| GBPUSD@M5 | 1430 | 1430 | +0.000 | [-0.076, +0.077] | 0.9933 |
| USDJPY@M5 | 1425 | 1425 | +0.075 | [-0.005, +0.154] | 0.1218 |
| XAUUSD@M5 | 1196 | 1196 | -0.027 | [-0.116, +0.063] | 0.6242 |

Reached 0.5 ATR: 78% of events vs 75% baseline (excess +0.028, 90% CI [+0.018, +0.039]).
FDR: p 0.4187, BH q 0.7964 over 63 tests (every formation ever tested, the untested at p = 1).
Detected on 5492 bars of 3043530; 5492 events after the no-overlap rule.

## Mini-backtest

Not run: the event study shows no edge that passes FDR.

_Run time 35 s._
