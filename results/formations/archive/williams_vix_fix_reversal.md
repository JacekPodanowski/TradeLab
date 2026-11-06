# williams_vix_fix_reversal · REJECTED

Williams Vix Fix volatility-spike reversal (reversal). Claim: with the detected side, 1.0 ATR within 10 bars.
Tracks: XAUUSD, NAS100, US500, BTCUSD × M15, H1. Tested 2026-11-06, period 2016-05 .. 2026-05 (the 6-month holdout untouched).

**Verdict:** rejected: moves the other way: excess -0.02 R (q 0.009); the inverse williams_vix_fix_reversal_inverse: rejected

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 36913 | 2602 | -0.021 | [-0.031, -0.012] | 0.0003 |
| high | 12643 | 2157 | -0.021 | [-0.038, -0.005] | 0.0354 |
| low | 13427 | 2178 | -0.033 | [-0.049, -0.018] | 0.0004 |
| mid | 10843 | 2379 | -0.007 | [-0.025, +0.011] | 0.5247 |
| long | 19414 | 2596 | -0.012 | [-0.026, +0.002] | 0.1531 |
| short | 17499 | 2574 | -0.032 | [-0.046, -0.018] | 0.0002 |
| 1st half | 18456 | 1334 | -0.018 | [-0.032, -0.003] | 0.0405 |
| 2nd half | 18457 | 1269 | -0.025 | [-0.039, -0.012] | 0.0025 |
| BTCUSD@H1 | 1780 | 1528 | -0.087 | [-0.127, -0.047] | 0.0003 |
| BTCUSD@M15 | 6861 | 2284 | -0.035 | [-0.056, -0.013] | 0.0084 |
| NAS100@H1 | 2088 | 1849 | -0.042 | [-0.078, -0.006] | 0.0528 |
| NAS100@M15 | 7412 | 2566 | -0.023 | [-0.042, -0.004] | 0.0496 |
| US500@H1 | 2096 | 1856 | -0.038 | [-0.074, -0.003] | 0.0775 |
| US500@M15 | 7446 | 2565 | +0.003 | [-0.016, +0.021] | 0.8119 |
| XAUUSD@H1 | 1890 | 1676 | -0.048 | [-0.085, -0.011] | 0.0321 |
| XAUUSD@M15 | 7340 | 2565 | +0.001 | [-0.019, +0.021] | 0.9396 |

Target before stop: 47% of events vs 47% baseline (excess -0.002, 90% CI [-0.007, +0.003]).
FDR: p 0.0003, BH q 0.0092 over 648 tests (every formation ever tested, the untested at p = 1).
Detected on 87706 bars of 1278025; 36913 events after the no-overlap rule.

## Mini-backtest

Not run for this claim: the market moves the other way. The inverse was tested as a trade: [williams_vix_fix_reversal_inverse](williams_vix_fix_reversal_inverse.md) (rejected).

_Run time 70 s._
