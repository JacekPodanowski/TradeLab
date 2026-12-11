# two_day_drop_reversal_wide · REJECTED

Two-day drop reversal in an uptrend (widened) (reversal). Claim: with the detected side, 1.0 ATR within 1d.
Tracks: NAS100, US500, AUDUSD, BTCUSD, ETHUSD, EURJPY, EURUSD, GBPJPY, GBPUSD, GER40, JP225, NZDUSD, SOLUSD, UK100, USDCAD, USDCHF, USDJPY, XAGUSD, XAUUSD, XMRUSD, XNGUSD, XRPUSD, XTIUSD × H1, H4. Tested 2026-11-11, period 2016-05 .. 2026-05 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.02 R, 90% CI top +0.01 < 0.1; as a trade -0.29R after costs on 3298

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 2402 | 1248 | -0.023 | [-0.059, +0.013] | 0.2933 |
| high | 1420 | 841 | -0.005 | [-0.050, +0.040] | 0.8516 |
| low | 384 | 289 | -0.004 | [-0.090, +0.082] | 0.9363 |
| mid | 598 | 447 | -0.077 | [-0.144, -0.010] | 0.0601 |
| long | 2402 | 1248 | -0.023 | [-0.059, +0.013] | 0.2933 |
| 1st half | 1201 | 651 | -0.026 | [-0.075, +0.024] | 0.3890 |
| 2nd half | 1201 | 598 | -0.020 | [-0.072, +0.032] | 0.5298 |
| AUDUSD@H4 | 1 | 1 | +1.049 | - | - |
| BTCUSD@H1 | 191 | 191 | +0.105 | [-0.014, +0.225] | 0.1458 |
| BTCUSD@H4 | 164 | 164 | -0.107 | [-0.228, +0.013] | 0.1427 |
| ETHUSD@H1 | 273 | 273 | -0.144 | [-0.242, -0.046] | 0.0157 |
| ETHUSD@H4 | 218 | 218 | -0.018 | [-0.122, +0.086] | 0.7785 |
| GBPJPY@H1 | 1 | 1 | -1.012 | - | - |
| GBPJPY@H4 | 1 | 1 | +1.017 | - | - |
| GER40@H1 | 6 | 6 | +0.062 | [-0.784, +0.909] | 0.8877 |
| GER40@H4 | 13 | 13 | +0.079 | [-0.402, +0.560] | 0.7741 |
| JP225@H1 | 7 | 7 | -0.465 | [-1.183, +0.253] | 0.2547 |
| JP225@H4 | 20 | 20 | +0.148 | [-0.193, +0.490] | 0.4618 |
| NAS100@H1 | 12 | 12 | +0.121 | [-0.418, +0.661] | 0.6941 |
| NAS100@H4 | 20 | 20 | -0.277 | [-0.647, +0.093] | 0.2115 |
| NZDUSD@H4 | 2 | 2 | +1.035 | [+0.653, +1.417] | 0.0372 |
| SOLUSD@H1 | 166 | 166 | +0.098 | [-0.032, +0.227] | 0.2133 |
| SOLUSD@H4 | 114 | 114 | +0.082 | [-0.067, +0.230] | 0.3628 |
| UK100@H1 | 3 | 3 | -0.320 | [-2.275, +1.635] | 0.6795 |
| UK100@H4 | 6 | 6 | -0.572 | [-1.239, +0.095] | 0.1444 |
| US500@H1 | 6 | 6 | +0.284 | [-0.567, +1.135] | 0.5313 |
| US500@H4 | 11 | 11 | -0.234 | [-0.760, +0.291] | 0.4379 |
| XAGUSD@H1 | 51 | 51 | +0.182 | [-0.042, +0.406] | 0.1790 |
| XAGUSD@H4 | 74 | 74 | -0.200 | [-0.376, -0.023] | 0.0639 |
| XAUUSD@H1 | 7 | 7 | +0.148 | [-0.629, +0.925] | 0.7243 |
| XAUUSD@H4 | 20 | 20 | +0.062 | [-0.301, +0.426] | 0.7697 |
| XMRUSD@H1 | 48 | 48 | -0.150 | [-0.391, +0.090] | 0.2991 |
| XMRUSD@H4 | 38 | 38 | +0.175 | [-0.079, +0.430] | 0.2530 |
| XNGUSD@H1 | 220 | 220 | -0.092 | [-0.202, +0.017] | 0.1649 |
| XNGUSD@H4 | 140 | 140 | -0.176 | [-0.308, -0.045] | 0.0283 |
| XRPUSD@H1 | 244 | 244 | +0.032 | [-0.070, +0.134] | 0.6063 |
| XRPUSD@H4 | 169 | 169 | -0.034 | [-0.147, +0.078] | 0.6138 |
| XTIUSD@H1 | 66 | 66 | +0.120 | [-0.085, +0.325] | 0.3331 |
| XTIUSD@H4 | 90 | 90 | +0.046 | [-0.124, +0.215] | 0.6562 |

Target before stop: 43% of events vs 44% baseline (excess -0.007, 90% CI [-0.026, +0.011]).
FDR: p 0.2933, BH q 0.6909 over 680 tests (every formation ever tested, the untested at p = 1).
Detected on 3487 bars of 1758985; 2402 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 3298 trades, E -0.292R, 90% CI [-0.321, -0.263], PF 0.49, total -963.1R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| NAS100@H1 | 12 | +1.2 | 1.228 | 0 | ok |
| NAS100@H4 | 30 | -1.9 | 0.867 | 1 | ok |
| US500@H1 | 7 | +2.4 | 2.177 | 0 | ok |
| US500@H4 | 13 | -3.5 | 0.58 | 0 | ok |
| AUDUSD@H1 | 0 | +0.0 | - | 0 | ok |
| AUDUSD@H4 | 2 | +3.3 | - | 0 | ok |
| BTCUSD@H1 | 279 | -43.9 | 0.707 | 2 | 13 of 120 months without bars (2016-05 .. 2017-05); 1 thin months (2017-06) |
| BTCUSD@H4 | 193 | -45.8 | 0.581 | 0 | 13 of 120 months without bars (2016-05 .. 2017-05); 1 thin months (2017-06) |
| ETHUSD@H1 | 421 | -130.5 | 0.501 | 3 | 16 of 120 months without bars (2016-05 .. 2017-08); 2 thin months (2017-09, 2018-10) |
| ETHUSD@H4 | 251 | -40.5 | 0.688 | 0 | 16 of 120 months without bars (2016-05 .. 2017-08); 2 thin months (2017-09, 2018-10) |
| EURJPY@H1 | 0 | +0.0 | - | 0 | ok |
| EURJPY@H4 | 0 | +0.0 | - | 0 | ok |
| EURUSD@H1 | 0 | +0.0 | - | 0 | ok |
| EURUSD@H4 | 0 | +0.0 | - | 0 | ok |
| GBPJPY@H1 | 1 | -1.0 | - | 0 | ok |
| GBPJPY@H4 | 1 | +1.0 | - | 0 | ok |
| GBPUSD@H1 | 0 | +0.0 | - | 0 | ok |
| GBPUSD@H4 | 0 | +0.0 | - | 0 | ok |
| GER40@H1 | 8 | -1.1 | 0.776 | 0 | ok |
| GER40@H4 | 19 | +2.4 | 1.318 | 0 | ok |
| JP225@H1 | 9 | -3.5 | 0.425 | 0 | ok |
| JP225@H4 | 30 | -2.2 | 0.854 | 0 | ok |
| NZDUSD@H1 | 0 | +0.0 | - | 0 | ok |
| NZDUSD@H4 | 2 | +1.9 | - | 0 | ok |
| SOLUSD@H1 | 271 | -122.6 | 0.269 | 2 | 70 of 120 months without bars (2016-05 .. 2022-02); 1 thin months (2022-03) |
| SOLUSD@H4 | 139 | -34.4 | 0.553 | 0 | 70 of 120 months without bars (2016-05 .. 2022-02); 1 thin months (2022-03) |
| UK100@H1 | 4 | -2.1 | 0.294 | 0 | ok |
| UK100@H4 | 6 | -4.4 | 0.165 | 0 | ok |
| USDCAD@H1 | 0 | +0.0 | - | 0 | ok |
| USDCAD@H4 | 1 | +1.0 | - | 0 | ok |
| USDCHF@H1 | 0 | +0.0 | - | 0 | ok |
| USDCHF@H4 | 0 | +0.0 | - | 0 | ok |
| USDJPY@H1 | 0 | +0.0 | - | 0 | ok |
| USDJPY@H4 | 0 | +0.0 | - | 0 | ok |
| XAGUSD@H1 | 76 | +0.7 | 1.022 | 0 | ok |
| XAGUSD@H4 | 90 | -26.4 | 0.476 | 0 | ok |
| XAUUSD@H1 | 12 | +1.8 | 1.355 | 0 | ok |
| XAUUSD@H4 | 28 | -2.5 | 0.815 | 0 | ok |
| XMRUSD@H1 | 67 | -35.6 | 0.18 | 0 | 103 of 120 months without bars (2016-05 .. 2024-11) |
| XMRUSD@H4 | 44 | -6.3 | 0.619 | 0 | 103 of 120 months without bars (2016-05 .. 2024-11) |
| XNGUSD@H1 | 299 | -149.3 | 0.223 | 2 | 14 of 120 months without bars (2016-05 .. 2017-06); 6 thin months (2017-07, 2018-07, 2019-03, 2019-04 ...) |
| XNGUSD@H4 | 191 | -80.2 | 0.301 | 7 | 14 of 120 months without bars (2016-05 .. 2017-06); 6 thin months (2017-07, 2018-07, 2019-03, 2019-04 ...) |
| XRPUSD@H1 | 372 | -166.0 | 0.258 | 0 | 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...) |
| XRPUSD@H4 | 200 | -76.9 | 0.328 | 0 | 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...) |
| XTIUSD@H1 | 98 | +9.3 | 1.226 | 0 | 14 of 120 months without bars (2016-05 .. 2017-06); 1 thin months (2017-07) |
| XTIUSD@H4 | 122 | -7.2 | 0.873 | 0 | 14 of 120 months without bars (2016-05 .. 2017-06); 1 thin months (2017-07) |

_Run time 291 s._
