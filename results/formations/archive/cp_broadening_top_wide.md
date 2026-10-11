# cp_broadening_top_wide · NEEDS_MORE_DATA

Broadening top (megaphone) after an uptrend (chart-pattern catalogue, #13) (widened) (reversal). Claim: with the detected side, 1.0 ATR within 1d.
Tracks: XAUUSD, NAS100, EURUSD, GBPUSD, USDJPY, BTCUSD, XTIUSD, US500, GER40, AUDUSD, ETHUSD, SOLUSD, USDCAD, XAGUSD, XMRUSD, XRPUSD × M30, H1, H4. Tested 2026-10-09, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** needs_more_data: inconclusive: excess +0.07 R, q 0.719; as a trade -0.10R after costs on 229

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 222 | 193 | +0.074 | [-0.039, +0.188] | 0.2798 |
| high | 113 | 97 | +0.100 | [-0.056, +0.257] | 0.2883 |
| low | 50 | 48 | +0.040 | [-0.191, +0.271] | 0.7742 |
| mid | 59 | 57 | +0.054 | [-0.168, +0.277] | 0.6848 |
| short | 222 | 193 | +0.074 | [-0.039, +0.188] | 0.2798 |
| 1st half | 111 | 98 | +0.124 | [-0.040, +0.289] | 0.2118 |
| 2nd half | 111 | 95 | +0.025 | [-0.133, +0.182] | 0.7969 |
| AUDUSD@H1 | 4 | 4 | -0.489 | [-1.715, +0.738] | 0.4174 |
| AUDUSD@M30 | 8 | 8 | +0.261 | [-0.414, +0.936] | 0.4882 |
| BTCUSD@H1 | 4 | 4 | +0.478 | [-0.699, +1.655] | 0.4096 |
| BTCUSD@M30 | 1 | 1 | -0.337 | - | - |
| ETHUSD@H1 | 2 | 2 | -0.057 | [-6.685, +6.571] | 0.9655 |
| ETHUSD@M30 | 2 | 2 | +0.977 | [+0.915, +1.038] | 0.0064 |
| EURUSD@H1 | 2 | 2 | -0.025 | [-6.243, +6.192] | 0.9836 |
| EURUSD@H4 | 1 | 1 | -1.069 | - | - |
| EURUSD@M30 | 23 | 23 | +0.136 | [-0.231, +0.503] | 0.5309 |
| GBPUSD@H1 | 1 | 1 | +1.018 | - | - |
| GBPUSD@H4 | 1 | 1 | +0.955 | - | - |
| GBPUSD@M30 | 23 | 23 | +0.267 | [-0.078, +0.613] | 0.1977 |
| GER40@H1 | 2 | 2 | -0.012 | [-6.008, +5.985] | 0.9922 |
| GER40@M30 | 10 | 10 | +0.219 | [-0.382, +0.820] | 0.5214 |
| NAS100@H1 | 8 | 8 | -0.233 | [-0.924, +0.458] | 0.5433 |
| NAS100@H4 | 1 | 1 | +0.983 | - | - |
| NAS100@M30 | 19 | 19 | +0.001 | [-0.404, +0.406] | 0.9971 |
| SOLUSD@M30 | 4 | 4 | +0.948 | [+0.933, +0.963] | 0.0000 |
| US500@H1 | 5 | 5 | +0.644 | [-0.193, +1.481] | 0.1764 |
| US500@H4 | 1 | 1 | +1.068 | - | - |
| US500@M30 | 17 | 17 | +0.100 | [-0.345, +0.545] | 0.7002 |
| USDCAD@H1 | 2 | 2 | -0.903 | [-1.105, -0.702] | 0.0225 |
| USDCAD@H4 | 1 | 1 | +1.128 | - | - |
| USDCAD@M30 | 11 | 11 | -0.484 | [-1.001, +0.034] | 0.1210 |
| USDJPY@H1 | 6 | 6 | +0.350 | [-0.497, +1.196] | 0.4430 |
| USDJPY@M30 | 9 | 9 | -0.439 | [-0.991, +0.114] | 0.1784 |
| XAGUSD@H1 | 5 | 5 | -0.606 | [-1.454, +0.243] | 0.2027 |
| XAGUSD@H4 | 1 | 1 | +0.948 | - | - |
| XAGUSD@M30 | 11 | 11 | -0.480 | [-0.989, +0.028] | 0.1178 |
| XAUUSD@H1 | 3 | 3 | +0.341 | [-1.649, +2.330] | 0.6664 |
| XAUUSD@M30 | 17 | 17 | -0.222 | [-0.630, +0.186] | 0.3562 |
| XRPUSD@H1 | 2 | 2 | -0.071 | [-6.407, +6.264] | 0.9548 |
| XRPUSD@H4 | 1 | 1 | -0.817 | - | - |
| XRPUSD@M30 | 1 | 1 | +1.075 | - | - |
| XTIUSD@H1 | 2 | 2 | +0.973 | [+0.879, +1.066] | 0.0097 |
| XTIUSD@M30 | 11 | 11 | +0.699 | [+0.319, +1.079] | 0.0076 |

Target before stop: 52% of events vs 48% baseline (excess +0.046, 90% CI [-0.012, +0.103]).
FDR: p 0.2798, BH q 0.7194 over 198 tests (every formation ever tested, the untested at p = 1).
Detected on 236 bars of 2991351; 222 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 229 trades, E -0.098R, 90% CI [-0.209, +0.014], PF 0.82, total -22.4R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@M30 | 19 | -4.0 | 0.656 | 0 | ok |
| XAUUSD@H1 | 3 | +0.9 | 1.885 | 0 | ok |
| XAUUSD@H4 | 0 | +0.0 | - | 0 | ok |
| NAS100@M30 | 19 | -6.7 | 0.467 | 0 | ok |
| NAS100@H1 | 8 | -0.6 | 0.861 | 0 | ok |
| NAS100@H4 | 1 | +1.0 | - | 0 | ok |
| EURUSD@M30 | 27 | +0.6 | 1.046 | 0 | ok |
| EURUSD@H1 | 2 | -0.1 | 0.907 | 0 | ok |
| EURUSD@H4 | 2 | -0.6 | 0.39 | 0 | ok |
| GBPUSD@M30 | 23 | +4.8 | 1.561 | 0 | ok |
| GBPUSD@H1 | 1 | +1.0 | - | 0 | ok |
| GBPUSD@H4 | 1 | +1.0 | - | 0 | ok |
| USDJPY@M30 | 9 | -5.3 | 0.251 | 0 | ok |
| USDJPY@H1 | 6 | +1.6 | 1.778 | 0 | ok |
| USDJPY@H4 | 0 | +0.0 | - | 0 | ok |
| BTCUSD@M30 | 1 | -1.1 | - | 0 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| BTCUSD@H1 | 3 | +0.9 | 1.927 | 1 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| BTCUSD@H4 | 0 | +0.0 | - | 0 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| XTIUSD@M30 | 11 | +5.9 | 3.796 | 0 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |
| XTIUSD@H1 | 2 | -0.3 | 0.714 | 0 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |
| XTIUSD@H4 | 1 | +1.0 | - | 0 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |
| US500@M30 | 17 | -5.9 | 0.48 | 1 | ok |
| US500@H1 | 5 | +1.7 | 2.669 | 0 | ok |
| US500@H4 | 2 | +0.1 | 1.08 | 0 | ok |
| GER40@M30 | 11 | +2.6 | 1.646 | 0 | ok |
| GER40@H1 | 2 | +0.0 | 1.024 | 0 | ok |
| GER40@H4 | 0 | +0.0 | - | 0 | ok |
| AUDUSD@M30 | 8 | +1.9 | 1.58 | 0 | ok |
| AUDUSD@H1 | 4 | -2.3 | 0.287 | 0 | ok |
| AUDUSD@H4 | 0 | +0.0 | - | 0 | ok |
| ETHUSD@M30 | 1 | +1.0 | - | 1 | 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10) |
| ETHUSD@H1 | 2 | -0.0 | 0.964 | 0 | 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10) |
| ETHUSD@H4 | 0 | +0.0 | - | 0 | 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10) |
| SOLUSD@M30 | 4 | -3.0 | 0.216 | 0 | 71 of 120 months without bars (2016-04 .. 2022-02); 1 thin months (2022-03) |
| SOLUSD@H1 | 0 | +0.0 | - | 0 | 71 of 120 months without bars (2016-04 .. 2022-02); 1 thin months (2022-03) |
| SOLUSD@H4 | 0 | +0.0 | - | 0 | 71 of 120 months without bars (2016-04 .. 2022-02); 1 thin months (2022-03) |
| USDCAD@M30 | 11 | -6.2 | 0.308 | 0 | ok |
| USDCAD@H1 | 2 | -2.2 | - | 0 | ok |
| USDCAD@H4 | 1 | +0.9 | - | 0 | ok |
| XAGUSD@M30 | 11 | -9.0 | 0.161 | 0 | ok |
| XAGUSD@H1 | 5 | -3.5 | 0.207 | 0 | ok |
| XAGUSD@H4 | 1 | +0.9 | - | 0 | ok |
| XMRUSD@M30 | 0 | +0.0 | - | 0 | 104 of 120 months without bars (2016-04 .. 2024-11) |
| XMRUSD@H1 | 0 | +0.0 | - | 0 | 104 of 120 months without bars (2016-04 .. 2024-11) |
| XMRUSD@H4 | 0 | +0.0 | - | 0 | 104 of 120 months without bars (2016-04 .. 2024-11) |
| XRPUSD@M30 | 1 | +0.7 | - | 0 | 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...) |
| XRPUSD@H1 | 1 | +0.9 | - | 1 | 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...) |
| XRPUSD@H4 | 1 | -1.1 | - | 0 | 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...) |

_Run time 1455 s._
