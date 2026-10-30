# usdcad_oil_break_catchup_wide · REJECTED

USD/CAD catch-up after a WTI channel break (widened) (reversal). Claim: with the detected side, 1.0 ATR within 80h.
Tracks: USDCAD, AUDUSD, BTCUSD, ETHUSD, EURJPY, EURUSD, GBPJPY, GBPUSD, GER40, JP225, NAS100, NZDUSD, SOLUSD, UK100, US500, USDCHF, USDJPY, XAGUSD, XAUUSD, XMRUSD, XNGUSD, XRPUSD, XTIUSD × H4. Tested 2026-10-30, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.00 R, 90% CI top +0.04 < 0.1; as a trade -0.14R after costs on 7816

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 4159 | 300 | -0.000 | [-0.044, +0.044] | 0.9933 |
| high | 1439 | 236 | -0.022 | [-0.093, +0.049] | 0.6074 |
| low | 1546 | 230 | +0.019 | [-0.040, +0.077] | 0.6014 |
| mid | 1174 | 230 | +0.002 | [-0.062, +0.066] | 0.9612 |
| long | 1462 | 111 | -0.075 | [-0.160, +0.010] | 0.1456 |
| short | 2697 | 189 | +0.040 | [-0.009, +0.089] | 0.1767 |
| 1st half | 2069 | 162 | -0.025 | [-0.087, +0.036] | 0.4910 |
| 2nd half | 2090 | 138 | +0.025 | [-0.039, +0.088] | 0.5200 |
| AUDUSD@H4 | 196 | 196 | -0.033 | [-0.148, +0.083] | 0.6422 |
| BTCUSD@H4 | 212 | 212 | +0.151 | [+0.027, +0.275] | 0.0448 |
| ETHUSD@H4 | 209 | 209 | +0.070 | [-0.052, +0.191] | 0.3436 |
| EURJPY@H4 | 195 | 195 | -0.047 | [-0.165, +0.071] | 0.5144 |
| EURUSD@H4 | 192 | 192 | +0.059 | [-0.060, +0.177] | 0.4158 |
| GBPJPY@H4 | 195 | 195 | -0.188 | [-0.303, -0.073] | 0.0075 |
| GBPUSD@H4 | 194 | 194 | +0.051 | [-0.066, +0.167] | 0.4734 |
| GER40@H4 | 189 | 189 | +0.077 | [-0.046, +0.200] | 0.3046 |
| JP225@H4 | 194 | 194 | +0.001 | [-0.119, +0.121] | 0.9885 |
| NAS100@H4 | 193 | 193 | +0.004 | [-0.114, +0.123] | 0.9506 |
| NZDUSD@H4 | 194 | 194 | +0.082 | [-0.036, +0.200] | 0.2522 |
| SOLUSD@H4 | 82 | 82 | +0.108 | [-0.078, +0.294] | 0.3370 |
| UK100@H4 | 191 | 191 | -0.022 | [-0.145, +0.102] | 0.7738 |
| US500@H4 | 195 | 195 | -0.076 | [-0.196, +0.043] | 0.2923 |
| USDCAD@H4 | 186 | 186 | +0.087 | [-0.032, +0.207] | 0.2296 |
| USDCHF@H4 | 189 | 189 | -0.134 | [-0.252, -0.016] | 0.0611 |
| USDJPY@H4 | 195 | 195 | -0.145 | [-0.264, -0.026] | 0.0455 |
| XAGUSD@H4 | 194 | 194 | -0.019 | [-0.136, +0.099] | 0.7929 |
| XAUUSD@H4 | 192 | 192 | +0.093 | [-0.024, +0.211] | 0.1901 |
| XMRUSD@H4 | 27 | 27 | +0.012 | [-0.324, +0.348] | 0.9518 |
| XNGUSD@H4 | 188 | 188 | +0.046 | [-0.076, +0.169] | 0.5316 |
| XRPUSD@H4 | 160 | 160 | -0.081 | [-0.208, +0.045] | 0.2906 |
| XTIUSD@H4 | 197 | 197 | -0.054 | [-0.171, +0.062] | 0.4405 |

Target before stop: 49% of events vs 48% baseline (excess +0.003, 90% CI [-0.018, +0.025]).
FDR: p 0.9933, BH q 1.0000 over 623 tests (every formation ever tested, the untested at p = 1).
Detected on 7635 bars of 356409; 4159 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 7816 trades, E -0.145R, 90% CI [-0.175, -0.114], PF 0.74, total -1130.7R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| USDCAD@H4 | 337 | -24.4 | 0.863 | 0 | ok |
| AUDUSD@H4 | 385 | -27.9 | 0.865 | 0 | ok |
| BTCUSD@H4 | 347 | -55.7 | 0.729 | 0 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| ETHUSD@H4 | 348 | -81.9 | 0.626 | 0 | 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10) |
| EURJPY@H4 | 380 | -40.2 | 0.806 | 1 | ok |
| EURUSD@H4 | 368 | +15.9 | 1.092 | 0 | ok |
| GBPJPY@H4 | 382 | -62.1 | 0.714 | 1 | ok |
| GBPUSD@H4 | 364 | -5.2 | 0.971 | 0 | ok |
| GER40@H4 | 356 | +12.3 | 1.073 | 2 | ok |
| JP225@H4 | 390 | -58.1 | 0.734 | 0 | ok |
| NAS100@H4 | 376 | -0.7 | 0.996 | 1 | ok |
| NZDUSD@H4 | 375 | -8.7 | 0.954 | 0 | ok |
| SOLUSD@H4 | 129 | -31.5 | 0.591 | 11 | 71 of 120 months without bars (2016-04 .. 2022-02); 1 thin months (2022-03) |
| UK100@H4 | 376 | -34.3 | 0.829 | 0 | ok |
| US500@H4 | 384 | -44.8 | 0.786 | 3 | ok |
| USDCHF@H4 | 362 | -50.1 | 0.753 | 0 | ok |
| USDJPY@H4 | 377 | -76.7 | 0.659 | 1 | ok |
| XAGUSD@H4 | 372 | -132.0 | 0.478 | 15 | ok |
| XAUUSD@H4 | 375 | -11.0 | 0.941 | 2 | ok |
| XMRUSD@H4 | 47 | -24.4 | 0.296 | 0 | 104 of 120 months without bars (2016-04 .. 2024-11) |
| XNGUSD@H4 | 350 | -221.0 | 0.252 | 38 | 15 of 120 months without bars (2016-04 .. 2017-06); 6 thin months (2017-07, 2018-07, 2019-03, 2019-04 ...) |
| XRPUSD@H4 | 240 | -104.8 | 0.374 | 17 | 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...) |
| XTIUSD@H4 | 396 | -63.4 | 0.72 | 1 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |

_Run time 131 s._
