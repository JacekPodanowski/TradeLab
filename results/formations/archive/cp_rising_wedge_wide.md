# cp_rising_wedge_wide · REJECTED

Rising wedge breakdown (chart-pattern catalogue, #56) (widened) (reversal). Claim: with the detected side, 1.0 ATR within 1d.
Tracks: XAUUSD, NAS100, EURUSD, GBPUSD, USDJPY, BTCUSD, XTIUSD, US500, GER40, AUDUSD, ETHUSD, SOLUSD, USDCAD, XAGUSD, XMRUSD, XRPUSD × M30, H1, H4. Tested 2026-10-09, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.09 R, 90% CI top -0.03 < 0.1; as a trade -0.37R after costs on 659

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 652 | 530 | -0.093 | [-0.161, -0.025] | 0.0239 |
| high | 167 | 146 | -0.017 | [-0.149, +0.115] | 0.8291 |
| low | 298 | 262 | -0.070 | [-0.169, +0.029] | 0.2443 |
| mid | 187 | 168 | -0.198 | [-0.320, -0.077] | 0.0078 |
| short | 652 | 530 | -0.093 | [-0.161, -0.025] | 0.0239 |
| 1st half | 326 | 278 | -0.059 | [-0.155, +0.038] | 0.3148 |
| 2nd half | 326 | 252 | -0.128 | [-0.224, -0.032] | 0.0286 |
| AUDUSD@H1 | 10 | 10 | -0.194 | [-0.782, +0.394] | 0.5599 |
| AUDUSD@M30 | 28 | 28 | -0.044 | [-0.368, +0.279] | 0.8179 |
| BTCUSD@H1 | 11 | 11 | +0.198 | [-0.328, +0.723] | 0.5108 |
| BTCUSD@H4 | 1 | 1 | -1.050 | - | - |
| BTCUSD@M30 | 19 | 19 | -0.500 | [-0.859, -0.141] | 0.0265 |
| ETHUSD@H1 | 3 | 3 | -0.371 | [-2.272, +1.530] | 0.6262 |
| ETHUSD@H4 | 1 | 1 | -1.020 | - | - |
| ETHUSD@M30 | 23 | 23 | +0.007 | [-0.356, +0.370] | 0.9747 |
| EURUSD@H1 | 5 | 5 | -0.586 | [-1.437, +0.266] | 0.2163 |
| EURUSD@H4 | 2 | 2 | +1.030 | [+0.831, +1.229] | 0.0195 |
| EURUSD@M30 | 41 | 41 | +0.083 | [-0.183, +0.348] | 0.6026 |
| GBPUSD@H1 | 7 | 7 | -0.129 | [-0.912, +0.653] | 0.7590 |
| GBPUSD@M30 | 41 | 41 | -0.213 | [-0.472, +0.045] | 0.1729 |
| GER40@H1 | 9 | 9 | -0.300 | [-0.925, +0.325] | 0.3983 |
| GER40@H4 | 4 | 4 | +0.028 | [-1.355, +1.412] | 0.9648 |
| GER40@M30 | 49 | 49 | -0.039 | [-0.281, +0.203] | 0.7861 |
| NAS100@H1 | 12 | 12 | +0.046 | [-0.496, +0.588] | 0.8823 |
| NAS100@H4 | 2 | 2 | -0.978 | [-1.013, -0.943] | 0.0036 |
| NAS100@M30 | 67 | 67 | -0.188 | [-0.389, +0.012] | 0.1221 |
| SOLUSD@H1 | 5 | 5 | -0.276 | [-1.301, +0.749] | 0.5970 |
| SOLUSD@H4 | 1 | 1 | -0.871 | - | - |
| SOLUSD@M30 | 9 | 9 | +0.036 | [-0.617, +0.689] | 0.9201 |
| US500@H1 | 9 | 9 | +0.156 | [-0.492, +0.803] | 0.6671 |
| US500@H4 | 3 | 3 | -0.349 | [-2.324, +1.626] | 0.6573 |
| US500@M30 | 71 | 71 | -0.083 | [-0.280, +0.115] | 0.4874 |
| USDCAD@H1 | 2 | 2 | +0.005 | [-6.124, +6.133] | 0.9970 |
| USDCAD@H4 | 2 | 2 | +0.994 | [+0.951, +1.037] | 0.0044 |
| USDCAD@M30 | 32 | 32 | -0.248 | [-0.541, +0.045] | 0.1607 |
| USDJPY@H1 | 13 | 13 | -0.063 | [-0.572, +0.445] | 0.8284 |
| USDJPY@M30 | 29 | 29 | -0.025 | [-0.345, +0.296] | 0.8970 |
| XAGUSD@H1 | 10 | 10 | -0.192 | [-0.793, +0.409] | 0.5719 |
| XAGUSD@H4 | 1 | 1 | -0.119 | - | - |
| XAGUSD@M30 | 23 | 23 | -0.277 | [-0.630, +0.075] | 0.1904 |
| XAUUSD@H1 | 6 | 6 | -0.669 | [-1.325, -0.014] | 0.0948 |
| XAUUSD@H4 | 3 | 3 | +1.024 | [+0.972, +1.076] | 0.0003 |
| XAUUSD@M30 | 32 | 32 | +0.056 | [-0.247, +0.360] | 0.7554 |
| XMRUSD@H1 | 1 | 1 | +1.043 | - | - |
| XMRUSD@M30 | 5 | 5 | -0.604 | [-1.499, +0.292] | 0.2240 |
| XRPUSD@H1 | 4 | 4 | -0.063 | [-1.442, +1.316] | 0.9213 |
| XRPUSD@M30 | 13 | 13 | +0.323 | [-0.152, +0.798] | 0.2487 |
| XTIUSD@H1 | 4 | 4 | +0.467 | [-0.738, +1.673] | 0.4288 |
| XTIUSD@M30 | 39 | 39 | -0.076 | [-0.350, +0.198] | 0.6427 |

Target before stop: 45% of events vs 49% baseline (excess -0.045, 90% CI [-0.078, -0.011]).
FDR: p 0.0239, BH q 0.1653 over 201 tests (every formation ever tested, the untested at p = 1).
Detected on 675 bars of 2991351; 652 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 659 trades, E -0.372R, 90% CI [-0.438, -0.306], PF 0.47, total -245.0R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@M30 | 32 | -2.2 | 0.875 | 0 | ok |
| XAUUSD@H1 | 6 | -4.3 | 0.173 | 0 | ok |
| XAUUSD@H4 | 3 | +3.0 | - | 0 | ok |
| NAS100@M30 | 70 | -32.0 | 0.375 | 0 | ok |
| NAS100@H1 | 12 | -2.2 | 0.699 | 0 | ok |
| NAS100@H4 | 4 | -4.0 | - | 0 | ok |
| EURUSD@M30 | 44 | -7.2 | 0.721 | 0 | ok |
| EURUSD@H1 | 5 | -3.3 | 0.221 | 1 | ok |
| EURUSD@H4 | 2 | +1.8 | - | 0 | ok |
| GBPUSD@M30 | 42 | -14.9 | 0.484 | 0 | ok |
| GBPUSD@H1 | 7 | -1.4 | 0.659 | 0 | ok |
| GBPUSD@H4 | 0 | +0.0 | - | 0 | ok |
| USDJPY@M30 | 30 | -1.8 | 0.9 | 0 | ok |
| USDJPY@H1 | 13 | -3.0 | 0.636 | 0 | ok |
| USDJPY@H4 | 0 | +0.0 | - | 0 | ok |
| BTCUSD@M30 | 19 | -12.0 | 0.246 | 0 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| BTCUSD@H1 | 13 | -5.2 | 0.476 | 1 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| BTCUSD@H4 | 1 | -1.0 | - | 0 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| XTIUSD@M30 | 39 | -16.9 | 0.416 | 0 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |
| XTIUSD@H1 | 4 | +1.8 | 2.741 | 0 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |
| XTIUSD@H4 | 0 | +0.0 | - | 0 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |
| US500@M30 | 72 | -36.3 | 0.328 | 2 | ok |
| US500@H1 | 9 | -1.5 | 0.712 | 0 | ok |
| US500@H4 | 4 | -4.1 | - | 0 | ok |
| GER40@M30 | 51 | -14.5 | 0.557 | 0 | ok |
| GER40@H1 | 9 | -5.2 | 0.269 | 0 | ok |
| GER40@H4 | 4 | -0.1 | 0.939 | 0 | ok |
| AUDUSD@M30 | 29 | -8.9 | 0.542 | 0 | ok |
| AUDUSD@H1 | 11 | -3.0 | 0.556 | 0 | ok |
| AUDUSD@H4 | 0 | +0.0 | - | 0 | ok |
| ETHUSD@M30 | 22 | -8.3 | 0.467 | 1 | 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10) |
| ETHUSD@H1 | 3 | -1.2 | 0.438 | 0 | 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10) |
| ETHUSD@H4 | 1 | -1.0 | - | 0 | 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10) |
| SOLUSD@M30 | 8 | -4.0 | 0.38 | 1 | 71 of 120 months without bars (2016-04 .. 2022-02); 1 thin months (2022-03) |
| SOLUSD@H1 | 4 | -4.7 | - | 1 | 71 of 120 months without bars (2016-04 .. 2022-02); 1 thin months (2022-03) |
| SOLUSD@H4 | 1 | -1.1 | - | 0 | 71 of 120 months without bars (2016-04 .. 2022-02); 1 thin months (2022-03) |
| USDCAD@M30 | 32 | -14.4 | 0.398 | 0 | ok |
| USDCAD@H1 | 2 | -0.1 | 0.873 | 0 | ok |
| USDCAD@H4 | 3 | +2.9 | - | 0 | ok |
| XAGUSD@M30 | 21 | -17.8 | 0.152 | 2 | ok |
| XAGUSD@H1 | 10 | -5.6 | 0.316 | 0 | ok |
| XAGUSD@H4 | 3 | -0.0 | 0.955 | 0 | ok |
| XMRUSD@M30 | 2 | -2.7 | - | 3 | 104 of 120 months without bars (2016-04 .. 2024-11) |
| XMRUSD@H1 | 0 | +0.0 | - | 1 | 104 of 120 months without bars (2016-04 .. 2024-11) |
| XMRUSD@H4 | 0 | +0.0 | - | 0 | 104 of 120 months without bars (2016-04 .. 2024-11) |
| XRPUSD@M30 | 9 | -7.3 | 0.189 | 4 | 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...) |
| XRPUSD@H1 | 3 | -1.2 | 0.432 | 1 | 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...) |
| XRPUSD@H4 | 0 | +0.0 | - | 0 | 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...) |

_Run time 532 s._
