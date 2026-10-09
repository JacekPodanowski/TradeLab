# cp_head_and_shoulders_bottom_wide · REJECTED

Head-and-shoulders bottom (chart-pattern catalogue, #2) (widened) (reversal). Claim: with the detected side, 1.0 ATR within 2d.
Tracks: XAUUSD, NAS100, EURUSD, GBPUSD, USDJPY, BTCUSD, XTIUSD, US500, GER40, AUDUSD, ETHUSD, SOLUSD, USDCAD, XAGUSD, XMRUSD, XRPUSD × H1, H4. Tested 2026-10-09, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: doesn't pay: excess +0.07 R (q 0.451), but as a trade -0.12R after costs, 90% CI top -0.05 < 0 on 665

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 605 | 500 | +0.067 | [-0.003, +0.137] | 0.1146 |
| high | 210 | 186 | +0.040 | [-0.074, +0.155] | 0.5622 |
| low | 195 | 179 | +0.131 | [+0.008, +0.254] | 0.0801 |
| mid | 200 | 182 | +0.033 | [-0.089, +0.156] | 0.6544 |
| long | 605 | 500 | +0.067 | [-0.003, +0.137] | 0.1146 |
| 1st half | 302 | 267 | +0.134 | [+0.038, +0.229] | 0.0213 |
| 2nd half | 303 | 233 | +0.001 | [-0.102, +0.104] | 0.9877 |
| AUDUSD@H1 | 32 | 32 | +0.224 | [-0.058, +0.507] | 0.1872 |
| AUDUSD@H4 | 8 | 8 | +0.243 | [-0.448, +0.935] | 0.5264 |
| BTCUSD@H1 | 32 | 32 | +0.139 | [-0.165, +0.443] | 0.4430 |
| BTCUSD@H4 | 15 | 15 | +0.071 | [-0.404, +0.545] | 0.7973 |
| ETHUSD@H1 | 23 | 23 | +0.058 | [-0.305, +0.421] | 0.7873 |
| ETHUSD@H4 | 10 | 10 | +0.228 | [-0.357, +0.813] | 0.4937 |
| EURUSD@H1 | 35 | 35 | +0.198 | [-0.087, +0.484] | 0.2486 |
| EURUSD@H4 | 7 | 7 | +0.423 | [-0.292, +1.138] | 0.2944 |
| GBPUSD@H1 | 30 | 30 | +0.133 | [-0.179, +0.444] | 0.4757 |
| GBPUSD@H4 | 10 | 10 | -0.203 | [-0.814, +0.408] | 0.5584 |
| GER40@H1 | 34 | 34 | +0.109 | [-0.183, +0.401] | 0.5316 |
| GER40@H4 | 8 | 8 | -0.541 | [-1.175, +0.093] | 0.1502 |
| NAS100@H1 | 39 | 39 | +0.098 | [-0.160, +0.356] | 0.5269 |
| NAS100@H4 | 5 | 5 | -0.266 | [-1.311, +0.780] | 0.6168 |
| SOLUSD@H1 | 23 | 23 | +0.044 | [-0.327, +0.414] | 0.8417 |
| SOLUSD@H4 | 6 | 6 | +0.090 | [-0.818, +0.999] | 0.8490 |
| US500@H1 | 34 | 34 | +0.058 | [-0.231, +0.347] | 0.7359 |
| US500@H4 | 9 | 9 | +0.305 | [-0.316, +0.926] | 0.3883 |
| USDCAD@H1 | 39 | 39 | -0.124 | [-0.390, +0.142] | 0.4374 |
| USDCAD@H4 | 10 | 10 | -0.026 | [-0.630, +0.579] | 0.9400 |
| USDJPY@H1 | 32 | 32 | -0.079 | [-0.377, +0.219] | 0.6547 |
| USDJPY@H4 | 5 | 5 | -0.620 | [-1.478, +0.237] | 0.1980 |
| XAGUSD@H1 | 32 | 32 | +0.039 | [-0.262, +0.340] | 0.8273 |
| XAGUSD@H4 | 12 | 12 | -0.128 | [-0.642, +0.387] | 0.6646 |
| XAUUSD@H1 | 31 | 31 | +0.168 | [-0.131, +0.467] | 0.3486 |
| XAUUSD@H4 | 8 | 8 | -0.162 | [-0.842, +0.518] | 0.6648 |
| XMRUSD@H1 | 3 | 3 | -0.893 | [-1.051, -0.735] | 0.0036 |
| XRPUSD@H1 | 27 | 27 | +0.023 | [-0.314, +0.359] | 0.9097 |
| XRPUSD@H4 | 6 | 6 | +0.387 | [-0.441, +1.216] | 0.3894 |
| XTIUSD@H1 | 36 | 36 | +0.223 | [-0.057, +0.503] | 0.1865 |
| XTIUSD@H4 | 4 | 4 | +0.316 | [-0.822, +1.455] | 0.5601 |

Target before stop: 52% of events vs 48% baseline (excess +0.038, 90% CI [+0.003, +0.074]).
FDR: p 0.1146, BH q 0.4514 over 199 tests (every formation ever tested, the untested at p = 1).
Detected on 653 bars of 1157014; 605 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 665 trades, E -0.116R, 90% CI [-0.176, -0.055], PF 0.77, total -76.9R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@H1 | 36 | -2.1 | 0.877 | 0 | ok |
| XAUUSD@H4 | 9 | -0.9 | 0.8 | 0 | ok |
| NAS100@H1 | 40 | +1.6 | 1.093 | 0 | ok |
| NAS100@H4 | 6 | -0.5 | 0.836 | 0 | ok |
| EURUSD@H1 | 38 | +5.1 | 1.319 | 0 | ok |
| EURUSD@H4 | 8 | +2.5 | 1.914 | 0 | ok |
| GBPUSD@H1 | 32 | +1.4 | 1.097 | 0 | ok |
| GBPUSD@H4 | 11 | -2.2 | 0.65 | 0 | ok |
| USDJPY@H1 | 35 | -6.4 | 0.689 | 0 | ok |
| USDJPY@H4 | 9 | -5.4 | 0.26 | 0 | ok |
| BTCUSD@H1 | 33 | -3.6 | 0.781 | 0 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| BTCUSD@H4 | 15 | -1.2 | 0.838 | 0 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| XTIUSD@H1 | 44 | -2.2 | 0.897 | 0 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |
| XTIUSD@H4 | 5 | -0.3 | 0.872 | 0 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |
| US500@H1 | 36 | -2.7 | 0.836 | 0 | ok |
| US500@H4 | 11 | +4.2 | 2.361 | 0 | ok |
| GER40@H1 | 35 | +0.3 | 1.02 | 0 | ok |
| GER40@H4 | 10 | -4.3 | 0.396 | 0 | ok |
| AUDUSD@H1 | 35 | +0.8 | 1.046 | 0 | ok |
| AUDUSD@H4 | 11 | +1.5 | 1.372 | 0 | ok |
| ETHUSD@H1 | 25 | -6.0 | 0.558 | 0 | 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10) |
| ETHUSD@H4 | 10 | -0.0 | 0.994 | 0 | 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10) |
| SOLUSD@H1 | 23 | -12.3 | 0.201 | 0 | 71 of 120 months without bars (2016-04 .. 2022-02); 1 thin months (2022-03) |
| SOLUSD@H4 | 6 | -1.8 | 0.462 | 0 | 71 of 120 months without bars (2016-04 .. 2022-02); 1 thin months (2022-03) |
| USDCAD@H1 | 39 | -9.0 | 0.624 | 0 | ok |
| USDCAD@H4 | 13 | +1.7 | 1.323 | 0 | ok |
| XAGUSD@H1 | 34 | -8.2 | 0.526 | 0 | ok |
| XAGUSD@H4 | 15 | -1.6 | 0.766 | 0 | ok |
| XMRUSD@H1 | 3 | -2.6 | - | 0 | 104 of 120 months without bars (2016-04 .. 2024-11) |
| XMRUSD@H4 | 0 | +0.0 | - | 0 | 104 of 120 months without bars (2016-04 .. 2024-11) |
| XRPUSD@H1 | 31 | -19.5 | 0.138 | 0 | 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...) |
| XRPUSD@H4 | 7 | -3.1 | 0.17 | 0 | 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...) |

_Run time 621 s._
