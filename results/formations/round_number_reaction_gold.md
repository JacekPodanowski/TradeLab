# round_number_reaction_gold · REJECTED

Round-number ($50) rejection in gold (reversal). Claim: with the detected side, 0.5 ATR within 2h.
Tracks: XAUUSD × M15, H1. Tested 2026-10-01, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.01 ATR, 90% CI top +0.06 < 0.1

## Event study

Excess = the move to the horizon's close in the claimed direction, in ATR, minus the baseline's move (bars of the same track at the same local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only). Day-clustered errors.

| group | events | days | excess ATR | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 3043 | 939 | +0.005 | [-0.046, +0.057] | 0.8676 |
| high | 1580 | 548 | +0.003 | [-0.056, +0.063] | 0.9229 |
| low | 614 | 290 | -0.118 | [-0.249, +0.014] | 0.1415 |
| mid | 849 | 417 | +0.097 | [-0.010, +0.205] | 0.1361 |
| long | 1554 | 730 | +0.062 | [-0.017, +0.141] | 0.1936 |
| short | 1489 | 709 | -0.054 | [-0.139, +0.030] | 0.2914 |
| 1st half | 1521 | 533 | +0.015 | [-0.058, +0.089] | 0.7359 |
| 2nd half | 1522 | 406 | -0.005 | [-0.077, +0.068] | 0.9166 |
| XAUUSD@H1 | 1153 | 712 | +0.044 | [-0.005, +0.093] | 0.1359 |
| XAUUSD@M15 | 1890 | 865 | -0.018 | [-0.088, +0.051] | 0.6605 |

Reached 0.5 ATR: 65% of events vs 64% baseline (excess +0.005, 90% CI [-0.009, +0.019]).
FDR: p 0.8676, BH q 0.9562 over 74 tests (every formation ever tested, the untested at p = 1).
Detected on 3597 bars of 313505; 3043 events after the no-overlap rule.

## Mini-backtest

Not run: the event study shows no edge that passes FDR.

_Run time 1 s._
