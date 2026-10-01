# nas100_opex_pin · REJECTED

NAS100 on monthly option-expiry Friday, drift back toward the open (reversal). Claim: with the detected side, 1.0 ATR within 3h.
Tracks: NAS100 × M5, M15. Tested 2026-10-01, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.99 ATR, 95% CI top -0.32 < 0.1

## Event study

Excess = the move to the horizon's close in the claimed direction, in ATR, minus the baseline's move (bars of the same track at the same local hour and ATR tercile of that hour in the year). Day-clustered errors.

| group | events | days | excess ATR | 95% CI | p |
|---|---|---|---|---|---|
| **all** | 143 | 77 | -0.987 | [-1.653, -0.321] | 0.0042 |
| high | 53 | 33 | -0.821 | [-2.017, +0.375] | 0.1715 |
| low | 17 | 12 | -0.241 | [-1.549, +1.067] | 0.6927 |
| mid | 73 | 44 | -1.281 | [-2.095, -0.467] | 0.0028 |
| long | 94 | 50 | -1.404 | [-2.285, -0.522] | 0.0024 |
| short | 49 | 27 | -0.188 | [-1.135, +0.759] | 0.6866 |
| 1st half | 71 | 39 | -0.637 | [-1.620, +0.346] | 0.1973 |
| 2nd half | 72 | 38 | -1.332 | [-2.261, -0.403] | 0.0062 |
| NAS100@M15 | 66 | 66 | -0.870 | [-1.509, -0.231] | 0.0084 |
| NAS100@M5 | 77 | 77 | -1.088 | [-1.798, -0.377] | 0.0032 |

Reached 1.0 ATR: 66% of events vs 74% baseline (excess -0.082, 95% CI [-0.191, +0.027]).
FDR: p 0.0042, BH q 0.0657 over 47 tests (every formation ever tested, the untested at p = 1).
Detected on 143 bars of 993471; 143 events after the no-overlap rule.

## Mini-backtest

Not run: the event study shows no edge that passes FDR.

_Run time 10 s._
