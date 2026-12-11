# prev_bar_high_break_extension · REJECTED

Previous-bar high/low break extension (continuation). Claim: with the detected side, 0.5 ATR within 4 bars.
Tracks: NAS100, US500, XAUUSD, BTCUSD × M15, H1, H4. Tested 2026-11-03, period 2016-05 .. 2026-05 (the 6-month holdout untouched).

**Verdict:** rejected: moves the other way: excess -0.01 R (q 0.000); the inverse prev_bar_high_break_extension_inverse: rejected

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 0.5 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 264743 | 2608 | -0.007 | [-0.009, -0.005] | 0.0000 |
| high | 92949 | 2424 | -0.006 | [-0.010, -0.002] | 0.0070 |
| low | 94756 | 2394 | -0.010 | [-0.014, -0.006] | 0.0000 |
| mid | 77038 | 2556 | -0.005 | [-0.009, -0.001] | 0.0626 |
| long | 135573 | 2607 | -0.010 | [-0.014, -0.006] | 0.0000 |
| short | 129170 | 2606 | -0.004 | [-0.008, +0.000] | 0.1449 |
| 1st half | 132371 | 1348 | -0.009 | [-0.012, -0.006] | 0.0000 |
| 2nd half | 132372 | 1261 | -0.005 | [-0.008, -0.002] | 0.0117 |
| BTCUSD@H1 | 11943 | 2289 | -0.006 | [-0.015, +0.004] | 0.3116 |
| BTCUSD@H4 | 2987 | 2103 | +0.000 | [-0.020, +0.020] | 0.9790 |
| BTCUSD@M15 | 48600 | 2305 | -0.003 | [-0.008, +0.003] | 0.4039 |
| NAS100@H1 | 12909 | 2582 | +0.001 | [-0.008, +0.010] | 0.8881 |
| NAS100@H4 | 2917 | 2051 | -0.006 | [-0.026, +0.015] | 0.6440 |
| NAS100@M15 | 51658 | 2588 | -0.010 | [-0.015, -0.005] | 0.0004 |
| US500@H1 | 12863 | 2582 | -0.006 | [-0.015, +0.004] | 0.3123 |
| US500@H4 | 2901 | 2034 | +0.001 | [-0.020, +0.021] | 0.9472 |
| US500@M15 | 50623 | 2590 | -0.011 | [-0.015, -0.006] | 0.0002 |
| XAUUSD@H1 | 12752 | 2580 | -0.006 | [-0.015, +0.003] | 0.3013 |
| XAUUSD@H4 | 2890 | 2014 | +0.004 | [-0.016, +0.024] | 0.7527 |
| XAUUSD@M15 | 51700 | 2591 | -0.009 | [-0.014, -0.004] | 0.0015 |

Target before stop: 59% of events vs 60% baseline (excess -0.006, 90% CI [-0.008, -0.004]).
FDR: p 0.0000, BH q 0.0001 over 632 tests (every formation ever tested, the untested at p = 1).
Detected on 378334 bars of 1344799; 264743 events after the no-overlap rule.

## Mini-backtest

Not run for this claim: the market moves the other way. The inverse was tested as a trade: [prev_bar_high_break_extension_inverse](prev_bar_high_break_extension_inverse.md) (rejected).

_Run time 158 s._
