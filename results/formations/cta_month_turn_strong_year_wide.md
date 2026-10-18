# cta_month_turn_strong_year_wide · NEEDS_MORE_DATA

The month turn in a strong year: the monthly trend books rebalance with it (widened) (continuation). Claim: with the detected side, 0.5 ATR within 3d.
Tracks: NAS100, US500, GER40, UK100, JP225, XAUUSD, XAGUSD, XTIUSD, EURUSD, GBPUSD, USDJPY, AUDUSD, USDCAD, USDCHF, NZDUSD, BTCUSD, ETHUSD, EURJPY, GBPJPY, SOLUSD, XMRUSD, XNGUSD, XRPUSD × H1, H4. Tested 2026-10-18, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** needs_more_data: inconclusive: excess +0.05 R, q 0.535; as a trade -0.02R after costs on 1000

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 0.5 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 1043 | 116 | +0.049 | [-0.008, +0.105] | 0.1541 |
| high | 364 | 90 | -0.008 | [-0.093, +0.076] | 0.8701 |
| low | 452 | 102 | +0.118 | [+0.049, +0.187] | 0.0053 |
| mid | 227 | 90 | +0.003 | [-0.090, +0.095] | 0.9594 |
| long | 827 | 114 | +0.061 | [-0.002, +0.124] | 0.1130 |
| short | 216 | 89 | +0.004 | [-0.083, +0.091] | 0.9445 |
| 1st half | 515 | 63 | +0.120 | [+0.054, +0.186] | 0.0033 |
| 2nd half | 528 | 53 | -0.021 | [-0.108, +0.066] | 0.6943 |
| AUDUSD@H1 | 30 | 30 | -0.033 | [-0.224, +0.158] | 0.7687 |
| BTCUSD@H1 | 58 | 58 | +0.000 | [-0.131, +0.132] | 0.9968 |
| BTCUSD@H4 | 38 | 38 | +0.027 | [-0.138, +0.192] | 0.7849 |
| ETHUSD@H1 | 36 | 36 | +0.138 | [-0.016, +0.292] | 0.1397 |
| ETHUSD@H4 | 21 | 21 | +0.171 | [-0.042, +0.385] | 0.1806 |
| EURJPY@H1 | 58 | 58 | -0.118 | [-0.245, +0.010] | 0.1275 |
| EURUSD@H1 | 51 | 51 | -0.042 | [-0.187, +0.103] | 0.6297 |
| GBPJPY@H1 | 55 | 55 | -0.057 | [-0.189, +0.076] | 0.4784 |
| GBPUSD@H1 | 48 | 48 | -0.044 | [-0.193, +0.105] | 0.6196 |
| GER40@H1 | 61 | 61 | +0.128 | [+0.004, +0.253] | 0.0893 |
| JP225@H1 | 52 | 52 | +0.162 | [+0.039, +0.285] | 0.0324 |
| NAS100@H1 | 71 | 71 | +0.153 | [+0.048, +0.258] | 0.0175 |
| NZDUSD@H1 | 28 | 28 | -0.119 | [-0.330, +0.093] | 0.3478 |
| SOLUSD@H1 | 14 | 14 | -0.046 | [-0.357, +0.266] | 0.7995 |
| SOLUSD@H4 | 8 | 8 | -0.288 | [-0.694, +0.118] | 0.2210 |
| UK100@H1 | 41 | 41 | +0.151 | [+0.009, +0.293] | 0.0808 |
| US500@H1 | 61 | 61 | +0.075 | [-0.053, +0.203] | 0.3302 |
| USDCAD@H1 | 25 | 25 | -0.182 | [-0.406, +0.042] | 0.1772 |
| USDCHF@H1 | 37 | 37 | +0.060 | [-0.107, +0.227] | 0.5455 |
| USDJPY@H1 | 40 | 40 | +0.022 | [-0.141, +0.185] | 0.8199 |
| XAGUSD@H1 | 46 | 46 | +0.094 | [-0.048, +0.236] | 0.2730 |
| XAUUSD@H1 | 59 | 59 | +0.149 | [+0.034, +0.264] | 0.0338 |
| XMRUSD@H1 | 4 | 4 | +0.029 | [-0.928, +0.986] | 0.9477 |
| XMRUSD@H4 | 2 | 2 | +0.397 | [-0.008, +0.802] | 0.1019 |
| XNGUSD@H1 | 35 | 35 | +0.109 | [-0.073, +0.291] | 0.3176 |
| XRPUSD@H1 | 25 | 25 | +0.130 | [-0.056, +0.316] | 0.2424 |
| XRPUSD@H4 | 15 | 15 | +0.186 | [-0.018, +0.391] | 0.1311 |
| XTIUSD@H1 | 24 | 24 | +0.104 | [-0.106, +0.315] | 0.4044 |

Target before stop: 55% of events vs 52% baseline (excess +0.037, 90% CI [-0.009, +0.082]).
FDR: p 0.1541, BH q 0.5347 over 590 tests (every formation ever tested, the untested at p = 1).
Detected on 1043 bars of 1999358; 1043 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 0.5 ATR, closed at the horizon), after costs: 1000 trades, E -0.016R, 90% CI [-0.073, +0.042], PF 0.94, total -15.6R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| NAS100@H1 | 68 | +7.9 | 1.679 | 0 | ok |
| NAS100@H4 | 0 | +0.0 | - | 0 | ok |
| US500@H1 | 59 | +2.2 | 1.177 | 0 | ok |
| US500@H4 | 0 | +0.0 | - | 0 | ok |
| GER40@H1 | 59 | +1.5 | 1.114 | 1 | ok |
| GER40@H4 | 0 | +0.0 | - | 0 | ok |
| UK100@H1 | 38 | +1.9 | 1.228 | 0 | ok |
| UK100@H4 | 0 | +0.0 | - | 0 | ok |
| JP225@H1 | 50 | +1.1 | 1.093 | 0 | ok |
| JP225@H4 | 0 | +0.0 | - | 0 | ok |
| XAUUSD@H1 | 55 | +8.3 | 1.938 | 0 | ok |
| XAUUSD@H4 | 0 | +0.0 | - | 0 | ok |
| XAGUSD@H1 | 41 | +2.7 | 1.325 | 0 | ok |
| XAGUSD@H4 | 0 | +0.0 | - | 0 | ok |
| XTIUSD@H1 | 25 | +2.0 | 1.357 | 0 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |
| XTIUSD@H4 | 0 | +0.0 | - | 0 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |
| EURUSD@H1 | 52 | -3.0 | 0.807 | 0 | ok |
| EURUSD@H4 | 0 | +0.0 | - | 0 | ok |
| GBPUSD@H1 | 39 | -2.0 | 0.832 | 0 | ok |
| GBPUSD@H4 | 0 | +0.0 | - | 0 | ok |
| USDJPY@H1 | 34 | -1.6 | 0.851 | 0 | ok |
| USDJPY@H4 | 0 | +0.0 | - | 0 | ok |
| AUDUSD@H1 | 30 | -1.9 | 0.78 | 0 | ok |
| AUDUSD@H4 | 0 | +0.0 | - | 0 | ok |
| USDCAD@H1 | 25 | -6.8 | 0.399 | 0 | ok |
| USDCAD@H4 | 0 | +0.0 | - | 0 | ok |
| USDCHF@H1 | 36 | +2.3 | 1.277 | 0 | ok |
| USDCHF@H4 | 0 | +0.0 | - | 0 | ok |
| NZDUSD@H1 | 24 | -2.8 | 0.665 | 0 | ok |
| NZDUSD@H4 | 0 | +0.0 | - | 0 | ok |
| BTCUSD@H1 | 59 | -7.3 | 0.63 | 0 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| BTCUSD@H4 | 42 | -4.4 | 0.674 | 0 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| ETHUSD@H1 | 36 | +2.4 | 1.329 | 0 | 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10) |
| ETHUSD@H4 | 24 | +2.7 | 1.608 | 0 | 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10) |
| EURJPY@H1 | 51 | -10.1 | 0.473 | 0 | ok |
| EURJPY@H4 | 0 | +0.0 | - | 0 | ok |
| GBPJPY@H1 | 45 | -2.8 | 0.771 | 0 | ok |
| GBPJPY@H4 | 0 | +0.0 | - | 0 | ok |
| SOLUSD@H1 | 14 | -3.4 | 0.42 | 0 | 71 of 120 months without bars (2016-04 .. 2022-02); 1 thin months (2022-03) |
| SOLUSD@H4 | 9 | -3.6 | 0.256 | 0 | 71 of 120 months without bars (2016-04 .. 2022-02); 1 thin months (2022-03) |
| XMRUSD@H1 | 4 | -0.3 | 0.754 | 0 | 104 of 120 months without bars (2016-04 .. 2024-11) |
| XMRUSD@H4 | 2 | +0.4 | - | 0 | 104 of 120 months without bars (2016-04 .. 2024-11) |
| XNGUSD@H1 | 35 | -0.4 | 0.954 | 0 | 15 of 120 months without bars (2016-04 .. 2017-06); 6 thin months (2017-07, 2018-07, 2019-03, 2019-04 ...) |
| XNGUSD@H4 | 0 | +0.0 | - | 0 | 15 of 120 months without bars (2016-04 .. 2017-06); 6 thin months (2017-07, 2018-07, 2019-03, 2019-04 ...) |
| XRPUSD@H1 | 26 | -0.7 | 0.879 | 0 | 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...) |
| XRPUSD@H4 | 18 | -0.2 | 0.938 | 0 | 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...) |

_Run time 606 s._
