# law_fear_recovery_confirmed_wide · NEEDS_MORE_DATA

Buy when the fear index confirms a recovery from extreme fear, not at the first extreme close (widened) (timing). Claim: with the detected side, 2.0 ATR within 28d.
Tracks: US500, NAS100, GER40, JP225, UK100, XAUUSD, BTCUSD, ETHUSD, EURUSD, GBPUSD, USDJPY, AUDUSD, EURJPY, GBPJPY, NZDUSD, SOLUSD, USDCAD, USDCHF, XAGUSD, XMRUSD, XNGUSD, XRPUSD, XTIUSD × H4. Tested 2026-10-19, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** needs_more_data: inconclusive: excess -0.05 R, q 1.000; as a trade +0.00R after costs on 355

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 216 | 12 | -0.049 | [-0.372, +0.274] | 0.7901 |
| high | 123 | 12 | -0.178 | [-0.569, +0.213] | 0.4304 |
| low | 51 | 11 | -0.030 | [-0.473, +0.414] | 0.9062 |
| mid | 42 | 10 | +0.306 | [-0.222, +0.834] | 0.3158 |
| long | 216 | 12 | -0.049 | [-0.372, +0.274] | 0.7901 |
| 1st half | 108 | 6 | +0.194 | [-0.369, +0.757] | 0.5187 |
| 2nd half | 108 | 6 | -0.292 | [-0.696, +0.113] | 0.2056 |
| AUDUSD@H4 | 12 | 12 | -0.168 | [-0.878, +0.541] | 0.6783 |
| EURJPY@H4 | 12 | 12 | +0.363 | [-0.444, +1.169] | 0.4364 |
| EURUSD@H4 | 12 | 12 | -0.256 | [-0.953, +0.440] | 0.5223 |
| GBPJPY@H4 | 12 | 12 | +0.362 | [-0.453, +1.177] | 0.4420 |
| GBPUSD@H4 | 12 | 12 | -0.244 | [-0.942, +0.455] | 0.5440 |
| GER40@H4 | 12 | 12 | -0.595 | [-1.192, +0.002] | 0.1012 |
| JP225@H4 | 12 | 12 | -0.137 | [-0.896, +0.622] | 0.7523 |
| NAS100@H4 | 12 | 12 | -0.673 | [-1.282, -0.064] | 0.0728 |
| NZDUSD@H4 | 12 | 12 | -0.073 | [-0.825, +0.679] | 0.8655 |
| UK100@H4 | 12 | 12 | -0.509 | [-1.165, +0.147] | 0.1907 |
| US500@H4 | 12 | 12 | -0.647 | [-1.244, -0.049] | 0.0780 |
| USDCAD@H4 | 12 | 12 | +0.157 | [-0.646, +0.959] | 0.7327 |
| USDCHF@H4 | 12 | 12 | +0.572 | [-0.220, +1.365] | 0.2213 |
| USDJPY@H4 | 12 | 12 | +1.144 | [+0.468, +1.819] | 0.0113 |
| XAGUSD@H4 | 12 | 12 | -0.596 | [-1.211, +0.020] | 0.1101 |
| XAUUSD@H4 | 12 | 12 | -0.068 | [-0.839, +0.703] | 0.8771 |
| XNGUSD@H4 | 12 | 12 | +0.302 | [-0.448, +1.053] | 0.4847 |
| XTIUSD@H4 | 12 | 12 | +0.183 | [-0.614, +0.981] | 0.6874 |

Target before stop: 34% of events vs 35% baseline (excess -0.012, 90% CI [-0.114, +0.089]).
FDR: p 0.7901, BH q 1.0000 over 593 tests (every formation ever tested, the untested at p = 1).
Detected on 677 bars of 356409; 216 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 355 trades, E +0.001R, 90% CI [-0.171, +0.174], PF 1.00, total +0.4R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| US500@H4 | 19 | -6.0 | 0.6 | 0 | ok |
| NAS100@H4 | 17 | -6.4 | 0.544 | 0 | ok |
| GER40@H4 | 20 | -3.8 | 0.744 | 0 | ok |
| JP225@H4 | 19 | -3.8 | 0.725 | 0 | ok |
| UK100@H4 | 19 | -8.5 | 0.449 | 0 | ok |
| XAUUSD@H4 | 17 | +3.2 | 1.326 | 0 | ok |
| BTCUSD@H4 | 0 | +0.0 | - | 0 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| ETHUSD@H4 | 0 | +0.0 | - | 0 | 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10) |
| EURUSD@H4 | 20 | -3.0 | 0.797 | 0 | ok |
| GBPUSD@H4 | 21 | -3.1 | 0.795 | 0 | ok |
| USDJPY@H4 | 22 | +18.4 | 3.012 | 0 | ok |
| AUDUSD@H4 | 20 | -0.5 | 0.966 | 0 | ok |
| EURJPY@H4 | 21 | +8.7 | 1.776 | 0 | ok |
| GBPJPY@H4 | 21 | +10.1 | 1.91 | 0 | ok |
| NZDUSD@H4 | 18 | +2.6 | 1.228 | 0 | ok |
| SOLUSD@H4 | 0 | +0.0 | - | 0 | 71 of 120 months without bars (2016-04 .. 2022-02); 1 thin months (2022-03) |
| USDCAD@H4 | 23 | -2.2 | 0.865 | 0 | ok |
| USDCHF@H4 | 20 | +0.5 | 1.04 | 0 | ok |
| XAGUSD@H4 | 19 | -3.0 | 0.748 | 0 | ok |
| XMRUSD@H4 | 0 | +0.0 | - | 0 | 104 of 120 months without bars (2016-04 .. 2024-11) |
| XNGUSD@H4 | 22 | -2.8 | 0.792 | 1 | 15 of 120 months without bars (2016-04 .. 2017-06); 6 thin months (2017-07, 2018-07, 2019-03, 2019-04 ...) |
| XRPUSD@H4 | 0 | +0.0 | - | 0 | 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...) |
| XTIUSD@H4 | 17 | -0.1 | 0.995 | 0 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |

_Run time 62 s._
