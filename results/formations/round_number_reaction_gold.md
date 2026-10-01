# round_number_reaction_gold · REJECTED

Round-number ($50) rejection in gold (reversal). Claim: with the detected side, 0.5 ATR within 2h.
Tracks: XAUUSD × M15, H1. Tested 2026-10-01, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.00 ATR, 95% CI top +0.06 < 0.1

## Event study

Excess = the move to the horizon's close in the claimed direction, in ATR, minus the baseline's move (bars of the same track at the same local hour and ATR tercile of that hour in the year). Day-clustered errors.

| group | events | days | excess ATR | 95% CI | p |
|---|---|---|---|---|---|
| **all** | 3049 | 939 | +0.004 | [-0.057, +0.065] | 0.9045 |
| high | 1535 | 536 | +0.039 | [-0.034, +0.112] | 0.2912 |
| low | 583 | 267 | -0.094 | [-0.254, +0.066] | 0.2482 |
| mid | 931 | 440 | +0.007 | [-0.114, +0.128] | 0.9114 |
| long | 1557 | 729 | +0.037 | [-0.057, +0.130] | 0.4440 |
| short | 1492 | 709 | -0.031 | [-0.131, +0.069] | 0.5482 |
| 1st half | 1524 | 533 | +0.015 | [-0.072, +0.102] | 0.7402 |
| 2nd half | 1525 | 406 | -0.007 | [-0.094, +0.079] | 0.8699 |
| XAUUSD@H1 | 1159 | 715 | +0.042 | [-0.016, +0.099] | 0.1589 |
| XAUUSD@M15 | 1890 | 865 | -0.019 | [-0.102, +0.063] | 0.6426 |

Reached 0.5 ATR: 65% of events vs 64% baseline (excess +0.004, 95% CI [-0.013, +0.020]).
FDR: p 0.9045, BH q 1.0000 over 47 tests (every formation ever tested, the untested at p = 1).
Detected on 3604 bars of 313505; 3049 events after the no-overlap rule.

## Mini-backtest

Not run: the event study shows no edge that passes FDR.

_Run time 1 s._
