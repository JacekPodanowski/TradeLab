# silver_lags_gold_daily_break_wide · REJECTED

Silver catches up after gold breaks its daily band alone (widened) (flow). Claim: with the detected side, 1.5 ATR within 5d.
Tracks: XAGUSD, AUDUSD, BTCUSD, ETHUSD, EURJPY, EURUSD, GBPJPY, GBPUSD, GER40, JP225, NAS100, NZDUSD, SOLUSD, UK100, US500, USDCAD, USDCHF, USDJPY, XAUUSD, XMRUSD, XNGUSD, XRPUSD, XTIUSD × H4. Tested 2026-10-15, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.01 R, 90% CI top +0.05 < 0.1; as a trade -0.15R after costs on 4618

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.5 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 2474 | 211 | -0.009 | [-0.073, +0.054] | 0.8126 |
| high | 932 | 165 | -0.034 | [-0.141, +0.073] | 0.5981 |
| low | 878 | 154 | -0.012 | [-0.100, +0.076] | 0.8206 |
| mid | 664 | 158 | +0.030 | [-0.062, +0.122] | 0.5934 |
| long | 1662 | 143 | -0.029 | [-0.109, +0.051] | 0.5446 |
| short | 812 | 68 | +0.032 | [-0.074, +0.138] | 0.6153 |
| 1st half | 1235 | 109 | -0.071 | [-0.155, +0.012] | 0.1599 |
| 2nd half | 1239 | 102 | +0.053 | [-0.042, +0.148] | 0.3561 |
| AUDUSD@H4 | 118 | 118 | -0.100 | [-0.281, +0.082] | 0.3646 |
| BTCUSD@H4 | 120 | 120 | +0.011 | [-0.178, +0.200] | 0.9216 |
| ETHUSD@H4 | 115 | 115 | +0.075 | [-0.119, +0.268] | 0.5230 |
| EURJPY@H4 | 134 | 134 | +0.206 | [+0.026, +0.386] | 0.0603 |
| EURUSD@H4 | 116 | 116 | +0.176 | [-0.017, +0.368] | 0.1333 |
| GBPJPY@H4 | 133 | 133 | +0.060 | [-0.118, +0.239] | 0.5760 |
| GBPUSD@H4 | 121 | 121 | +0.193 | [+0.003, +0.382] | 0.0950 |
| GER40@H4 | 119 | 119 | -0.290 | [-0.468, -0.113] | 0.0076 |
| JP225@H4 | 133 | 133 | +0.018 | [-0.163, +0.199] | 0.8720 |
| NAS100@H4 | 120 | 120 | -0.188 | [-0.366, -0.010] | 0.0818 |
| NZDUSD@H4 | 118 | 118 | -0.021 | [-0.207, +0.165] | 0.8508 |
| SOLUSD@H4 | 57 | 57 | +0.072 | [-0.205, +0.350] | 0.6655 |
| UK100@H4 | 122 | 122 | -0.170 | [-0.346, +0.006] | 0.1113 |
| US500@H4 | 126 | 126 | -0.086 | [-0.266, +0.094] | 0.4282 |
| USDCAD@H4 | 130 | 130 | -0.006 | [-0.184, +0.172] | 0.9533 |
| USDCHF@H4 | 136 | 136 | -0.062 | [-0.233, +0.108] | 0.5459 |
| USDJPY@H4 | 135 | 135 | -0.057 | [-0.230, +0.116] | 0.5879 |
| XAGUSD@H4 | 102 | 102 | +0.055 | [-0.148, +0.259] | 0.6539 |
| XMRUSD@H4 | 19 | 19 | +0.174 | [-0.310, +0.658] | 0.5406 |
| XNGUSD@H4 | 102 | 102 | +0.040 | [-0.166, +0.245] | 0.7498 |
| XRPUSD@H4 | 93 | 93 | +0.022 | [-0.188, +0.232] | 0.8641 |
| XTIUSD@H4 | 105 | 105 | -0.127 | [-0.321, +0.068] | 0.2829 |

Target before stop: 39% of events vs 40% baseline (excess -0.003, 90% CI [-0.028, +0.022]).
FDR: p 0.8126, BH q - over 561 tests (every formation ever tested, the untested at p = 1).
Detected on 4905 bars of 356409; 2474 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.5 ATR, closed at the horizon), after costs: 4618 trades, E -0.149R, 90% CI [-0.192, -0.105], PF 0.77, total -686.0R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAGUSD@H4 | 189 | -52.8 | 0.596 | 6 | ok |
| AUDUSD@H4 | 225 | -19.9 | 0.862 | 1 | ok |
| BTCUSD@H4 | 193 | -40.2 | 0.704 | 0 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| ETHUSD@H4 | 179 | -38.0 | 0.689 | 0 | 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10) |
| EURJPY@H4 | 258 | -16.9 | 0.896 | 0 | ok |
| EURUSD@H4 | 218 | +15.6 | 1.125 | 0 | ok |
| GBPJPY@H4 | 243 | -0.4 | 0.997 | 1 | ok |
| GBPUSD@H4 | 221 | +17.0 | 1.136 | 0 | ok |
| GER40@H4 | 229 | -39.2 | 0.743 | 1 | ok |
| JP225@H4 | 265 | -43.5 | 0.752 | 1 | ok |
| NAS100@H4 | 254 | -34.4 | 0.791 | 1 | ok |
| NZDUSD@H4 | 228 | -23.5 | 0.842 | 1 | ok |
| SOLUSD@H4 | 88 | -38.9 | 0.431 | 2 | 71 of 120 months without bars (2016-04 .. 2022-02); 1 thin months (2022-03) |
| UK100@H4 | 236 | -31.6 | 0.792 | 1 | ok |
| US500@H4 | 243 | -48.5 | 0.703 | 1 | ok |
| USDCAD@H4 | 254 | -14.5 | 0.908 | 1 | ok |
| USDCHF@H4 | 261 | -49.0 | 0.727 | 1 | ok |
| USDJPY@H4 | 255 | -23.5 | 0.855 | 2 | ok |
| XAUUSD@H4 | 0 | +0.0 | - | 0 | ok |
| XMRUSD@H4 | 31 | -8.1 | 0.542 | 0 | 104 of 120 months without bars (2016-04 .. 2024-11) |
| XNGUSD@H4 | 198 | -108.6 | 0.333 | 11 | 15 of 120 months without bars (2016-04 .. 2017-06); 6 thin months (2017-07, 2018-07, 2019-03, 2019-04 ...) |
| XRPUSD@H4 | 150 | -65.1 | 0.423 | 2 | 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...) |
| XTIUSD@H4 | 200 | -22.2 | 0.825 | 1 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |

_Run time 119 s._
