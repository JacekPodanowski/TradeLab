# modified_hikkake · REJECTED

Modified Hikkake (inside-day false breakout) reversal (reversal). Claim: with the detected side, 1.0 ATR within 12 bars.
Tracks: XAUUSD, NAS100, EURUSD, GBPUSD, USDJPY × H1, H4. Tested 2026-10-14, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.00 R, 90% CI top +0.01 < 0.1; as a trade -0.10R after costs on 40832

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 30182 | 2595 | -0.002 | [-0.011, +0.007] | 0.6783 |
| high | 9940 | 2037 | -0.013 | [-0.028, +0.003] | 0.1899 |
| low | 11300 | 2128 | -0.004 | [-0.019, +0.011] | 0.6563 |
| mid | 8942 | 2310 | +0.011 | [-0.005, +0.028] | 0.2549 |
| long | 14916 | 2593 | -0.002 | [-0.016, +0.013] | 0.8593 |
| short | 15266 | 2592 | -0.003 | [-0.017, +0.011] | 0.7317 |
| 1st half | 15087 | 1266 | +0.004 | [-0.008, +0.017] | 0.5870 |
| 2nd half | 15095 | 1329 | -0.009 | [-0.021, +0.004] | 0.2673 |
| EURUSD@H1 | 4871 | 2501 | +0.011 | [-0.011, +0.032] | 0.4176 |
| EURUSD@H4 | 1120 | 1023 | +0.010 | [-0.037, +0.058] | 0.7181 |
| GBPUSD@H1 | 4916 | 2512 | +0.013 | [-0.009, +0.035] | 0.3185 |
| GBPUSD@H4 | 1139 | 1037 | -0.005 | [-0.053, +0.043] | 0.8667 |
| NAS100@H1 | 4708 | 2470 | -0.002 | [-0.024, +0.020] | 0.8831 |
| NAS100@H4 | 1141 | 1037 | -0.035 | [-0.082, +0.012] | 0.2149 |
| USDJPY@H1 | 5138 | 2518 | -0.014 | [-0.035, +0.007] | 0.2621 |
| USDJPY@H4 | 1104 | 1010 | -0.005 | [-0.053, +0.042] | 0.8531 |
| XAUUSD@H1 | 4887 | 2485 | -0.003 | [-0.025, +0.018] | 0.8025 |
| XAUUSD@H4 | 1158 | 1071 | -0.039 | [-0.086, +0.008] | 0.1714 |

Target before stop: 48% of events vs 48% baseline (excess -0.002, 90% CI [-0.006, +0.003]).
FDR: p 0.6783, BH q 1.0000 over 540 tests (every formation ever tested, the untested at p = 1).
Detected on 57856 bars of 424041; 30182 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 40832 trades, E -0.098R, 90% CI [-0.106, -0.089], PF 0.82, total -3986.7R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@H1 | 6446 | -803.0 | 0.77 | 8 | ok |
| XAUUSD@H4 | 1979 | -126.5 | 0.878 | 1 | ok |
| NAS100@H1 | 5843 | -806.2 | 0.739 | 15 | ok |
| NAS100@H4 | 2023 | -185.5 | 0.825 | 0 | ok |
| EURUSD@H1 | 6078 | -446.7 | 0.857 | 10 | ok |
| EURUSD@H4 | 1915 | -59.8 | 0.939 | 1 | ok |
| GBPUSD@H1 | 6050 | -357.1 | 0.883 | 13 | ok |
| GBPUSD@H4 | 1937 | -113.7 | 0.887 | 3 | ok |
| USDJPY@H1 | 6706 | -950.5 | 0.746 | 14 | ok |
| USDJPY@H4 | 1855 | -137.8 | 0.86 | 1 | ok |

_Run time 55 s._
