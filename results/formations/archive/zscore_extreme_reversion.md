# zscore_extreme_reversion · REJECTED

M1 Z-Score Extreme Reversion (reversal). Claim: against the detected side, 0.8 ATR within 30 bars.
Tracks: XAUUSD × M1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: moves the other way: excess -0.03 R (q 0.000); the inverse zscore_extreme_reversion_inverse: rejected

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 0.8 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 107210 | 2594 | -0.028 | [-0.032, -0.023] | 0.0000 |
| high | 34677 | 2446 | -0.038 | [-0.046, -0.029] | 0.0000 |
| low | 39777 | 2328 | -0.014 | [-0.022, -0.006] | 0.0046 |
| mid | 32756 | 2511 | -0.034 | [-0.043, -0.025] | 0.0000 |
| long | 53413 | 2591 | -0.024 | [-0.031, -0.018] | 0.0000 |
| short | 53797 | 2589 | -0.031 | [-0.038, -0.025] | 0.0000 |
| 1st half | 53605 | 1296 | -0.033 | [-0.040, -0.026] | 0.0000 |
| 2nd half | 53605 | 1299 | -0.023 | [-0.029, -0.016] | 0.0000 |
| XAUUSD@M1 | 107210 | 2594 | -0.028 | [-0.032, -0.023] | 0.0000 |

Target before stop: 53% of events vs 55% baseline (excess -0.015, 90% CI [-0.018, -0.012]).
FDR: p 0.0000, BH q 0.0000 over 496 tests (every formation ever tested, the untested at p = 1).
Detected on 405421 bars of 3904736; 107210 events after the no-overlap rule.

## Mini-backtest

Not run for this claim: the market moves the other way. The inverse was tested as a trade: [zscore_extreme_reversion_inverse](zscore_extreme_reversion_inverse.md) (rejected).

_Run time 246 s._
