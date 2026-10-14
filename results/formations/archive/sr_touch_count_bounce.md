# sr_touch_count_bounce · REJECTED

Support/resistance bounce conditioned on prior touch count (reversal). Claim: with the detected side, 1.0 ATR within 10 bars.
Tracks: EURUSD, GBPUSD, XAUUSD, NAS100, US500, XTIUSD × M1, M5, M15, H1, H4. Tested 2026-10-14, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: moves the other way: excess -0.00 R (q 0.094); the inverse sr_touch_count_bounce_inverse: rejected

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 1806159 | 2605 | -0.002 | [-0.003, -0.001] | 0.0063 |
| high | 581571 | 2602 | -0.003 | [-0.005, -0.001] | 0.0131 |
| low | 659438 | 2573 | -0.000 | [-0.002, +0.002] | 0.8720 |
| mid | 565150 | 2599 | -0.003 | [-0.005, -0.001] | 0.0201 |
| long | 908542 | 2605 | +0.000 | [-0.002, +0.002] | 0.8755 |
| short | 897617 | 2605 | -0.004 | [-0.006, -0.002] | 0.0021 |
| 1st half | 903079 | 1360 | -0.004 | [-0.006, -0.003] | 0.0000 |
| 2nd half | 903080 | 1246 | +0.001 | [-0.001, +0.002] | 0.5981 |
| EURUSD@H1 | 4318 | 1958 | -0.015 | [-0.037, +0.007] | 0.2534 |
| EURUSD@H4 | 1065 | 872 | +0.044 | [-0.002, +0.090] | 0.1151 |
| EURUSD@M1 | 265800 | 2603 | -0.003 | [-0.006, +0.000] | 0.1009 |
| EURUSD@M15 | 17094 | 2523 | -0.014 | [-0.025, -0.003] | 0.0310 |
| EURUSD@M5 | 53502 | 2600 | -0.016 | [-0.022, -0.009] | 0.0001 |
| GBPUSD@H1 | 4370 | 1964 | -0.007 | [-0.029, +0.015] | 0.5879 |
| GBPUSD@H4 | 963 | 803 | +0.013 | [-0.038, +0.063] | 0.6791 |
| GBPUSD@M1 | 268439 | 2604 | -0.006 | [-0.009, -0.004] | 0.0003 |
| GBPUSD@M15 | 17144 | 2511 | -0.022 | [-0.033, -0.011] | 0.0009 |
| GBPUSD@M5 | 52715 | 2602 | -0.007 | [-0.013, -0.001] | 0.0649 |
| NAS100@H1 | 3695 | 1772 | -0.001 | [-0.023, +0.022] | 0.9673 |
| NAS100@H4 | 911 | 756 | +0.016 | [-0.036, +0.067] | 0.6193 |
| NAS100@M1 | 239854 | 2588 | +0.004 | [+0.001, +0.007] | 0.0463 |
| NAS100@M15 | 14785 | 2460 | +0.004 | [-0.008, +0.016] | 0.5987 |
| NAS100@M5 | 45688 | 2579 | -0.006 | [-0.013, +0.001] | 0.1527 |
| US500@H1 | 3836 | 1827 | -0.006 | [-0.029, +0.016] | 0.6494 |
| US500@H4 | 919 | 752 | +0.015 | [-0.036, +0.066] | 0.6172 |
| US500@M1 | 194351 | 2587 | +0.007 | [+0.003, +0.010] | 0.0024 |
| US500@M15 | 15445 | 2478 | -0.011 | [-0.022, +0.001] | 0.1265 |
| US500@M5 | 45289 | 2585 | -0.005 | [-0.012, +0.002] | 0.2138 |
| XAUUSD@H1 | 4077 | 1865 | -0.000 | [-0.023, +0.022] | 0.9839 |
| XAUUSD@H4 | 908 | 764 | +0.060 | [+0.009, +0.111] | 0.0515 |
| XAUUSD@M1 | 259408 | 2594 | -0.005 | [-0.008, -0.002] | 0.0043 |
| XAUUSD@M15 | 16474 | 2486 | -0.009 | [-0.020, +0.003] | 0.2070 |
| XAUUSD@M5 | 50596 | 2587 | -0.006 | [-0.013, +0.000] | 0.1137 |
| XTIUSD@H1 | 3443 | 1614 | -0.014 | [-0.039, +0.011] | 0.3735 |
| XTIUSD@H4 | 803 | 642 | -0.017 | [-0.073, +0.039] | 0.6139 |
| XTIUSD@M1 | 166168 | 2254 | +0.003 | [-0.001, +0.007] | 0.2468 |
| XTIUSD@M15 | 13516 | 2161 | +0.011 | [-0.001, +0.023] | 0.1439 |
| XTIUSD@M5 | 40583 | 2247 | +0.009 | [+0.002, +0.017] | 0.0447 |

Target before stop: 48% of events vs 48% baseline (excess -0.001, 90% CI [-0.002, -0.001]).
FDR: p 0.0063, BH q 0.0936 over 536 tests (every formation ever tested, the untested at p = 1).
Detected on 3732097 bars of 28956635; 1806159 events after the no-overlap rule.

## Mini-backtest

Not run for this claim: the market moves the other way. The inverse was tested as a trade: [sr_touch_count_bounce_inverse](sr_touch_count_bounce_inverse.md) (rejected).

_Run time 3699 s._
