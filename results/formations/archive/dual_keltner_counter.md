# dual_keltner_counter · REJECTED

Dual Keltner channels two-step counter-trend (reversal). Claim: with the detected side, 1.0 ATR within 10 bars.
Tracks: XAUUSD, NAS100, EURUSD × M15, H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: moves the other way: excess -0.02 R (q 0.035); the inverse dual_keltner_counter_inverse: rejected

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 20430 | 2593 | -0.020 | [-0.031, -0.009] | 0.0028 |
| high | 8389 | 2088 | -0.030 | [-0.048, -0.012] | 0.0058 |
| low | 5854 | 1839 | -0.009 | [-0.029, +0.012] | 0.4857 |
| mid | 6187 | 2181 | -0.018 | [-0.038, +0.002] | 0.1422 |
| long | 10169 | 2512 | -0.020 | [-0.036, -0.004] | 0.0386 |
| short | 10261 | 2507 | -0.021 | [-0.037, -0.004] | 0.0411 |
| 1st half | 10215 | 1316 | -0.032 | [-0.048, -0.016] | 0.0010 |
| 2nd half | 10215 | 1278 | -0.009 | [-0.024, +0.007] | 0.3557 |
| EURUSD@H1 | 1387 | 1262 | -0.022 | [-0.064, +0.021] | 0.4093 |
| EURUSD@M15 | 5640 | 2518 | -0.029 | [-0.051, -0.007] | 0.0278 |
| NAS100@H1 | 1396 | 1243 | -0.015 | [-0.058, +0.028] | 0.5671 |
| NAS100@M15 | 5550 | 2486 | -0.012 | [-0.033, +0.010] | 0.3615 |
| XAUUSD@H1 | 1294 | 1180 | +0.011 | [-0.034, +0.055] | 0.6855 |
| XAUUSD@M15 | 5163 | 2439 | -0.029 | [-0.051, -0.007] | 0.0289 |

Target before stop: 46% of events vs 46% baseline (excess -0.009, 90% CI [-0.015, -0.004]).
FDR: p 0.0028, BH q 0.0354 over 300 tests (every formation ever tested, the untested at p = 1).
Detected on 25087 bars of 997596; 20430 events after the no-overlap rule.

## Mini-backtest

Not run for this claim: the market moves the other way. The inverse was tested as a trade: [dual_keltner_counter_inverse](dual_keltner_counter_inverse.md) (rejected).

_Run time 50 s._
