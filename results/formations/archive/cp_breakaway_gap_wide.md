# cp_breakaway_gap_wide · REJECTED

Breakaway gap out of a tight range (chart-pattern catalogue, #63) (widened) (breakout). Claim: with the detected side, 1.0 ATR within 1d.
Tracks: XAUUSD, NAS100, EURUSD, GBPUSD, USDJPY, BTCUSD, XTIUSD, US500, GER40, AUDUSD, ETHUSD, SOLUSD, USDCAD, XAGUSD, XMRUSD, XRPUSD × M30, H1, H4. Tested 2026-10-09, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: doesn't pay: excess +0.11 R (q 0.677), but as a trade -0.20R after costs, 90% CI top -0.05 < 0 on 143

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 139 | 109 | +0.110 | [-0.050, +0.269] | 0.2571 |
| high | 61 | 47 | +0.012 | [-0.249, +0.273] | 0.9398 |
| low | 45 | 38 | +0.113 | [-0.158, +0.383] | 0.4864 |
| mid | 33 | 32 | +0.286 | [+0.003, +0.570] | 0.0971 |
| long | 73 | 63 | +0.170 | [-0.038, +0.378] | 0.1780 |
| short | 66 | 49 | +0.043 | [-0.199, +0.286] | 0.7667 |
| 1st half | 69 | 54 | +0.076 | [-0.147, +0.299] | 0.5700 |
| 2nd half | 70 | 55 | +0.143 | [-0.091, +0.376] | 0.3110 |
| AUDUSD@H1 | 2 | 2 | -1.042 | [-1.177, -0.907] | 0.0131 |
| AUDUSD@H4 | 1 | 1 | -1.075 | - | - |
| AUDUSD@M30 | 2 | 2 | -0.023 | [-6.293, +6.247] | 0.9852 |
| BTCUSD@H1 | 1 | 1 | +0.944 | - | - |
| BTCUSD@H4 | 13 | 13 | -0.098 | [-0.539, +0.343] | 0.6998 |
| ETHUSD@H1 | 1 | 1 | +0.996 | - | - |
| ETHUSD@H4 | 14 | 14 | +0.340 | [-0.104, +0.784] | 0.1979 |
| ETHUSD@M30 | 4 | 4 | +0.028 | [-1.267, +1.322] | 0.9631 |
| EURUSD@H1 | 2 | 2 | +0.996 | [+0.991, +1.001] | 0.0005 |
| EURUSD@H4 | 2 | 2 | -0.060 | [-6.522, +6.401] | 0.9625 |
| EURUSD@M30 | 5 | 5 | -0.180 | [-1.209, +0.848] | 0.7276 |
| GBPUSD@H1 | 1 | 1 | -0.937 | - | - |
| GBPUSD@H4 | 2 | 2 | -1.013 | [-1.100, -0.926] | 0.0087 |
| GBPUSD@M30 | 9 | 9 | +0.114 | [-0.531, +0.758] | 0.7513 |
| GER40@H1 | 7 | 7 | +0.439 | [-0.284, +1.161] | 0.2826 |
| GER40@H4 | 3 | 3 | +0.327 | [-1.426, +2.080] | 0.6407 |
| GER40@M30 | 14 | 14 | +0.127 | [-0.359, +0.613] | 0.6503 |
| NAS100@H1 | 7 | 7 | +0.109 | [-0.661, +0.879] | 0.7926 |
| NAS100@H4 | 1 | 1 | -1.088 | - | - |
| NAS100@M30 | 4 | 4 | -0.452 | [-1.600, +0.695] | 0.4220 |
| SOLUSD@H1 | 1 | 1 | +1.044 | - | - |
| SOLUSD@H4 | 1 | 1 | +0.969 | - | - |
| SOLUSD@M30 | 1 | 1 | +0.875 | - | - |
| US500@H1 | 6 | 6 | +0.351 | [-0.539, +1.242] | 0.4627 |
| US500@H4 | 1 | 1 | -0.970 | - | - |
| US500@M30 | 5 | 5 | +0.613 | [-0.225, +1.451] | 0.1941 |
| USDCAD@H4 | 2 | 2 | -1.003 | [-1.188, -0.818] | 0.0186 |
| USDCAD@M30 | 4 | 4 | -0.000 | [-1.359, +1.358] | 0.9997 |
| USDJPY@H1 | 2 | 2 | +1.036 | [+1.026, +1.045] | 0.0009 |
| USDJPY@H4 | 1 | 1 | -0.986 | - | - |
| USDJPY@M30 | 3 | 3 | -0.356 | [-2.289, +1.578] | 0.6451 |
| XAGUSD@H4 | 1 | 1 | -1.008 | - | - |
| XAGUSD@M30 | 1 | 1 | -0.973 | - | - |
| XAUUSD@H1 | 1 | 1 | +1.007 | - | - |
| XAUUSD@H4 | 2 | 2 | +0.937 | [+0.682, +1.192] | 0.0274 |
| XAUUSD@M30 | 3 | 3 | +0.356 | [-1.649, +2.361] | 0.6557 |
| XMRUSD@M30 | 1 | 1 | +0.935 | - | - |
| XRPUSD@H1 | 1 | 1 | +1.178 | - | - |
| XRPUSD@H4 | 1 | 1 | +0.958 | - | - |
| XRPUSD@M30 | 3 | 3 | +0.350 | [-1.556, +2.255] | 0.6458 |
| XTIUSD@H1 | 2 | 2 | +0.013 | [-6.444, +6.470] | 0.9918 |
| XTIUSD@M30 | 1 | 1 | -1.039 | - | - |

Target before stop: 54% of events vs 47% baseline (excess +0.068, 90% CI [-0.013, +0.148]).
FDR: p 0.2571, BH q 0.6775 over 195 tests (every formation ever tested, the untested at p = 1).
Detected on 139 bars of 2991351; 139 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 143 trades, E -0.203R, 90% CI [-0.354, -0.052], PF 0.64, total -29.1R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@M30 | 3 | +0.3 | 1.3 | 0 | ok |
| XAUUSD@H1 | 1 | +0.9 | - | 0 | ok |
| XAUUSD@H4 | 2 | +1.9 | - | 0 | ok |
| NAS100@M30 | 4 | -2.1 | 0.331 | 0 | ok |
| NAS100@H1 | 7 | +0.0 | 1.013 | 0 | ok |
| NAS100@H4 | 2 | -2.0 | - | 0 | ok |
| EURUSD@M30 | 5 | -1.5 | 0.555 | 0 | ok |
| EURUSD@H1 | 2 | +1.8 | - | 0 | ok |
| EURUSD@H4 | 2 | -0.1 | 0.938 | 0 | ok |
| GBPUSD@M30 | 9 | +0.3 | 1.066 | 0 | ok |
| GBPUSD@H1 | 1 | -1.0 | - | 0 | ok |
| GBPUSD@H4 | 2 | -2.0 | - | 0 | ok |
| USDJPY@M30 | 3 | -1.3 | 0.416 | 0 | ok |
| USDJPY@H1 | 2 | +1.8 | - | 0 | ok |
| USDJPY@H4 | 1 | -1.1 | - | 0 | ok |
| BTCUSD@M30 | 0 | +0.0 | - | 1 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| BTCUSD@H1 | 1 | -1.4 | - | 1 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| BTCUSD@H4 | 13 | -4.1 | 0.438 | 0 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| XTIUSD@M30 | 1 | -1.1 | - | 0 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |
| XTIUSD@H1 | 2 | -0.2 | 0.764 | 0 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |
| XTIUSD@H4 | 0 | +0.0 | - | 0 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |
| US500@M30 | 5 | +0.6 | 1.276 | 0 | ok |
| US500@H1 | 6 | -0.8 | 0.751 | 0 | ok |
| US500@H4 | 4 | -2.3 | 0.245 | 0 | ok |
| GER40@M30 | 14 | -0.9 | 0.85 | 0 | ok |
| GER40@H1 | 7 | +0.5 | 1.171 | 0 | ok |
| GER40@H4 | 4 | +1.8 | 2.782 | 0 | ok |
| AUDUSD@M30 | 2 | -0.2 | 0.812 | 0 | ok |
| AUDUSD@H1 | 2 | -2.2 | - | 0 | ok |
| AUDUSD@H4 | 1 | -1.0 | - | 0 | ok |
| ETHUSD@M30 | 3 | -3.8 | - | 1 | 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10) |
| ETHUSD@H1 | 0 | +0.0 | - | 1 | 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10) |
| ETHUSD@H4 | 14 | -2.4 | 0.666 | 0 | 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10) |
| SOLUSD@M30 | 1 | +0.2 | - | 0 | 71 of 120 months without bars (2016-04 .. 2022-02); 1 thin months (2022-03) |
| SOLUSD@H1 | 1 | +0.3 | - | 0 | 71 of 120 months without bars (2016-04 .. 2022-02); 1 thin months (2022-03) |
| SOLUSD@H4 | 1 | +0.9 | - | 0 | 71 of 120 months without bars (2016-04 .. 2022-02); 1 thin months (2022-03) |
| USDCAD@M30 | 4 | -0.6 | 0.754 | 0 | ok |
| USDCAD@H1 | 0 | +0.0 | - | 0 | ok |
| USDCAD@H4 | 3 | -1.1 | 0.46 | 0 | ok |
| XAGUSD@M30 | 1 | -1.2 | - | 0 | ok |
| XAGUSD@H1 | 0 | +0.0 | - | 0 | ok |
| XAGUSD@H4 | 1 | -1.1 | - | 0 | ok |
| XMRUSD@M30 | 1 | -0.1 | - | 0 | 104 of 120 months without bars (2016-04 .. 2024-11) |
| XMRUSD@H1 | 0 | +0.0 | - | 0 | 104 of 120 months without bars (2016-04 .. 2024-11) |
| XMRUSD@H4 | 0 | +0.0 | - | 0 | 104 of 120 months without bars (2016-04 .. 2024-11) |
| XRPUSD@M30 | 3 | -3.1 | - | 0 | 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...) |
| XRPUSD@H1 | 1 | -0.5 | - | 0 | 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...) |
| XRPUSD@H4 | 1 | -1.3 | - | 0 | 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...) |

_Run time 1597 s._
