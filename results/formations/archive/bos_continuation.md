# bos_continuation · REJECTED

Break of structure continuation (continuation). Claim: with the detected side, 1.0 ATR within 10 bars.
Tracks: XAUUSD, NAS100, EURUSD, GBPUSD × M15, H1. Tested 2026-11-08, period 2016-05 .. 2026-05 (the 6-month holdout untouched).

**Verdict:** rejected: moves the other way: excess -0.02 R (q 0.010); the inverse bos_continuation_inverse: rejected

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 52857 | 2602 | -0.017 | [-0.024, -0.009] | 0.0004 |
| high | 17685 | 2271 | -0.015 | [-0.028, -0.002] | 0.0546 |
| low | 19122 | 2284 | -0.018 | [-0.031, -0.006] | 0.0175 |
| mid | 16050 | 2478 | -0.017 | [-0.030, -0.003] | 0.0386 |
| long | 27536 | 2597 | -0.008 | [-0.019, +0.003] | 0.2503 |
| short | 25321 | 2596 | -0.026 | [-0.038, -0.015] | 0.0001 |
| 1st half | 26427 | 1308 | -0.010 | [-0.021, +0.001] | 0.1193 |
| 2nd half | 26430 | 1295 | -0.023 | [-0.034, -0.012] | 0.0005 |
| EURUSD@H1 | 2702 | 2163 | -0.019 | [-0.050, +0.013] | 0.3278 |
| EURUSD@M15 | 10815 | 2597 | -0.041 | [-0.057, -0.026] | 0.0000 |
| GBPUSD@H1 | 2765 | 2194 | -0.007 | [-0.038, +0.023] | 0.6960 |
| GBPUSD@M15 | 10781 | 2596 | -0.037 | [-0.052, -0.022] | 0.0001 |
| NAS100@H1 | 2660 | 2135 | +0.001 | [-0.030, +0.033] | 0.9424 |
| NAS100@M15 | 10346 | 2582 | +0.011 | [-0.005, +0.028] | 0.2609 |
| XAUUSD@H1 | 2512 | 2039 | +0.029 | [-0.003, +0.061] | 0.1386 |
| XAUUSD@M15 | 10276 | 2583 | -0.015 | [-0.031, +0.001] | 0.1245 |

Target before stop: 47% of events vs 47% baseline (excess -0.000, 90% CI [-0.004, +0.004]).
FDR: p 0.0004, BH q 0.0098 over 656 tests (every formation ever tested, the untested at p = 1).
Detected on 57256 bars of 1342305; 52857 events after the no-overlap rule.

## Mini-backtest

Not run for this claim: the market moves the other way. The inverse was tested as a trade: [bos_continuation_inverse](bos_continuation_inverse.md) (rejected).

_Run time 100 s._
