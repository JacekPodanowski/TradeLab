# pre_holiday_friday_up_wide · REJECTED

Pre-holiday Friday drift (Monday holidays) (widened) (timing). Claim: with the detected side, 1.0 ATR within 24 bars.
Tracks: NAS100, US500, AUDUSD, BTCUSD, ETHUSD, EURJPY, EURUSD, GBPJPY, GBPUSD, GER40, JP225, NZDUSD, SOLUSD, UK100, USDCAD, USDCHF, USDJPY, XAGUSD, XAUUSD, XMRUSD, XNGUSD, XRPUSD, XTIUSD × M15, M30. Tested 2026-10-12, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: doesn't pay: excess +0.01 R (q 1.000), but as a trade -0.24R after costs, 90% CI top -0.16 < 0 on 1646

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 1646 | 40 | +0.013 | [-0.078, +0.103] | 0.8151 |
| high | 602 | 38 | +0.005 | [-0.125, +0.135] | 0.9451 |
| low | 485 | 35 | +0.072 | [-0.068, +0.212] | 0.3880 |
| mid | 559 | 39 | -0.031 | [-0.151, +0.089] | 0.6625 |
| long | 1646 | 40 | +0.013 | [-0.078, +0.103] | 0.8151 |
| 1st half | 804 | 21 | +0.025 | [-0.089, +0.139] | 0.7048 |
| 2nd half | 842 | 19 | +0.000 | [-0.148, +0.149] | 0.9958 |
| AUDUSD@M15 | 40 | 40 | +0.048 | [-0.223, +0.319] | 0.7683 |
| AUDUSD@M30 | 40 | 40 | -0.126 | [-0.394, +0.143] | 0.4357 |
| BTCUSD@M15 | 35 | 35 | +0.017 | [-0.274, +0.308] | 0.9219 |
| BTCUSD@M30 | 35 | 35 | -0.262 | [-0.536, +0.012] | 0.1155 |
| ETHUSD@M15 | 34 | 34 | +0.056 | [-0.238, +0.350] | 0.7486 |
| ETHUSD@M30 | 34 | 34 | -0.094 | [-0.382, +0.195] | 0.5855 |
| EURJPY@M15 | 40 | 40 | +0.055 | [-0.214, +0.325] | 0.7318 |
| EURJPY@M30 | 40 | 40 | +0.114 | [-0.154, +0.382] | 0.4784 |
| EURUSD@M15 | 40 | 40 | -0.048 | [-0.318, +0.222] | 0.7642 |
| EURUSD@M30 | 40 | 40 | -0.037 | [-0.305, +0.232] | 0.8185 |
| GBPJPY@M15 | 40 | 40 | -0.183 | [-0.448, +0.083] | 0.2535 |
| GBPJPY@M30 | 40 | 40 | -0.153 | [-0.423, +0.116] | 0.3437 |
| GBPUSD@M15 | 40 | 40 | -0.048 | [-0.317, +0.221] | 0.7657 |
| GBPUSD@M30 | 40 | 40 | -0.162 | [-0.428, +0.105] | 0.3128 |
| GER40@M15 | 40 | 40 | -0.013 | [-0.283, +0.257] | 0.9366 |
| GER40@M30 | 40 | 40 | -0.060 | [-0.331, +0.211] | 0.7115 |
| JP225@M15 | 40 | 40 | +0.143 | [-0.125, +0.411] | 0.3745 |
| JP225@M30 | 40 | 40 | -0.016 | [-0.287, +0.256] | 0.9237 |
| NAS100@M15 | 40 | 40 | +0.087 | [-0.181, +0.356] | 0.5866 |
| NAS100@M30 | 40 | 40 | -0.029 | [-0.299, +0.240] | 0.8551 |
| NZDUSD@M15 | 40 | 40 | +0.087 | [-0.181, +0.356] | 0.5866 |
| NZDUSD@M30 | 40 | 40 | +0.185 | [-0.080, +0.449] | 0.2467 |
| SOLUSD@M15 | 16 | 16 | -0.307 | [-0.728, +0.115] | 0.2215 |
| SOLUSD@M30 | 16 | 16 | +0.212 | [-0.239, +0.663] | 0.4230 |
| UK100@M15 | 40 | 40 | +0.148 | [-0.119, +0.414] | 0.3571 |
| UK100@M30 | 40 | 40 | +0.095 | [-0.172, +0.362] | 0.5535 |
| US500@M15 | 40 | 40 | +0.323 | [+0.070, +0.576] | 0.0380 |
| US500@M30 | 40 | 40 | +0.179 | [-0.087, +0.444] | 0.2635 |
| USDCAD@M15 | 40 | 40 | -0.097 | [-0.366, +0.173] | 0.5490 |
| USDCAD@M30 | 40 | 40 | -0.147 | [-0.414, +0.120] | 0.3591 |
| USDCHF@M15 | 40 | 40 | -0.046 | [-0.315, +0.223] | 0.7752 |
| USDCHF@M30 | 40 | 40 | -0.035 | [-0.305, +0.235] | 0.8260 |
| USDJPY@M15 | 40 | 40 | +0.134 | [-0.134, +0.402] | 0.4058 |
| USDJPY@M30 | 40 | 40 | +0.083 | [-0.186, +0.353] | 0.6053 |
| XAGUSD@M15 | 40 | 40 | +0.181 | [-0.088, +0.450] | 0.2627 |
| XAGUSD@M30 | 40 | 40 | +0.170 | [-0.096, +0.437] | 0.2882 |
| XAUUSD@M15 | 40 | 40 | +0.082 | [-0.187, +0.350] | 0.6112 |
| XAUUSD@M30 | 40 | 40 | -0.037 | [-0.307, +0.232] | 0.8176 |
| XMRUSD@M15 | 6 | 6 | +0.461 | [-0.379, +1.302] | 0.3192 |
| XMRUSD@M30 | 6 | 6 | +0.488 | [-0.355, +1.331] | 0.2961 |
| XNGUSD@M15 | 34 | 34 | +0.031 | [-0.263, +0.325] | 0.8602 |
| XNGUSD@M30 | 34 | 34 | +0.030 | [-0.263, +0.324] | 0.8619 |
| XRPUSD@M15 | 22 | 22 | -0.141 | [-0.511, +0.229] | 0.5185 |
| XRPUSD@M30 | 24 | 24 | +0.046 | [-0.309, +0.401] | 0.8254 |
| XTIUSD@M15 | 35 | 35 | -0.096 | [-0.380, +0.187] | 0.5700 |
| XTIUSD@M30 | 35 | 35 | -0.152 | [-0.440, +0.136] | 0.3784 |

Target before stop: 50% of events vs 49% baseline (excess +0.006, 90% CI [-0.039, +0.052]).
FDR: p 0.8151, BH q 1.0000 over 262 tests (every formation ever tested, the untested at p = 1).
Detected on 1646 bars of 8228759; 1646 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 1646 trades, E -0.242R, 90% CI [-0.325, -0.159], PF 0.57, total -398.2R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| NAS100@M15 | 40 | -5.5 | 0.72 | 0 | ok |
| NAS100@M30 | 40 | -3.9 | 0.801 | 0 | ok |
| US500@M15 | 40 | +1.3 | 1.094 | 0 | ok |
| US500@M30 | 40 | -1.7 | 0.898 | 0 | ok |
| AUDUSD@M15 | 40 | -6.4 | 0.717 | 0 | ok |
| AUDUSD@M30 | 40 | -8.7 | 0.64 | 0 | ok |
| BTCUSD@M15 | 35 | -11.9 | 0.411 | 0 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| BTCUSD@M30 | 35 | -16.7 | 0.302 | 0 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| ETHUSD@M15 | 34 | -13.6 | 0.346 | 0 | 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10) |
| ETHUSD@M30 | 34 | -16.4 | 0.28 | 0 | 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10) |
| EURJPY@M15 | 40 | -5.0 | 0.767 | 0 | ok |
| EURJPY@M30 | 40 | -3.5 | 0.832 | 0 | ok |
| EURUSD@M15 | 40 | -6.9 | 0.7 | 0 | ok |
| EURUSD@M30 | 40 | -6.1 | 0.733 | 0 | ok |
| GBPJPY@M15 | 40 | -14.7 | 0.452 | 0 | ok |
| GBPJPY@M30 | 40 | -11.6 | 0.541 | 0 | ok |
| GBPUSD@M15 | 40 | -6.6 | 0.711 | 0 | ok |
| GBPUSD@M30 | 40 | -9.6 | 0.61 | 0 | ok |
| GER40@M15 | 40 | -4.4 | 0.784 | 0 | ok |
| GER40@M30 | 40 | -6.2 | 0.713 | 0 | ok |
| JP225@M15 | 40 | -7.9 | 0.55 | 0 | ok |
| JP225@M30 | 40 | -8.8 | 0.566 | 0 | ok |
| NZDUSD@M15 | 40 | -3.9 | 0.811 | 0 | ok |
| NZDUSD@M30 | 40 | -0.3 | 0.984 | 0 | ok |
| SOLUSD@M15 | 16 | -14.4 | 0.046 | 0 | 71 of 120 months without bars (2016-04 .. 2022-02); 1 thin months (2022-03) |
| SOLUSD@M30 | 16 | -9.1 | 0.187 | 0 | 71 of 120 months without bars (2016-04 .. 2022-02); 1 thin months (2022-03) |
| UK100@M15 | 40 | -3.3 | 0.824 | 0 | ok |
| UK100@M30 | 40 | -1.7 | 0.907 | 0 | ok |
| USDCAD@M15 | 40 | -8.6 | 0.638 | 0 | ok |
| USDCAD@M30 | 40 | -13.2 | 0.508 | 0 | ok |
| USDCHF@M15 | 40 | -9.4 | 0.61 | 0 | ok |
| USDCHF@M30 | 40 | -8.1 | 0.656 | 0 | ok |
| USDJPY@M15 | 40 | -3.7 | 0.826 | 0 | ok |
| USDJPY@M30 | 40 | -1.8 | 0.91 | 0 | ok |
| XAGUSD@M15 | 40 | -12.9 | 0.376 | 0 | ok |
| XAGUSD@M30 | 40 | -10.9 | 0.454 | 0 | ok |
| XAUUSD@M15 | 40 | -7.0 | 0.686 | 0 | ok |
| XAUUSD@M30 | 40 | -5.9 | 0.734 | 0 | ok |
| XMRUSD@M15 | 6 | -3.7 | - | 0 | 104 of 120 months without bars (2016-04 .. 2024-11) |
| XMRUSD@M30 | 6 | -3.0 | 0.045 | 0 | 104 of 120 months without bars (2016-04 .. 2024-11) |
| XNGUSD@M15 | 34 | -23.1 | 0.057 | 0 | 15 of 120 months without bars (2016-04 .. 2017-06); 6 thin months (2017-07, 2018-07, 2019-03, 2019-04 ...) |
| XNGUSD@M30 | 34 | -21.1 | 0.094 | 0 | 15 of 120 months without bars (2016-04 .. 2017-06); 6 thin months (2017-07, 2018-07, 2019-03, 2019-04 ...) |
| XRPUSD@M15 | 22 | -18.4 | 0.046 | 0 | 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...) |
| XRPUSD@M30 | 24 | -16.3 | 0.079 | 0 | 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...) |
| XTIUSD@M15 | 35 | -13.2 | 0.424 | 0 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |
| XTIUSD@M30 | 35 | -10.2 | 0.524 | 0 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |

_Run time 191 s._
