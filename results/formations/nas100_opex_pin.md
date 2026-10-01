# nas100_opex_pin · REJECTED

NAS100 on monthly option-expiry Friday, drift back toward the open (reversal). Claim: with the detected side, 1.0 ATR within 3h.
Tracks: NAS100 × M5, M15. Tested 2026-10-01, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: moves the other way: excess -0.95 ATR (q 0.043); the inverse nas100_opex_pin_inverse: needs_more_data

## Event study

Excess = the move to the horizon's close in the claimed direction, in ATR, minus the baseline's move (bars of the same track at the same local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only). Day-clustered errors.

| group | events | days | excess ATR | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 143 | 77 | -0.954 | [-1.506, -0.403] | 0.0052 |
| high | 56 | 33 | -0.164 | [-1.026, +0.697] | 0.7489 |
| low | 22 | 13 | -1.337 | [-2.490, -0.184] | 0.0610 |
| mid | 65 | 37 | -1.505 | [-2.349, -0.661] | 0.0047 |
| long | 94 | 50 | -1.349 | [-2.082, -0.617] | 0.0033 |
| short | 49 | 27 | -0.197 | [-0.969, +0.576] | 0.6675 |
| 1st half | 71 | 39 | -0.602 | [-1.415, +0.211] | 0.2196 |
| 2nd half | 72 | 38 | -1.302 | [-2.065, -0.538] | 0.0067 |
| NAS100@M15 | 66 | 66 | -0.855 | [-1.383, -0.327] | 0.0088 |
| NAS100@M5 | 77 | 77 | -1.039 | [-1.628, -0.451] | 0.0044 |

Reached 1.0 ATR: 66% of events vs 74% baseline (excess -0.081, 90% CI [-0.172, +0.009]).
FDR: p 0.0052, BH q 0.0432 over 67 tests (every formation ever tested, the untested at p = 1).
Detected on 143 bars of 993471; 143 events after the no-overlap rule.

## Mini-backtest

Not run for this claim: the market moves the other way. The inverse was tested as a trade: [nas100_opex_pin_inverse](nas100_opex_pin_inverse.md) (needs_more_data).

_Run time 142 s._
