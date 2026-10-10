# xauusd_stoch_extreme_reversion_wide · REJECTED

Gold stochastic-extreme reversal (widened) (reversal). Claim: with the detected side, 1.0 ATR within 40h.
Tracks: XAUUSD, AUDUSD, BTCUSD, ETHUSD, EURUSD, GBPUSD, GER40, NAS100, SOLUSD, US500, USDCAD, USDJPY, XAGUSD, XMRUSD, XRPUSD, XTIUSD × H1, H4. Tested 2026-10-10, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.00 R, 90% CI top +0.01 < 0.1; as a trade -0.18R after costs on 25864

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 15854 | 2573 | -0.001 | [-0.016, +0.013] | 0.8675 |
| high | 5355 | 1830 | +0.000 | [-0.025, +0.026] | 0.9811 |
| low | 5776 | 1966 | -0.004 | [-0.027, +0.019] | 0.7725 |
| mid | 4723 | 2010 | -0.000 | [-0.024, +0.023] | 0.9797 |
| long | 7922 | 2388 | +0.016 | [-0.005, +0.036] | 0.2117 |
| short | 7932 | 2331 | -0.019 | [-0.040, +0.003] | 0.1514 |
| 1st half | 7927 | 1416 | +0.013 | [-0.007, +0.033] | 0.2868 |
| 2nd half | 7927 | 1157 | -0.016 | [-0.037, +0.005] | 0.2161 |
| AUDUSD@H1 | 951 | 944 | +0.009 | [-0.044, +0.062] | 0.7748 |
| AUDUSD@H4 | 289 | 289 | -0.062 | [-0.157, +0.033] | 0.2828 |
| BTCUSD@H1 | 705 | 704 | -0.083 | [-0.145, -0.022] | 0.0259 |
| BTCUSD@H4 | 271 | 271 | -0.019 | [-0.114, +0.076] | 0.7384 |
| ETHUSD@H1 | 707 | 706 | -0.011 | [-0.073, +0.050] | 0.7592 |
| ETHUSD@H4 | 274 | 274 | +0.041 | [-0.052, +0.135] | 0.4642 |
| EURUSD@H1 | 930 | 928 | -0.028 | [-0.082, +0.025] | 0.3853 |
| EURUSD@H4 | 280 | 280 | +0.029 | [-0.067, +0.125] | 0.6208 |
| GBPUSD@H1 | 932 | 930 | -0.044 | [-0.097, +0.010] | 0.1794 |
| GBPUSD@H4 | 297 | 297 | +0.028 | [-0.065, +0.121] | 0.6165 |
| GER40@H1 | 876 | 874 | -0.029 | [-0.084, +0.026] | 0.3870 |
| GER40@H4 | 236 | 236 | +0.016 | [-0.088, +0.120] | 0.8039 |
| NAS100@H1 | 814 | 812 | +0.031 | [-0.027, +0.089] | 0.3788 |
| NAS100@H4 | 246 | 246 | +0.018 | [-0.085, +0.121] | 0.7711 |
| SOLUSD@H1 | 368 | 366 | -0.030 | [-0.117, +0.056] | 0.5656 |
| SOLUSD@H4 | 146 | 146 | +0.157 | [+0.025, +0.289] | 0.0504 |
| US500@H1 | 831 | 830 | +0.032 | [-0.025, +0.089] | 0.3531 |
| US500@H4 | 221 | 221 | +0.112 | [+0.004, +0.220] | 0.0886 |
| USDCAD@H1 | 929 | 928 | +0.020 | [-0.033, +0.074] | 0.5338 |
| USDCAD@H4 | 290 | 290 | +0.058 | [-0.037, +0.152] | 0.3136 |
| USDJPY@H1 | 881 | 876 | +0.051 | [-0.004, +0.106] | 0.1274 |
| USDJPY@H4 | 250 | 250 | -0.127 | [-0.226, -0.028] | 0.0346 |
| XAGUSD@H1 | 823 | 818 | -0.010 | [-0.067, +0.046] | 0.7603 |
| XAGUSD@H4 | 275 | 275 | -0.049 | [-0.143, +0.045] | 0.3877 |
| XAUUSD@H1 | 836 | 835 | +0.060 | [+0.004, +0.116] | 0.0796 |
| XAUUSD@H4 | 262 | 262 | +0.028 | [-0.072, +0.127] | 0.6466 |
| XMRUSD@H1 | 118 | 117 | -0.036 | [-0.189, +0.118] | 0.7016 |
| XMRUSD@H4 | 35 | 35 | -0.072 | [-0.358, +0.214] | 0.6715 |
| XRPUSD@H1 | 550 | 547 | -0.026 | [-0.095, +0.044] | 0.5431 |
| XRPUSD@H4 | 203 | 203 | -0.016 | [-0.125, +0.093] | 0.8087 |
| XTIUSD@H1 | 776 | 771 | -0.019 | [-0.078, +0.040] | 0.5975 |
| XTIUSD@H4 | 252 | 252 | -0.077 | [-0.177, +0.022] | 0.2024 |

Target before stop: 48% of events vs 48% baseline (excess +0.000, 90% CI [-0.007, +0.008]).
FDR: p 0.8675, BH q 0.9975 over 215 tests (every formation ever tested, the untested at p = 1).
Detected on 26996 bars of 1179167; 15854 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 25864 trades, E -0.177R, 90% CI [-0.189, -0.165], PF 0.69, total -4571.9R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@H1 | 1404 | -79.9 | 0.888 | 0 | ok |
| XAUUSD@H4 | 391 | -22.8 | 0.883 | 0 | ok |
| AUDUSD@H1 | 1759 | -169.2 | 0.821 | 0 | ok |
| AUDUSD@H4 | 439 | -36.3 | 0.841 | 0 | ok |
| BTCUSD@H1 | 1201 | -314.6 | 0.584 | 17 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| BTCUSD@H4 | 340 | -59.5 | 0.691 | 0 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| ETHUSD@H1 | 1171 | -358.9 | 0.527 | 53 | 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10) |
| ETHUSD@H4 | 331 | -38.0 | 0.784 | 0 | 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10) |
| EURUSD@H1 | 1585 | -192.3 | 0.779 | 1 | ok |
| EURUSD@H4 | 433 | -6.6 | 0.968 | 1 | ok |
| GBPUSD@H1 | 1650 | -212.9 | 0.766 | 1 | ok |
| GBPUSD@H4 | 448 | -5.7 | 0.974 | 1 | ok |
| GER40@H1 | 1495 | -179.1 | 0.777 | 5 | ok |
| GER40@H4 | 367 | -37.7 | 0.803 | 2 | ok |
| NAS100@H1 | 1362 | -138.2 | 0.804 | 1 | ok |
| NAS100@H4 | 362 | -18.2 | 0.897 | 0 | ok |
| SOLUSD@H1 | 539 | -263.3 | 0.324 | 120 | 71 of 120 months without bars (2016-04 .. 2022-02); 1 thin months (2022-03) |
| SOLUSD@H4 | 159 | -33.7 | 0.634 | 22 | 71 of 120 months without bars (2016-04 .. 2022-02); 1 thin months (2022-03) |
| US500@H1 | 1429 | -266.4 | 0.654 | 4 | ok |
| US500@H4 | 349 | -20.9 | 0.875 | 3 | ok |
| USDCAD@H1 | 1609 | -165.8 | 0.808 | 4 | ok |
| USDCAD@H4 | 432 | -0.5 | 0.997 | 0 | ok |
| USDJPY@H1 | 1554 | -126.4 | 0.846 | 3 | ok |
| USDJPY@H4 | 387 | -46.7 | 0.772 | 0 | ok |
| XAGUSD@H1 | 1399 | -650.0 | 0.343 | 5 | ok |
| XAGUSD@H4 | 401 | -183.9 | 0.372 | 8 | ok |
| XMRUSD@H1 | 195 | -123.2 | 0.159 | 14 | 104 of 120 months without bars (2016-04 .. 2024-11) |
| XMRUSD@H4 | 43 | -16.6 | 0.388 | 0 | 104 of 120 months without bars (2016-04 .. 2024-11) |
| XRPUSD@H1 | 686 | -425.4 | 0.229 | 282 | 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...) |
| XRPUSD@H4 | 238 | -122.1 | 0.31 | 15 | 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...) |
| XTIUSD@H1 | 1315 | -210.3 | 0.714 | 2 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |
| XTIUSD@H4 | 391 | -46.7 | 0.776 | 1 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |

_Run time 286 s._
