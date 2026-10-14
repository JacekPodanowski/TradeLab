# fib_retracement_reaction · REJECTED

Fibonacci retracement of the prior swing and the reaction there (reversal). Claim: with the detected side, 1.0 ATR within 10 bars.
Tracks: XAUUSD, NAS100, EURUSD, GBPUSD, USDJPY, BTCUSD, XTIUSD × M15, H1, H4. Tested 2026-10-14, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.01 R, 90% CI top -0.00 < 0.1; as a trade -0.22R after costs on 127117

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 95050 | 2605 | -0.007 | [-0.013, -0.002] | 0.0331 |
| high | 32196 | 2473 | -0.014 | [-0.024, -0.005] | 0.0121 |
| low | 34455 | 2437 | +0.003 | [-0.006, +0.012] | 0.6052 |
| mid | 28399 | 2554 | -0.011 | [-0.020, -0.001] | 0.0575 |
| long | 46958 | 2605 | -0.011 | [-0.019, -0.002] | 0.0336 |
| short | 48092 | 2603 | -0.004 | [-0.012, +0.004] | 0.4382 |
| 1st half | 47525 | 1358 | -0.007 | [-0.015, +0.001] | 0.1245 |
| 2nd half | 47525 | 1248 | -0.007 | [-0.015, +0.001] | 0.1399 |
| BTCUSD@H1 | 2197 | 1505 | +0.012 | [-0.024, +0.048] | 0.5746 |
| BTCUSD@H4 | 586 | 569 | +0.074 | [+0.006, +0.142] | 0.0741 |
| BTCUSD@M15 | 9972 | 2264 | -0.020 | [-0.037, -0.003] | 0.0575 |
| EURUSD@H1 | 2641 | 1846 | +0.029 | [-0.002, +0.060] | 0.1205 |
| EURUSD@H4 | 596 | 576 | +0.037 | [-0.029, +0.102] | 0.3586 |
| EURUSD@M15 | 11466 | 2583 | -0.013 | [-0.028, +0.002] | 0.1430 |
| GBPUSD@H1 | 2663 | 1830 | -0.008 | [-0.037, +0.022] | 0.6773 |
| GBPUSD@H4 | 580 | 561 | +0.042 | [-0.027, +0.111] | 0.3169 |
| GBPUSD@M15 | 11587 | 2577 | -0.015 | [-0.030, -0.000] | 0.0947 |
| NAS100@H1 | 2328 | 1670 | -0.003 | [-0.035, +0.030] | 0.8859 |
| NAS100@H4 | 534 | 517 | -0.017 | [-0.087, +0.053] | 0.6918 |
| NAS100@M15 | 10303 | 2532 | +0.007 | [-0.009, +0.023] | 0.4809 |
| USDJPY@H1 | 2576 | 1739 | -0.007 | [-0.040, +0.026] | 0.7288 |
| USDJPY@H4 | 569 | 550 | +0.039 | [-0.030, +0.107] | 0.3523 |
| USDJPY@M15 | 10951 | 2571 | -0.026 | [-0.042, -0.011] | 0.0056 |
| XAUUSD@H1 | 2483 | 1730 | +0.005 | [-0.027, +0.037] | 0.8006 |
| XAUUSD@H4 | 571 | 542 | -0.026 | [-0.093, +0.042] | 0.5307 |
| XAUUSD@M15 | 10634 | 2539 | -0.013 | [-0.029, +0.002] | 0.1525 |
| XTIUSD@H1 | 2071 | 1518 | +0.036 | [+0.002, +0.071] | 0.0818 |
| XTIUSD@H4 | 502 | 485 | +0.006 | [-0.067, +0.079] | 0.8876 |
| XTIUSD@M15 | 9240 | 2214 | -0.003 | [-0.019, +0.014] | 0.7859 |

Target before stop: 47% of events vs 47% baseline (excess -0.000, 90% CI [-0.003, +0.002]).
FDR: p 0.0331, BH q 0.2631 over 532 tests (every formation ever tested, the untested at p = 1).
Detected on 146947 bars of 2355062; 95050 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 127117 trades, E -0.217R, 90% CI [-0.223, -0.212], PF 0.63, total -27626.3R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@M15 | 14256 | -2735.0 | 0.661 | 19 | ok |
| XAUUSD@H1 | 3210 | -298.0 | 0.82 | 2 | ok |
| XAUUSD@H4 | 848 | -101.0 | 0.782 | 1 | ok |
| NAS100@M15 | 13811 | -3000.0 | 0.614 | 356 | ok |
| NAS100@H1 | 3022 | -380.1 | 0.759 | 10 | ok |
| NAS100@H4 | 832 | -78.1 | 0.822 | 6 | ok |
| EURUSD@M15 | 15636 | -3189.1 | 0.651 | 31 | ok |
| EURUSD@H1 | 3406 | -317.5 | 0.822 | 3 | ok |
| EURUSD@H4 | 866 | +1.7 | 1.004 | 2 | ok |
| GBPUSD@M15 | 15877 | -3179.0 | 0.655 | 35 | ok |
| GBPUSD@H1 | 3451 | -301.3 | 0.83 | 2 | ok |
| GBPUSD@H4 | 897 | -22.8 | 0.95 | 2 | ok |
| USDJPY@M15 | 14500 | -3944.4 | 0.562 | 38 | ok |
| USDJPY@H1 | 3284 | -418.9 | 0.768 | 5 | ok |
| USDJPY@H4 | 839 | -45.4 | 0.896 | 3 | ok |
| BTCUSD@M15 | 12624 | -4683.8 | 0.433 | 938 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| BTCUSD@H1 | 2781 | -611.0 | 0.622 | 54 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| BTCUSD@H4 | 737 | -88.1 | 0.781 | 0 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| XTIUSD@M15 | 12790 | -3866.4 | 0.512 | 35 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |
| XTIUSD@H1 | 2713 | -304.4 | 0.783 | 7 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |
| XTIUSD@H4 | 737 | -63.4 | 0.836 | 2 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |

_Run time 166 s._
