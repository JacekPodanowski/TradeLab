# large_bar_shock_reversal · REJECTED

Large-bar shock reversal (reversal). Claim: with the detected side, 1.0 ATR within 10 bars.
Tracks: XAUUSD, EURUSD, GBPUSD, NAS100 × M5, M15. Tested 2026-11-09, period 2016-05 .. 2026-05 (the 6-month holdout untouched).

**Verdict:** rejected: edge +0.02 R (q 0.002) doesn't pay: -0.26R after costs; with a 1.56-ATR stop -0.19R

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 38074 | 2598 | +0.024 | [+0.014, +0.033] | 0.0001 |
| high | 16830 | 2389 | +0.036 | [+0.021, +0.051] | 0.0001 |
| low | 10032 | 2078 | +0.013 | [-0.005, +0.031] | 0.2430 |
| mid | 11212 | 2404 | +0.014 | [-0.002, +0.031] | 0.1486 |
| long | 19604 | 2581 | +0.030 | [+0.017, +0.044] | 0.0002 |
| short | 18470 | 2582 | +0.016 | [+0.003, +0.030] | 0.0487 |
| 1st half | 19037 | 1207 | +0.024 | [+0.010, +0.037] | 0.0034 |
| 2nd half | 19037 | 1391 | +0.023 | [+0.009, +0.037] | 0.0063 |
| EURUSD@M15 | 2539 | 1753 | +0.041 | [+0.009, +0.073] | 0.0348 |
| EURUSD@M5 | 6968 | 2479 | +0.078 | [+0.058, +0.098] | 0.0000 |
| GBPUSD@M15 | 2585 | 1785 | +0.047 | [+0.015, +0.078] | 0.0143 |
| GBPUSD@M5 | 7083 | 2466 | +0.077 | [+0.058, +0.096] | 0.0000 |
| NAS100@M15 | 3137 | 2016 | -0.061 | [-0.091, -0.031] | 0.0008 |
| NAS100@M5 | 7190 | 2494 | -0.045 | [-0.064, -0.026] | 0.0001 |
| XAUUSD@M15 | 2365 | 1658 | -0.004 | [-0.038, +0.030] | 0.8503 |
| XAUUSD@M5 | 6207 | 2405 | +0.017 | [-0.004, +0.039] | 0.1833 |

Target before stop: 50% of events vs 48% baseline (excess +0.021, 90% CI [+0.016, +0.026]).
FDR: p 0.0001, BH q 0.0024 over 666 tests (every formation ever tested, the untested at p = 1).
Detected on 42981 bars of 4291005; 38074 events after the no-overlap rule.

## Mini-backtest

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 42170 trades, E -0.263R, 90% CI [-0.272, -0.253], PF 0.57, total -11070.3R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@M5 | 6921 | -1979.6 | 0.538 | 17 | ok |
| XAUUSD@M15 | 2615 | -446.3 | 0.701 | 3 | ok |
| EURUSD@M5 | 7713 | -2059.9 | 0.564 | 37 | ok |
| EURUSD@M15 | 2804 | -354.0 | 0.771 | 10 | ok |
| GBPUSD@M5 | 7825 | -2100.7 | 0.559 | 94 | ok |
| GBPUSD@M15 | 2877 | -327.1 | 0.791 | 8 | ok |
| NAS100@M5 | 7796 | -2936.2 | 0.408 | 604 | ok |
| NAS100@M15 | 3619 | -866.5 | 0.593 | 38 | ok |

Costs 0.312 ATR a round trip, so the claim was traded once more with a 1.56-ATR stop (5 x the costs): 42546 trades, E -0.185R, 90% CI [-0.192, -0.178], PF 0.59: rejected.

_Run time 179 s._
