# low_vol_prior_day_break_wide · REJECTED

Low-volatility prior-day high/low breakout (widened) (breakout). Claim: with the detected side, 2.0 ATR within 40h.
Tracks: EURUSD, GBPUSD, AUDUSD, USDCAD, USDJPY, BTCUSD, ETHUSD, EURJPY, GBPJPY, GER40, JP225, NAS100, NZDUSD, SOLUSD, UK100, US500, USDCHF, XAGUSD, XAUUSD, XMRUSD, XNGUSD, XRPUSD, XTIUSD × H1, H4. Tested 2026-10-12, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: edge +0.15 R (q 0.000) doesn't pay: -0.13R after costs

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 6577 | 1351 | +0.154 | [+0.117, +0.192] | 0.0000 |
| high | 868 | 352 | +0.144 | [+0.043, +0.245] | 0.0192 |
| low | 4299 | 1105 | +0.155 | [+0.110, +0.200] | 0.0000 |
| mid | 1410 | 649 | +0.158 | [+0.089, +0.227] | 0.0002 |
| long | 3369 | 1021 | +0.145 | [+0.093, +0.196] | 0.0000 |
| short | 3208 | 941 | +0.164 | [+0.108, +0.219] | 0.0000 |
| 1st half | 3288 | 691 | +0.229 | [+0.176, +0.281] | 0.0000 |
| 2nd half | 3289 | 660 | +0.079 | [+0.027, +0.132] | 0.0133 |
| AUDUSD@H1 | 91 | 76 | -0.047 | [-0.291, +0.197] | 0.7495 |
| AUDUSD@H4 | 67 | 57 | -0.258 | [-0.496, -0.020] | 0.0754 |
| BTCUSD@H1 | 513 | 404 | +0.273 | [+0.165, +0.381] | 0.0000 |
| BTCUSD@H4 | 468 | 403 | +0.156 | [+0.053, +0.259] | 0.0127 |
| ETHUSD@H1 | 467 | 375 | +0.138 | [+0.026, +0.251] | 0.0429 |
| ETHUSD@H4 | 426 | 359 | +0.158 | [+0.054, +0.262] | 0.0129 |
| EURJPY@H1 | 122 | 108 | +0.099 | [-0.120, +0.317] | 0.4542 |
| EURJPY@H4 | 94 | 88 | -0.076 | [-0.292, +0.139] | 0.5566 |
| EURUSD@H1 | 103 | 87 | +0.103 | [-0.137, +0.342] | 0.4791 |
| EURUSD@H4 | 71 | 65 | +0.344 | [+0.078, +0.610] | 0.0345 |
| GBPJPY@H1 | 133 | 118 | +0.312 | [+0.098, +0.527] | 0.0173 |
| GBPJPY@H4 | 101 | 94 | +0.069 | [-0.148, +0.286] | 0.5982 |
| GBPUSD@H1 | 95 | 86 | +0.307 | [+0.035, +0.578] | 0.0636 |
| GBPUSD@H4 | 74 | 68 | +0.429 | [+0.143, +0.714] | 0.0146 |
| GER40@H1 | 139 | 128 | +0.125 | [-0.077, +0.327] | 0.3078 |
| GER40@H4 | 100 | 95 | +0.125 | [-0.104, +0.353] | 0.3667 |
| JP225@H1 | 126 | 112 | +0.134 | [-0.086, +0.354] | 0.3152 |
| JP225@H4 | 83 | 78 | +0.387 | [+0.145, +0.628] | 0.0093 |
| NAS100@H1 | 205 | 169 | +0.106 | [-0.067, +0.280] | 0.3127 |
| NAS100@H4 | 156 | 136 | -0.019 | [-0.197, +0.159] | 0.8585 |
| NZDUSD@H1 | 79 | 66 | +0.165 | [-0.093, +0.423] | 0.2890 |
| NZDUSD@H4 | 52 | 47 | +0.285 | [-0.003, +0.574] | 0.1035 |
| SOLUSD@H1 | 82 | 72 | +0.272 | [-0.007, +0.552] | 0.1089 |
| SOLUSD@H4 | 79 | 74 | +0.331 | [+0.058, +0.604] | 0.0470 |
| UK100@H1 | 114 | 101 | -0.094 | [-0.307, +0.120] | 0.4683 |
| UK100@H4 | 78 | 73 | +0.062 | [-0.179, +0.304] | 0.6686 |
| US500@H1 | 221 | 192 | +0.204 | [+0.038, +0.371] | 0.0440 |
| US500@H4 | 173 | 155 | +0.061 | [-0.108, +0.230] | 0.5504 |
| USDCAD@H1 | 100 | 82 | -0.061 | [-0.277, +0.154] | 0.6359 |
| USDCAD@H4 | 73 | 65 | -0.069 | [-0.322, +0.185] | 0.6519 |
| USDCHF@H1 | 100 | 86 | +0.174 | [-0.075, +0.423] | 0.2480 |
| USDCHF@H4 | 62 | 56 | +0.153 | [-0.127, +0.434] | 0.3642 |
| USDJPY@H1 | 176 | 150 | +0.171 | [-0.014, +0.357] | 0.1284 |
| USDJPY@H4 | 137 | 122 | +0.100 | [-0.087, +0.288] | 0.3768 |
| XAGUSD@H1 | 117 | 97 | +0.297 | [+0.078, +0.516] | 0.0267 |
| XAGUSD@H4 | 85 | 75 | +0.211 | [-0.040, +0.463] | 0.1652 |
| XAUUSD@H1 | 145 | 119 | +0.343 | [+0.135, +0.552] | 0.0074 |
| XAUUSD@H4 | 110 | 97 | +0.019 | [-0.189, +0.227] | 0.8810 |
| XMRUSD@H1 | 27 | 26 | -0.016 | [-0.503, +0.471] | 0.9548 |
| XMRUSD@H4 | 28 | 27 | -0.026 | [-0.464, +0.413] | 0.9213 |
| XNGUSD@H1 | 132 | 103 | +0.128 | [-0.077, +0.333] | 0.3035 |
| XNGUSD@H4 | 97 | 82 | +0.083 | [-0.123, +0.290] | 0.5038 |
| XRPUSD@H1 | 273 | 249 | +0.180 | [+0.049, +0.311] | 0.0240 |
| XRPUSD@H4 | 249 | 241 | +0.112 | [-0.013, +0.237] | 0.1419 |
| XTIUSD@H1 | 88 | 74 | +0.413 | [+0.155, +0.671] | 0.0095 |
| XTIUSD@H4 | 66 | 62 | +0.227 | [-0.058, +0.512] | 0.1888 |

Target before stop: 34% of events vs 29% baseline (excess +0.054, 90% CI [+0.041, +0.066]).
FDR: p 0.0000, BH q 0.0000 over 250 tests (every formation ever tested, the untested at p = 1).
Detected on 9353 bars of 1709233; 6577 events after the no-overlap rule.

## Mini-backtest

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 8602 trades, E -0.133R, 90% CI [-0.166, -0.101], PF 0.81, total -1147.0R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| EURUSD@H1 | 150 | +5.5 | 1.056 | 0 | ok |
| EURUSD@H4 | 99 | +22.8 | 1.456 | 0 | ok |
| GBPUSD@H1 | 132 | +32.5 | 1.416 | 1 | ok |
| GBPUSD@H4 | 97 | +39.4 | 1.884 | 0 | ok |
| AUDUSD@H1 | 139 | -25.5 | 0.758 | 0 | ok |
| AUDUSD@H4 | 89 | -17.6 | 0.723 | 0 | ok |
| USDCAD@H1 | 138 | -14.2 | 0.859 | 0 | ok |
| USDCAD@H4 | 94 | -9.2 | 0.85 | 0 | ok |
| USDJPY@H1 | 250 | +16.5 | 1.099 | 1 | ok |
| USDJPY@H4 | 173 | +5.1 | 1.051 | 0 | ok |
| BTCUSD@H1 | 691 | -71.1 | 0.852 | 20 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| BTCUSD@H4 | 490 | -34.3 | 0.889 | 0 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| ETHUSD@H1 | 640 | -133.8 | 0.72 | 31 | 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10) |
| ETHUSD@H4 | 447 | -58.8 | 0.8 | 1 | 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10) |
| EURJPY@H1 | 194 | -8.4 | 0.938 | 0 | ok |
| EURJPY@H4 | 115 | -12.9 | 0.824 | 0 | ok |
| GBPJPY@H1 | 196 | +15.4 | 1.123 | 0 | ok |
| GBPJPY@H4 | 127 | -7.0 | 0.906 | 0 | ok |
| GER40@H1 | 211 | -16.9 | 0.88 | 1 | ok |
| GER40@H4 | 136 | -8.3 | 0.902 | 0 | ok |
| JP225@H1 | 172 | -26.7 | 0.783 | 0 | ok |
| JP225@H4 | 107 | +10.7 | 1.185 | 0 | ok |
| NAS100@H1 | 301 | -14.2 | 0.929 | 0 | ok |
| NAS100@H4 | 199 | -18.5 | 0.853 | 0 | ok |
| NZDUSD@H1 | 113 | -10.7 | 0.869 | 0 | ok |
| NZDUSD@H4 | 72 | -0.4 | 0.99 | 0 | ok |
| SOLUSD@H1 | 94 | -47.8 | 0.402 | 31 | 71 of 120 months without bars (2016-04 .. 2022-02); 1 thin months (2022-03) |
| SOLUSD@H4 | 75 | -23.8 | 0.552 | 12 | 71 of 120 months without bars (2016-04 .. 2022-02); 1 thin months (2022-03) |
| UK100@H1 | 173 | -58.0 | 0.565 | 0 | ok |
| UK100@H4 | 104 | -14.3 | 0.786 | 0 | ok |
| US500@H1 | 333 | -56.3 | 0.76 | 4 | ok |
| US500@H4 | 215 | -11.0 | 0.915 | 0 | ok |
| USDCHF@H1 | 144 | -17.7 | 0.832 | 1 | ok |
| USDCHF@H4 | 92 | -5.8 | 0.898 | 0 | ok |
| XAGUSD@H1 | 168 | -70.2 | 0.497 | 1 | ok |
| XAGUSD@H4 | 111 | -15.1 | 0.798 | 1 | ok |
| XAUUSD@H1 | 207 | +34.2 | 1.271 | 0 | ok |
| XAUUSD@H4 | 143 | -3.1 | 0.966 | 0 | ok |
| XMRUSD@H1 | 38 | -23.2 | 0.262 | 2 | 104 of 120 months without bars (2016-04 .. 2024-11) |
| XMRUSD@H4 | 32 | -21.8 | 0.195 | 0 | 104 of 120 months without bars (2016-04 .. 2024-11) |
| XNGUSD@H1 | 160 | -128.0 | 0.186 | 21 | 15 of 120 months without bars (2016-04 .. 2017-06); 6 thin months (2017-07, 2018-07, 2019-03, 2019-04 ...) |
| XNGUSD@H4 | 123 | -76.5 | 0.3 | 4 | 15 of 120 months without bars (2016-04 .. 2017-06); 6 thin months (2017-07, 2018-07, 2019-03, 2019-04 ...) |
| XRPUSD@H1 | 328 | -180.5 | 0.308 | 89 | 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...) |
| XRPUSD@H4 | 278 | -105.8 | 0.455 | 12 | 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...) |
| XTIUSD@H1 | 128 | +3.6 | 1.043 | 0 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |
| XTIUSD@H4 | 84 | +14.7 | 1.324 | 0 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |

_Run time 268 s._
