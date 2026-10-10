# cp_falling_wedge_wide · REJECTED

Falling wedge breakout (chart-pattern catalogue, #57) (widened) (reversal). Claim: with the detected side, 1.0 ATR within 1d.
Tracks: XAUUSD, NAS100, EURUSD, GBPUSD, USDJPY, BTCUSD, XTIUSD, US500, GER40, AUDUSD, ETHUSD, SOLUSD, USDCAD, XAGUSD, XMRUSD, XRPUSD × M30, H1, H4. Tested 2026-10-10, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.02 R, 90% CI top +0.06 < 0.1; as a trade -0.21R after costs on 431

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 425 | 378 | -0.024 | [-0.105, +0.057] | 0.6250 |
| high | 131 | 115 | -0.031 | [-0.179, +0.117] | 0.7273 |
| low | 155 | 148 | -0.029 | [-0.160, +0.103] | 0.7164 |
| mid | 139 | 132 | -0.012 | [-0.159, +0.136] | 0.8944 |
| long | 425 | 378 | -0.024 | [-0.105, +0.057] | 0.6250 |
| 1st half | 212 | 190 | -0.102 | [-0.220, +0.015] | 0.1522 |
| 2nd half | 213 | 188 | +0.054 | [-0.058, +0.166] | 0.4279 |
| AUDUSD@H1 | 12 | 12 | +0.175 | [-0.355, +0.706] | 0.5647 |
| AUDUSD@M30 | 23 | 23 | +0.032 | [-0.333, +0.397] | 0.8811 |
| BTCUSD@H1 | 3 | 3 | +0.360 | [-1.549, +2.269] | 0.6371 |
| BTCUSD@H4 | 1 | 1 | +0.241 | - | - |
| BTCUSD@M30 | 10 | 10 | -0.320 | [-1.020, +0.379] | 0.4225 |
| ETHUSD@H1 | 1 | 1 | -0.992 | - | - |
| ETHUSD@H4 | 3 | 3 | +0.395 | [-1.557, +2.347] | 0.6146 |
| ETHUSD@M30 | 11 | 11 | +0.296 | [-0.246, +0.839] | 0.3457 |
| EURUSD@H1 | 6 | 6 | -0.661 | [-1.352, +0.030] | 0.1118 |
| EURUSD@H4 | 3 | 3 | -1.013 | [-1.124, -0.903] | 0.0014 |
| EURUSD@M30 | 49 | 49 | +0.018 | [-0.221, +0.257] | 0.8991 |
| GBPUSD@H1 | 7 | 7 | +0.131 | [-0.658, +0.921] | 0.7575 |
| GBPUSD@H4 | 3 | 3 | -0.344 | [-2.148, +1.460] | 0.6336 |
| GBPUSD@M30 | 45 | 45 | -0.158 | [-0.407, +0.092] | 0.2950 |
| GER40@H1 | 1 | 1 | +1.009 | - | - |
| GER40@M30 | 28 | 28 | +0.125 | [-0.198, +0.447] | 0.5157 |
| NAS100@H1 | 2 | 2 | -1.027 | [-1.208, -0.846] | 0.0178 |
| NAS100@M30 | 23 | 23 | -0.166 | [-0.528, +0.196] | 0.4400 |
| SOLUSD@H1 | 5 | 5 | -0.108 | [-1.143, +0.927] | 0.8344 |
| SOLUSD@M30 | 5 | 5 | -0.516 | [-1.376, +0.345] | 0.2706 |
| US500@H1 | 2 | 2 | -0.042 | [-6.331, +6.248] | 0.9735 |
| US500@M30 | 16 | 16 | -0.174 | [-0.623, +0.275] | 0.5066 |
| USDCAD@H1 | 4 | 4 | -0.526 | [-1.704, +0.651] | 0.3698 |
| USDCAD@H4 | 3 | 3 | -0.029 | [-1.746, +1.688] | 0.9650 |
| USDCAD@M30 | 51 | 51 | -0.141 | [-0.376, +0.095] | 0.3215 |
| USDJPY@H1 | 4 | 4 | -0.015 | [-1.381, +1.351] | 0.9807 |
| USDJPY@M30 | 16 | 16 | -0.234 | [-0.670, +0.201] | 0.3601 |
| XAGUSD@H1 | 4 | 4 | -0.497 | [-1.741, +0.747] | 0.4165 |
| XAGUSD@H4 | 3 | 3 | +0.079 | [-1.607, +1.765] | 0.9038 |
| XAGUSD@M30 | 21 | 21 | +0.331 | [-0.034, +0.696] | 0.1330 |
| XAUUSD@H1 | 3 | 3 | +1.023 | [+0.968, +1.078] | 0.0003 |
| XAUUSD@H4 | 4 | 4 | +0.433 | [-0.685, +1.551] | 0.4292 |
| XAUUSD@M30 | 18 | 18 | +0.103 | [-0.316, +0.522] | 0.6750 |
| XMRUSD@H1 | 1 | 1 | +1.017 | - | - |
| XMRUSD@M30 | 2 | 2 | -0.117 | [-6.183, +5.950] | 0.9231 |
| XRPUSD@H1 | 4 | 4 | +0.035 | [-1.363, +1.433] | 0.9568 |
| XRPUSD@H4 | 1 | 1 | +1.027 | - | - |
| XRPUSD@M30 | 5 | 5 | +0.260 | [-0.796, +1.317] | 0.6270 |
| XTIUSD@H1 | 2 | 2 | +1.034 | [+1.005, +1.063] | 0.0028 |
| XTIUSD@H4 | 1 | 1 | +0.952 | - | - |
| XTIUSD@M30 | 19 | 19 | +0.058 | [-0.348, +0.465] | 0.8060 |

Target before stop: 49% of events vs 50% baseline (excess -0.010, 90% CI [-0.050, +0.031]).
FDR: p 0.6250, BH q 0.8595 over 209 tests (every formation ever tested, the untested at p = 1).
Detected on 440 bars of 3016295; 425 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 431 trades, E -0.211R, 90% CI [-0.286, -0.137], PF 0.62, total -91.1R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@M30 | 18 | -1.3 | 0.844 | 0 | ok |
| XAUUSD@H1 | 3 | +2.6 | - | 0 | ok |
| XAUUSD@H4 | 4 | +1.7 | 2.646 | 0 | ok |
| NAS100@M30 | 23 | -6.2 | 0.531 | 0 | ok |
| NAS100@H1 | 2 | -2.0 | - | 0 | ok |
| NAS100@H4 | 0 | +0.0 | - | 0 | ok |
| EURUSD@M30 | 49 | -5.8 | 0.785 | 0 | ok |
| EURUSD@H1 | 6 | -4.4 | 0.173 | 0 | ok |
| EURUSD@H4 | 3 | -3.1 | - | 0 | ok |
| GBPUSD@M30 | 47 | -13.6 | 0.547 | 0 | ok |
| GBPUSD@H1 | 7 | +0.6 | 1.191 | 0 | ok |
| GBPUSD@H4 | 3 | -0.4 | 0.795 | 0 | ok |
| USDJPY@M30 | 17 | -5.9 | 0.49 | 0 | ok |
| USDJPY@H1 | 4 | -0.0 | 0.994 | 0 | ok |
| USDJPY@H4 | 0 | +0.0 | - | 0 | ok |
| BTCUSD@M30 | 10 | -4.0 | 0.466 | 0 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| BTCUSD@H1 | 3 | +0.4 | 1.429 | 0 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| BTCUSD@H4 | 1 | +0.1 | - | 0 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| XTIUSD@M30 | 20 | -4.1 | 0.622 | 0 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |
| XTIUSD@H1 | 2 | +2.0 | - | 0 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |
| XTIUSD@H4 | 1 | +0.9 | - | 0 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |
| US500@M30 | 16 | -6.3 | 0.32 | 0 | ok |
| US500@H1 | 2 | -0.1 | 0.879 | 0 | ok |
| US500@H4 | 0 | +0.0 | - | 0 | ok |
| GER40@M30 | 27 | -0.9 | 0.922 | 1 | ok |
| GER40@H1 | 1 | +0.9 | - | 0 | ok |
| GER40@H4 | 0 | +0.0 | - | 0 | ok |
| AUDUSD@M30 | 23 | -4.7 | 0.658 | 0 | ok |
| AUDUSD@H1 | 12 | +0.6 | 1.114 | 0 | ok |
| AUDUSD@H4 | 0 | +0.0 | - | 0 | ok |
| ETHUSD@M30 | 11 | +1.5 | 1.357 | 0 | 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10) |
| ETHUSD@H1 | 1 | -1.1 | - | 0 | 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10) |
| ETHUSD@H4 | 3 | +0.5 | 1.503 | 0 | 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10) |
| SOLUSD@M30 | 5 | -4.1 | 0.148 | 0 | 71 of 120 months without bars (2016-04 .. 2022-02); 1 thin months (2022-03) |
| SOLUSD@H1 | 5 | -4.1 | - | 0 | 71 of 120 months without bars (2016-04 .. 2022-02); 1 thin months (2022-03) |
| SOLUSD@H4 | 0 | +0.0 | - | 0 | 71 of 120 months without bars (2016-04 .. 2022-02); 1 thin months (2022-03) |
| USDCAD@M30 | 52 | -17.6 | 0.492 | 0 | ok |
| USDCAD@H1 | 4 | -1.1 | 0.477 | 0 | ok |
| USDCAD@H4 | 4 | +1.1 | 2.078 | 0 | ok |
| XAGUSD@M30 | 21 | -4.5 | 0.475 | 0 | ok |
| XAGUSD@H1 | 4 | -3.2 | 0.073 | 0 | ok |
| XAGUSD@H4 | 4 | -0.9 | 0.473 | 0 | ok |
| XMRUSD@M30 | 2 | -1.4 | - | 0 | 104 of 120 months without bars (2016-04 .. 2024-11) |
| XMRUSD@H1 | 1 | +0.1 | - | 0 | 104 of 120 months without bars (2016-04 .. 2024-11) |
| XMRUSD@H4 | 0 | +0.0 | - | 0 | 104 of 120 months without bars (2016-04 .. 2024-11) |
| XRPUSD@M30 | 5 | -2.0 | 0.141 | 0 | 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...) |
| XRPUSD@H1 | 4 | -1.3 | 0.447 | 0 | 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...) |
| XRPUSD@H4 | 1 | +0.0 | - | 0 | 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...) |

_Run time 989 s._
