# fx_d1_momentum_signflip_wide · REJECTED

FX daily time-series momentum sign-flip continues (widened) (continuation). Claim: with the detected side, 2.0 ATR within 5d.
Tracks: EURUSD, USDJPY, AUDUSD, BTCUSD, ETHUSD, EURJPY, GBPJPY, GBPUSD, GER40, JP225, NAS100, NZDUSD, SOLUSD, UK100, US500, USDCAD, USDCHF, XAGUSD, XAUUSD, XMRUSD, XNGUSD, XRPUSD, XTIUSD × H4. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.05 R, 90% CI top +0.02 < 0.1; as a trade -0.15R after costs on 1198

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 1079 | 836 | -0.051 | [-0.120, +0.018] | 0.2260 |
| high | 351 | 302 | -0.050 | [-0.172, +0.073] | 0.5039 |
| low | 423 | 370 | -0.033 | [-0.145, +0.079] | 0.6243 |
| mid | 305 | 279 | -0.077 | [-0.207, +0.054] | 0.3328 |
| long | 537 | 462 | -0.087 | [-0.185, +0.011] | 0.1456 |
| short | 542 | 469 | -0.015 | [-0.113, +0.083] | 0.8029 |
| 1st half | 539 | 408 | +0.023 | [-0.078, +0.124] | 0.7069 |
| 2nd half | 540 | 428 | -0.124 | [-0.219, -0.030] | 0.0301 |
| AUDUSD@H4 | 52 | 52 | +0.056 | [-0.271, +0.383] | 0.7749 |
| BTCUSD@H4 | 23 | 23 | -0.306 | [-0.762, +0.151] | 0.2623 |
| ETHUSD@H4 | 50 | 50 | -0.262 | [-0.571, +0.047] | 0.1616 |
| EURJPY@H4 | 33 | 33 | -0.145 | [-0.543, +0.253] | 0.5415 |
| EURUSD@H4 | 66 | 66 | -0.226 | [-0.485, +0.034] | 0.1514 |
| GBPJPY@H4 | 40 | 40 | -0.425 | [-0.729, -0.122] | 0.0233 |
| GBPUSD@H4 | 42 | 42 | -0.008 | [-0.369, +0.352] | 0.9688 |
| GER40@H4 | 39 | 39 | +0.534 | [+0.137, +0.931] | 0.0293 |
| JP225@H4 | 33 | 33 | -0.076 | [-0.487, +0.335] | 0.7564 |
| NAS100@H4 | 33 | 33 | -0.027 | [-0.456, +0.402] | 0.9171 |
| NZDUSD@H4 | 57 | 57 | -0.050 | [-0.343, +0.244] | 0.7779 |
| SOLUSD@H4 | 20 | 20 | -0.272 | [-0.781, +0.237] | 0.3673 |
| UK100@H4 | 44 | 44 | -0.237 | [-0.565, +0.090] | 0.2296 |
| US500@H4 | 42 | 41 | -0.043 | [-0.399, +0.313] | 0.8394 |
| USDCAD@H4 | 80 | 80 | -0.090 | [-0.342, +0.163] | 0.5566 |
| USDCHF@H4 | 85 | 85 | +0.113 | [-0.145, +0.371] | 0.4678 |
| USDJPY@H4 | 92 | 91 | +0.059 | [-0.186, +0.305] | 0.6898 |
| XAGUSD@H4 | 57 | 57 | +0.086 | [-0.217, +0.388] | 0.6369 |
| XAUUSD@H4 | 48 | 48 | -0.048 | [-0.390, +0.293] | 0.8126 |
| XMRUSD@H4 | 6 | 6 | -0.402 | [-1.462, +0.657] | 0.4790 |
| XNGUSD@H4 | 33 | 33 | +0.100 | [-0.322, +0.521] | 0.6915 |
| XRPUSD@H4 | 65 | 65 | -0.067 | [-0.340, +0.205] | 0.6813 |
| XTIUSD@H4 | 39 | 39 | -0.113 | [-0.507, +0.280] | 0.6306 |

Target before stop: 30% of events vs 32% baseline (excess -0.020, 90% CI [-0.043, +0.003]).
FDR: p 0.2260, BH q - over 270 tests (every formation ever tested, the untested at p = 1).
Detected on 1269 bars of 371595; 1079 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 1198 trades, E -0.153R, 90% CI [-0.226, -0.080], PF 0.79, total -183.7R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| EURUSD@H4 | 58 | -11.5 | 0.736 | 0 | ok |
| USDJPY@H4 | 91 | -7.3 | 0.883 | 0 | ok |
| AUDUSD@H4 | 56 | -0.8 | 0.983 | 0 | ok |
| BTCUSD@H4 | 27 | -0.8 | 0.957 | 0 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| ETHUSD@H4 | 55 | -21.4 | 0.53 | 0 | 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10) |
| EURJPY@H4 | 37 | -8.6 | 0.681 | 1 | ok |
| GBPJPY@H4 | 54 | -25.1 | 0.41 | 1 | ok |
| GBPUSD@H4 | 56 | -5.1 | 0.868 | 0 | ok |
| GER40@H4 | 47 | +6.8 | 1.228 | 4 | ok |
| JP225@H4 | 48 | -6.7 | 0.798 | 1 | ok |
| NAS100@H4 | 37 | -4.2 | 0.828 | 0 | ok |
| NZDUSD@H4 | 71 | +5.1 | 1.104 | 1 | ok |
| SOLUSD@H4 | 21 | -13.5 | 0.331 | 0 | 71 of 120 months without bars (2016-04 .. 2022-02); 1 thin months (2022-03) |
| UK100@H4 | 56 | -4.8 | 0.881 | 0 | ok |
| US500@H4 | 39 | -8.5 | 0.687 | 0 | ok |
| USDCAD@H4 | 94 | -13.2 | 0.812 | 0 | ok |
| USDCHF@H4 | 90 | +25.9 | 1.453 | 0 | ok |
| XAGUSD@H4 | 49 | -17.3 | 0.449 | 11 | ok |
| XAUUSD@H4 | 52 | -13.5 | 0.647 | 1 | ok |
| XMRUSD@H4 | 7 | -2.6 | 0.54 | 0 | 104 of 120 months without bars (2016-04 .. 2024-11) |
| XNGUSD@H4 | 29 | -11.7 | 0.39 | 19 | 15 of 120 months without bars (2016-04 .. 2017-06); 6 thin months (2017-07, 2018-07, 2019-03, 2019-04 ...) |
| XRPUSD@H4 | 76 | -35.3 | 0.444 | 0 | 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...) |
| XTIUSD@H4 | 48 | -9.7 | 0.721 | 2 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |

_Run time 191 s._
