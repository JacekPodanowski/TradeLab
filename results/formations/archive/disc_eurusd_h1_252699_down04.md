# disc_eurusd_h1_252699_down04 · REJECTED

A steady fall of 2.1 ATR over 12 bars, before a 2-ATR move down within 6 bars (EURUSD H1) (continuation). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: EURUSD × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: moves the other way: excess -0.06 R (q 0.091); the inverse disc_eurusd_h1_252699_down04_inverse: rejected

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 2335 | 1694 | -0.064 | [-0.104, -0.023] | 0.0091 |
| high | 706 | 540 | -0.058 | [-0.133, +0.016] | 0.1972 |
| low | 952 | 752 | -0.089 | [-0.151, -0.028] | 0.0172 |
| mid | 677 | 597 | -0.033 | [-0.108, +0.043] | 0.4807 |
| short | 2335 | 1694 | -0.064 | [-0.104, -0.023] | 0.0091 |
| 1st half | 1167 | 837 | -0.029 | [-0.086, +0.028] | 0.3966 |
| 2nd half | 1168 | 858 | -0.098 | [-0.154, -0.041] | 0.0045 |
| EURUSD@H1 | 2335 | 1694 | -0.064 | [-0.104, -0.023] | 0.0091 |

Target before stop: 18% of events vs 19% baseline (excess -0.010, 90% CI [-0.023, +0.003]).
FDR: p 0.0091, BH q 0.0908 over 301 tests (every formation ever tested, the untested at p = 1).
Detected on 7185 bars of 68978; 2335 events after the no-overlap rule.

## Mini-backtest

Not run for this claim: the market moves the other way. The inverse was tested as a trade: [disc_eurusd_h1_252699_down04_inverse](disc_eurusd_h1_252699_down04_inverse.md) (rejected).

_Run time 6 s._
