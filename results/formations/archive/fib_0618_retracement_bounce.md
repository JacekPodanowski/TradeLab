# fib_0618_retracement_bounce · REJECTED

The first touch of a swing's 61.8% retracement in a trend bounces (continuation). Claim: with the detected side, 1.5 ATR within 20 bars.
Tracks: XAUUSD, NAS100, US500, GER40, EURUSD, GBPUSD, USDJPY, BTCUSD × H1, H4. Tested 2026-10-16, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: moves the other way: excess -0.03 R (q 0.045); the inverse fib_0618_retracement_bounce_inverse: rejected

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.5 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 16949 | 2593 | -0.031 | [-0.048, -0.015] | 0.0022 |
| high | 5630 | 1896 | -0.019 | [-0.049, +0.011] | 0.2891 |
| low | 6333 | 2028 | -0.052 | [-0.078, -0.025] | 0.0012 |
| mid | 4986 | 2041 | -0.019 | [-0.049, +0.011] | 0.2929 |
| long | 8435 | 2471 | -0.043 | [-0.067, -0.018] | 0.0042 |
| short | 8514 | 2462 | -0.020 | [-0.044, +0.004] | 0.1730 |
| 1st half | 8474 | 1321 | -0.041 | [-0.065, -0.017] | 0.0046 |
| 2nd half | 8475 | 1273 | -0.021 | [-0.045, +0.002] | 0.1352 |
| BTCUSD@H1 | 1631 | 1480 | -0.044 | [-0.097, +0.009] | 0.1748 |
| BTCUSD@H4 | 416 | 416 | -0.006 | [-0.109, +0.096] | 0.9206 |
| EURUSD@H1 | 1779 | 1617 | +0.026 | [-0.022, +0.074] | 0.3727 |
| EURUSD@H4 | 392 | 391 | -0.032 | [-0.133, +0.070] | 0.6071 |
| GBPUSD@H1 | 1800 | 1604 | -0.043 | [-0.090, +0.004] | 0.1290 |
| GBPUSD@H4 | 402 | 401 | -0.084 | [-0.184, +0.015] | 0.1621 |
| GER40@H1 | 1685 | 1528 | -0.055 | [-0.104, -0.007] | 0.0605 |
| GER40@H4 | 389 | 387 | -0.079 | [-0.181, +0.022] | 0.1987 |
| NAS100@H1 | 1621 | 1458 | -0.016 | [-0.066, +0.034] | 0.6068 |
| NAS100@H4 | 388 | 387 | -0.013 | [-0.116, +0.090] | 0.8306 |
| US500@H1 | 1684 | 1516 | -0.016 | [-0.066, +0.034] | 0.5912 |
| US500@H4 | 387 | 385 | +0.120 | [+0.015, +0.225] | 0.0610 |
| USDJPY@H1 | 1830 | 1652 | -0.095 | [-0.140, -0.049] | 0.0006 |
| USDJPY@H4 | 401 | 399 | -0.039 | [-0.139, +0.060] | 0.5165 |
| XAUUSD@H1 | 1743 | 1585 | -0.024 | [-0.072, +0.024] | 0.4170 |
| XAUUSD@H4 | 401 | 398 | -0.036 | [-0.136, +0.065] | 0.5576 |

Target before stop: 38% of events vs 40% baseline (excess -0.012, 90% CI [-0.019, -0.006]).
FDR: p 0.0022, BH q 0.0451 over 563 tests (every formation ever tested, the untested at p = 1).
Detected on 29009 bars of 662807; 16949 events after the no-overlap rule.

## Mini-backtest

Not run for this claim: the market moves the other way. The inverse was tested as a trade: [fib_0618_retracement_bounce_inverse](fib_0618_retracement_bounce_inverse.md) (rejected).

_Run time 93 s._
