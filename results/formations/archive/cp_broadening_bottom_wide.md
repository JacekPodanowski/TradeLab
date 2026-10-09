# cp_broadening_bottom_wide · REJECTED

Broadening bottom (megaphone) after a downtrend (chart-pattern catalogue, #14) (widened) (reversal). Claim: with the detected side, 1.0 ATR within 1d.
Tracks: XAUUSD, NAS100, EURUSD, GBPUSD, USDJPY, BTCUSD, XTIUSD, US500, GER40, AUDUSD, ETHUSD, SOLUSD, USDCAD, XAGUSD, XMRUSD, XRPUSD × M30, H1, H4. Tested 2026-10-09, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.11 R, 90% CI top +0.00 < 0.1; as a trade -0.27R after costs on 228

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 215 | 193 | -0.109 | [-0.223, +0.004] | 0.1134 |
| high | 94 | 87 | -0.126 | [-0.300, +0.049] | 0.2337 |
| low | 56 | 53 | -0.116 | [-0.342, +0.110] | 0.3938 |
| mid | 65 | 63 | -0.080 | [-0.286, +0.127] | 0.5216 |
| long | 215 | 193 | -0.109 | [-0.223, +0.004] | 0.1134 |
| 1st half | 107 | 96 | +0.076 | [-0.089, +0.241] | 0.4464 |
| 2nd half | 108 | 97 | -0.293 | [-0.447, -0.139] | 0.0021 |
| AUDUSD@H1 | 1 | 1 | +1.018 | - | - |
| AUDUSD@H4 | 1 | 1 | +0.171 | - | - |
| AUDUSD@M30 | 7 | 7 | +0.448 | [-0.288, +1.184] | 0.2818 |
| BTCUSD@H1 | 3 | 3 | +0.305 | [-1.684, +2.294] | 0.6984 |
| BTCUSD@M30 | 3 | 3 | +0.299 | [-1.609, +2.208] | 0.6919 |
| ETHUSD@H1 | 2 | 2 | +0.062 | [-6.149, +6.273] | 0.9599 |
| ETHUSD@M30 | 3 | 3 | -0.982 | [-1.074, -0.889] | 0.0010 |
| EURUSD@M30 | 28 | 28 | -0.464 | [-0.750, -0.178] | 0.0102 |
| GBPUSD@H1 | 1 | 1 | +1.053 | - | - |
| GBPUSD@H4 | 1 | 1 | +0.949 | - | - |
| GBPUSD@M30 | 20 | 20 | -0.078 | [-0.467, +0.310] | 0.7317 |
| GER40@H1 | 1 | 1 | -0.997 | - | - |
| GER40@M30 | 7 | 7 | -0.223 | [-0.955, +0.508] | 0.5744 |
| NAS100@H1 | 2 | 2 | -0.017 | [-6.423, +6.389] | 0.9892 |
| NAS100@M30 | 15 | 15 | +0.167 | [-0.287, +0.620] | 0.5280 |
| SOLUSD@M30 | 2 | 2 | -0.835 | [-1.047, -0.624] | 0.0255 |
| US500@H1 | 2 | 2 | -1.042 | [-1.049, -1.036] | 0.0007 |
| US500@H4 | 1 | 1 | +0.984 | - | - |
| US500@M30 | 18 | 18 | -0.221 | [-0.579, +0.137] | 0.2981 |
| USDCAD@H1 | 2 | 2 | +0.038 | [-6.182, +6.257] | 0.9757 |
| USDCAD@H4 | 1 | 1 | -0.996 | - | - |
| USDCAD@M30 | 23 | 23 | -0.299 | [-0.649, +0.050] | 0.1557 |
| USDJPY@H1 | 3 | 3 | -0.354 | [-2.352, +1.645] | 0.6569 |
| USDJPY@M30 | 9 | 9 | -0.330 | [-0.951, +0.291] | 0.3523 |
| XAGUSD@H4 | 2 | 2 | +0.003 | [-6.300, +6.306] | 0.9980 |
| XAGUSD@M30 | 13 | 13 | +0.170 | [-0.322, +0.662] | 0.5491 |
| XAUUSD@H1 | 3 | 3 | -0.343 | [-2.199, +1.513] | 0.6434 |
| XAUUSD@H4 | 2 | 2 | +0.922 | [+0.768, +1.076] | 0.0168 |
| XAUUSD@M30 | 14 | 14 | -0.244 | [-0.714, +0.227] | 0.3763 |
| XMRUSD@M30 | 1 | 1 | +0.807 | - | - |
| XRPUSD@H1 | 2 | 2 | +0.073 | [-6.774, +6.920] | 0.9575 |
| XRPUSD@H4 | 1 | 1 | -0.928 | - | - |
| XRPUSD@M30 | 1 | 1 | -0.831 | - | - |
| XTIUSD@H1 | 1 | 1 | +0.908 | - | - |
| XTIUSD@H4 | 1 | 1 | -1.048 | - | - |
| XTIUSD@M30 | 18 | 18 | +0.320 | [-0.080, +0.720] | 0.1822 |

Target before stop: 42% of events vs 48% baseline (excess -0.057, 90% CI [-0.114, -0.000]).
FDR: p 0.1134, BH q 0.4510 over 195 tests (every formation ever tested, the untested at p = 1).
Detected on 228 bars of 2991351; 215 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 228 trades, E -0.266R, 90% CI [-0.368, -0.165], PF 0.55, total -60.8R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@M30 | 16 | -6.0 | 0.458 | 0 | ok |
| XAUUSD@H1 | 3 | -1.2 | 0.428 | 0 | ok |
| XAUUSD@H4 | 2 | +1.8 | - | 0 | ok |
| NAS100@M30 | 16 | -3.6 | 0.559 | 0 | ok |
| NAS100@H1 | 2 | -0.1 | 0.947 | 0 | ok |
| NAS100@H4 | 0 | +0.0 | - | 0 | ok |
| EURUSD@M30 | 28 | -15.3 | 0.291 | 0 | ok |
| EURUSD@H1 | 0 | +0.0 | - | 0 | ok |
| EURUSD@H4 | 0 | +0.0 | - | 0 | ok |
| GBPUSD@M30 | 21 | -3.7 | 0.705 | 0 | ok |
| GBPUSD@H1 | 1 | +0.9 | - | 0 | ok |
| GBPUSD@H4 | 1 | +1.0 | - | 0 | ok |
| USDJPY@M30 | 9 | -4.2 | 0.366 | 0 | ok |
| USDJPY@H1 | 3 | -1.3 | 0.431 | 0 | ok |
| USDJPY@H4 | 1 | -1.0 | - | 0 | ok |
| BTCUSD@M30 | 3 | -0.2 | 0.81 | 0 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| BTCUSD@H1 | 3 | -0.6 | 0.61 | 0 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| BTCUSD@H4 | 0 | +0.0 | - | 0 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| XTIUSD@M30 | 20 | +5.9 | 2.1 | 0 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |
| XTIUSD@H1 | 1 | +0.8 | - | 0 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |
| XTIUSD@H4 | 1 | -1.0 | - | 0 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |
| US500@M30 | 18 | -7.9 | 0.303 | 0 | ok |
| US500@H1 | 2 | -2.1 | - | 0 | ok |
| US500@H4 | 1 | +0.9 | - | 0 | ok |
| GER40@M30 | 7 | -1.7 | 0.595 | 0 | ok |
| GER40@H1 | 1 | -1.0 | - | 0 | ok |
| GER40@H4 | 0 | +0.0 | - | 0 | ok |
| AUDUSD@M30 | 8 | +1.0 | 1.294 | 0 | ok |
| AUDUSD@H1 | 1 | +0.9 | - | 0 | ok |
| AUDUSD@H4 | 1 | +0.1 | - | 0 | ok |
| ETHUSD@M30 | 3 | -3.2 | - | 0 | 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10) |
| ETHUSD@H1 | 2 | -1.7 | - | 0 | 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10) |
| ETHUSD@H4 | 0 | +0.0 | - | 0 | 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10) |
| SOLUSD@M30 | 2 | -2.2 | - | 0 | 71 of 120 months without bars (2016-04 .. 2022-02); 1 thin months (2022-03) |
| SOLUSD@H1 | 0 | +0.0 | - | 0 | 71 of 120 months without bars (2016-04 .. 2022-02); 1 thin months (2022-03) |
| SOLUSD@H4 | 0 | +0.0 | - | 0 | 71 of 120 months without bars (2016-04 .. 2022-02); 1 thin months (2022-03) |
| USDCAD@M30 | 24 | -7.6 | 0.513 | 0 | ok |
| USDCAD@H1 | 2 | -0.2 | 0.807 | 0 | ok |
| USDCAD@H4 | 2 | -0.1 | 0.859 | 0 | ok |
| XAGUSD@M30 | 15 | -4.9 | 0.321 | 0 | ok |
| XAGUSD@H1 | 0 | +0.0 | - | 0 | ok |
| XAGUSD@H4 | 3 | +0.1 | 1.102 | 0 | ok |
| XMRUSD@M30 | 1 | -0.0 | - | 0 | 104 of 120 months without bars (2016-04 .. 2024-11) |
| XMRUSD@H1 | 0 | +0.0 | - | 0 | 105 of 120 months without bars (2016-04 .. 2025-01) |
| XMRUSD@H4 | 0 | +0.0 | - | 0 | 104 of 120 months without bars (2016-04 .. 2024-11) |
| XRPUSD@M30 | 1 | -1.1 | - | 0 | 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...) |
| XRPUSD@H1 | 2 | -0.9 | 0.168 | 0 | 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...) |
| XRPUSD@H4 | 1 | -1.2 | - | 0 | 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...) |

_Run time 1567 s._
