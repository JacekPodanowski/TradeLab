# wide_range_bar_continuation · REJECTED

Wide-range bar (WRB) continuation (continuation). Claim: with the detected side, 1.0 ATR within 10 bars.
Tracks: XAUUSD, NAS100, EURUSD, GBPUSD, USDJPY, BTCUSD, XTIUSD × M15, H1. Tested 2026-11-07, period 2016-05 .. 2026-05 (the 6-month holdout untouched).

**Verdict:** rejected: edge +0.01 R (q 0.078) doesn't pay: -0.18R after costs

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 50101 | 2604 | +0.014 | [+0.006, +0.022] | 0.0058 |
| high | 19868 | 2455 | +0.006 | [-0.007, +0.020] | 0.4286 |
| low | 14844 | 2244 | +0.020 | [+0.006, +0.035] | 0.0177 |
| mid | 15389 | 2498 | +0.017 | [+0.003, +0.031] | 0.0421 |
| long | 25296 | 2600 | +0.022 | [+0.011, +0.033] | 0.0016 |
| short | 24805 | 2597 | +0.005 | [-0.006, +0.017] | 0.4363 |
| 1st half | 25050 | 1349 | +0.024 | [+0.012, +0.035] | 0.0006 |
| 2nd half | 25051 | 1256 | +0.004 | [-0.008, +0.015] | 0.6124 |
| BTCUSD@H1 | 1414 | 1135 | +0.143 | [+0.091, +0.195] | 0.0000 |
| BTCUSD@M15 | 4510 | 2088 | +0.087 | [+0.063, +0.112] | 0.0000 |
| EURUSD@H1 | 1775 | 1489 | +0.025 | [-0.013, +0.064] | 0.2834 |
| EURUSD@M15 | 5648 | 2454 | -0.040 | [-0.062, -0.018] | 0.0024 |
| GBPUSD@H1 | 1837 | 1535 | -0.018 | [-0.056, +0.020] | 0.4347 |
| GBPUSD@M15 | 5613 | 2471 | -0.052 | [-0.073, -0.031] | 0.0000 |
| NAS100@H1 | 2342 | 1851 | +0.047 | [+0.013, +0.080] | 0.0234 |
| NAS100@M15 | 6123 | 2514 | +0.013 | [-0.008, +0.034] | 0.2931 |
| USDJPY@H1 | 1501 | 1254 | +0.068 | [+0.027, +0.110] | 0.0062 |
| USDJPY@M15 | 5242 | 2386 | +0.032 | [+0.010, +0.054] | 0.0157 |
| XAUUSD@H1 | 1642 | 1366 | +0.062 | [+0.023, +0.101] | 0.0094 |
| XAUUSD@M15 | 5153 | 2380 | -0.004 | [-0.027, +0.019] | 0.7741 |
| XTIUSD@H1 | 1705 | 1409 | +0.034 | [-0.005, +0.073] | 0.1489 |
| XTIUSD@M15 | 5596 | 2187 | -0.000 | [-0.022, +0.022] | 0.9999 |

Target before stop: 50% of events vs 48% baseline (excess +0.018, 90% CI [+0.014, +0.022]).
FDR: p 0.0058, BH q 0.0776 over 652 tests (every formation ever tested, the untested at p = 1).
Detected on 62723 bars of 2246227; 50101 events after the no-overlap rule.

## Mini-backtest

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 62323 trades, E -0.178R, 90% CI [-0.186, -0.170], PF 0.69, total -11092.5R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@M15 | 6297 | -1098.3 | 0.693 | 5 | ok |
| XAUUSD@H1 | 1925 | -100.6 | 0.895 | 2 | ok |
| NAS100@M15 | 8299 | -1290.4 | 0.712 | 84 | ok |
| NAS100@H1 | 2961 | -106.1 | 0.927 | 6 | ok |
| EURUSD@M15 | 7109 | -1583.3 | 0.633 | 18 | ok |
| EURUSD@H1 | 2124 | -115.8 | 0.893 | 3 | ok |
| GBPUSD@M15 | 7185 | -1487.2 | 0.652 | 19 | ok |
| GBPUSD@H1 | 2243 | -173.2 | 0.852 | 4 | ok |
| USDJPY@M15 | 6327 | -1208.9 | 0.672 | 21 | ok |
| USDJPY@H1 | 1730 | -78.2 | 0.911 | 1 | ok |
| BTCUSD@M15 | 5199 | -1378.3 | 0.549 | 257 | 13 of 120 months without bars (2016-05 .. 2017-05); 1 thin months (2017-06) |
| BTCUSD@H1 | 1656 | -150.5 | 0.823 | 26 | 13 of 120 months without bars (2016-05 .. 2017-05); 1 thin months (2017-06) |
| XTIUSD@M15 | 7189 | -2075.3 | 0.53 | 16 | 14 of 120 months without bars (2016-05 .. 2017-06); 1 thin months (2017-07) |
| XTIUSD@H1 | 2079 | -246.4 | 0.777 | 3 | 14 of 120 months without bars (2016-05 .. 2017-06); 1 thin months (2017-07) |

_Run time 89 s._
