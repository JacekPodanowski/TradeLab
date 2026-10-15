# flip_retest_close_break · REJECTED

Close-confirmed break, then flip retest holds (continuation). Claim: with the detected side, 1.0 ATR within 20 bars.
Tracks: EURUSD, GBPUSD, XAUUSD, NAS100, US500, BTCUSD × M15, H1. Tested 2026-10-15, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.00 R, 90% CI top +0.00 < 0.1; as a trade -0.24R after costs on 148681

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 88553 | 2606 | -0.003 | [-0.008, +0.003] | 0.4271 |
| high | 29706 | 2414 | -0.004 | [-0.013, +0.005] | 0.4718 |
| low | 32358 | 2425 | -0.002 | [-0.011, +0.008] | 0.7815 |
| mid | 26489 | 2549 | -0.002 | [-0.012, +0.008] | 0.6952 |
| long | 45107 | 2605 | +0.003 | [-0.006, +0.012] | 0.5672 |
| short | 43446 | 2605 | -0.009 | [-0.018, +0.001] | 0.1240 |
| 1st half | 44276 | 1329 | -0.004 | [-0.011, +0.004] | 0.4448 |
| 2nd half | 44277 | 1278 | -0.002 | [-0.010, +0.006] | 0.7145 |
| BTCUSD@H1 | 2662 | 1841 | -0.003 | [-0.036, +0.030] | 0.8945 |
| BTCUSD@M15 | 10694 | 2275 | -0.006 | [-0.022, +0.010] | 0.5423 |
| EURUSD@H1 | 3216 | 2184 | +0.019 | [-0.009, +0.047] | 0.2572 |
| EURUSD@M15 | 12215 | 2593 | +0.001 | [-0.013, +0.015] | 0.9339 |
| GBPUSD@H1 | 3168 | 2147 | +0.028 | [-0.000, +0.057] | 0.1034 |
| GBPUSD@M15 | 12264 | 2589 | -0.015 | [-0.030, -0.001] | 0.0804 |
| NAS100@H1 | 3044 | 2120 | -0.001 | [-0.029, +0.027] | 0.9628 |
| NAS100@M15 | 11583 | 2575 | -0.006 | [-0.020, +0.009] | 0.5206 |
| US500@H1 | 3077 | 2109 | -0.005 | [-0.033, +0.023] | 0.7838 |
| US500@M15 | 11872 | 2582 | -0.008 | [-0.022, +0.006] | 0.3604 |
| XAUUSD@H1 | 3001 | 2084 | +0.024 | [-0.005, +0.053] | 0.1697 |
| XAUUSD@M15 | 11757 | 2579 | -0.003 | [-0.017, +0.012] | 0.7707 |

Target before stop: 49% of events vs 49% baseline (excess -0.001, 90% CI [-0.004, +0.002]).
FDR: p 0.4271, BH q 0.8429 over 558 tests (every formation ever tested, the untested at p = 1).
Detected on 198060 bars of 1964305; 88553 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 148681 trades, E -0.244R, 90% CI [-0.249, -0.239], PF 0.59, total -36269.9R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| EURUSD@M15 | 20673 | -4159.4 | 0.659 | 35 | ok |
| EURUSD@H1 | 5133 | -567.2 | 0.8 | 14 | ok |
| GBPUSD@M15 | 20869 | -4399.1 | 0.645 | 49 | ok |
| GBPUSD@H1 | 5015 | -313.6 | 0.881 | 10 | ok |
| XAUUSD@M15 | 19978 | -3883.7 | 0.663 | 22 | ok |
| XAUUSD@H1 | 5128 | -426.2 | 0.844 | 5 | ok |
| NAS100@M15 | 19607 | -5163.9 | 0.547 | 501 | ok |
| NAS100@H1 | 4904 | -587.7 | 0.774 | 15 | ok |
| US500@M15 | 19963 | -8070.0 | 0.364 | 1450 | ok |
| US500@H1 | 5106 | -1213.6 | 0.587 | 33 | ok |
| BTCUSD@M15 | 17795 | -6413.5 | 0.447 | 1086 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| BTCUSD@H1 | 4510 | -1072.0 | 0.604 | 70 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |

_Run time 194 s._
