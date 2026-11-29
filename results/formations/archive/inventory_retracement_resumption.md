# inventory_retracement_resumption · REJECTED

Rob Hoffman inventory retracement bar (trend resumption) (continuation). Claim: with the detected side, 1.0 ATR within 10 bars.
Tracks: XAUUSD, NAS100, EURUSD, GBPUSD, USDJPY × M15, H1, H4. Tested 2026-11-13, period 2016-05 .. 2026-05 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.01 R, 90% CI top +0.01 < 0.1; as a trade -0.18R after costs on 214746

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 131168 | 2605 | +0.007 | [+0.002, +0.012] | 0.0145 |
| high | 42072 | 2428 | +0.009 | [+0.001, +0.017] | 0.0661 |
| low | 49690 | 2419 | +0.003 | [-0.005, +0.011] | 0.5501 |
| mid | 39406 | 2543 | +0.010 | [+0.002, +0.019] | 0.0454 |
| long | 67296 | 2602 | +0.006 | [-0.000, +0.013] | 0.1230 |
| short | 63872 | 2602 | +0.008 | [+0.000, +0.015] | 0.0827 |
| 1st half | 65584 | 1293 | +0.012 | [+0.005, +0.019] | 0.0028 |
| 2nd half | 65584 | 1313 | +0.002 | [-0.005, +0.009] | 0.6045 |
| EURUSD@H1 | 5177 | 2570 | +0.021 | [-0.001, +0.043] | 0.1101 |
| EURUSD@H4 | 1077 | 1021 | +0.039 | [-0.011, +0.089] | 0.1948 |
| EURUSD@M15 | 20347 | 2598 | +0.004 | [-0.008, +0.015] | 0.5945 |
| GBPUSD@H1 | 5113 | 2557 | +0.018 | [-0.004, +0.040] | 0.1881 |
| GBPUSD@H4 | 1080 | 1033 | +0.083 | [+0.034, +0.132] | 0.0056 |
| GBPUSD@M15 | 20429 | 2603 | -0.010 | [-0.021, +0.001] | 0.1444 |
| NAS100@H1 | 4796 | 2538 | +0.007 | [-0.016, +0.029] | 0.6337 |
| NAS100@H4 | 1056 | 989 | -0.012 | [-0.063, +0.038] | 0.6867 |
| NAS100@M15 | 19192 | 2584 | +0.020 | [+0.008, +0.031] | 0.0038 |
| USDJPY@H1 | 5133 | 2557 | +0.022 | [+0.000, +0.044] | 0.0926 |
| USDJPY@H4 | 1078 | 1024 | -0.012 | [-0.061, +0.038] | 0.7006 |
| USDJPY@M15 | 20685 | 2600 | -0.010 | [-0.021, +0.001] | 0.1354 |
| XAUUSD@H1 | 5002 | 2554 | +0.018 | [-0.004, +0.041] | 0.1796 |
| XAUUSD@H4 | 1096 | 1022 | +0.029 | [-0.020, +0.078] | 0.3275 |
| XAUUSD@M15 | 19907 | 2584 | +0.015 | [+0.004, +0.026] | 0.0212 |

Target before stop: 46% of events vs 46% baseline (excess +0.004, 90% CI [+0.002, +0.007]).
FDR: p 0.0145, BH q 0.1378 over 686 tests (every formation ever tested, the untested at p = 1).
Detected on 331836 bars of 1773155; 131168 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 214746 trades, E -0.182R, 90% CI [-0.187, -0.178], PF 0.67, total -39157.9R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@M15 | 32829 | -5734.9 | 0.683 | 44 | ok |
| XAUUSD@H1 | 8066 | -712.4 | 0.828 | 9 | ok |
| XAUUSD@H4 | 2167 | -86.7 | 0.921 | 5 | ok |
| NAS100@M15 | 30704 | -7278.6 | 0.572 | 981 | ok |
| NAS100@H1 | 7512 | -1012.6 | 0.739 | 15 | ok |
| NAS100@H4 | 2071 | -160.3 | 0.849 | 12 | ok |
| EURUSD@M15 | 33170 | -6539.9 | 0.656 | 77 | ok |
| EURUSD@H1 | 8272 | -623.7 | 0.852 | 13 | ok |
| EURUSD@H4 | 2181 | -74.0 | 0.933 | 3 | ok |
| GBPUSD@M15 | 33189 | -6377.8 | 0.661 | 94 | ok |
| GBPUSD@H1 | 8210 | -579.8 | 0.86 | 17 | ok |
| GBPUSD@H4 | 2168 | -33.0 | 0.969 | 5 | ok |
| USDJPY@M15 | 33797 | -8749.3 | 0.575 | 99 | ok |
| USDJPY@H1 | 8314 | -975.1 | 0.784 | 14 | ok |
| USDJPY@H4 | 2096 | -219.9 | 0.807 | 7 | ok |

_Run time 167 s._
