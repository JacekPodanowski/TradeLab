# pdh_pdl_break_continuation · REJECTED

A first close beyond yesterday's high or low runs on (stop cascade) (continuation). Claim: with the detected side, 1.0 ATR within 4h.
Tracks: XAUUSD, NAS100, EURUSD, GBPUSD, USDJPY, XTIUSD, BTCUSD × M15. Tested 2026-10-06, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: moves the other way: excess -0.02 R (q 0.039); the inverse pdh_pdl_break_continuation_inverse: rejected

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 15641 | 2582 | -0.023 | [-0.036, -0.010] | 0.0042 |
| high | 5937 | 2027 | -0.017 | [-0.038, +0.004] | 0.1873 |
| low | 4970 | 1862 | -0.021 | [-0.044, +0.001] | 0.1223 |
| mid | 4734 | 2064 | -0.032 | [-0.057, -0.008] | 0.0294 |
| long | 8530 | 2375 | -0.024 | [-0.041, -0.006] | 0.0253 |
| short | 7111 | 2258 | -0.022 | [-0.042, -0.002] | 0.0659 |
| 1st half | 7820 | 1359 | -0.028 | [-0.046, -0.009] | 0.0145 |
| 2nd half | 7821 | 1223 | -0.018 | [-0.037, +0.000] | 0.1083 |
| BTCUSD@M15 | 2033 | 1267 | -0.022 | [-0.058, +0.014] | 0.3192 |
| EURUSD@M15 | 2368 | 1621 | -0.055 | [-0.088, -0.022] | 0.0060 |
| GBPUSD@M15 | 2409 | 1645 | -0.008 | [-0.041, +0.025] | 0.6955 |
| NAS100@M15 | 2421 | 1632 | -0.020 | [-0.053, +0.013] | 0.3150 |
| USDJPY@M15 | 2313 | 1536 | -0.023 | [-0.056, +0.011] | 0.2708 |
| XAUUSD@M15 | 2120 | 1496 | -0.015 | [-0.050, +0.020] | 0.4848 |
| XTIUSD@M15 | 1977 | 1389 | -0.017 | [-0.053, +0.019] | 0.4353 |

Target before stop: 46% of events vs 47% baseline (excess -0.009, 90% CI [-0.016, -0.002]).
FDR: p 0.0042, BH q 0.0385 over 101 tests (every formation ever tested, the untested at p = 1).
Detected on 23983 bars of 1716965; 15641 events after the no-overlap rule.

## Mini-backtest

Not run for this claim: the market moves the other way. The inverse was tested as a trade: [pdh_pdl_break_continuation_inverse](pdh_pdl_break_continuation_inverse.md) (rejected).

_Run time 761 s._
