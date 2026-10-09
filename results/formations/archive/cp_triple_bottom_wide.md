# cp_triple_bottom_wide · REJECTED

Triple bottom (chart-pattern catalogue, #8) (widened) (reversal). Claim: with the detected side, 1.0 ATR within 2d.
Tracks: XAUUSD, NAS100, EURUSD, GBPUSD, USDJPY, BTCUSD, XTIUSD, US500, GER40, AUDUSD, ETHUSD, SOLUSD, USDCAD, XAGUSD, XMRUSD, XRPUSD × H1, H4. Tested 2026-10-09, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: doesn't pay: excess +0.02 R (q 0.949), but as a trade -0.17R after costs, 90% CI top -0.08 < 0 on 334

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 305 | 285 | +0.016 | [-0.077, +0.109] | 0.7759 |
| high | 97 | 94 | +0.071 | [-0.093, +0.235] | 0.4762 |
| low | 106 | 102 | +0.005 | [-0.154, +0.164] | 0.9600 |
| mid | 102 | 99 | -0.024 | [-0.188, +0.140] | 0.8094 |
| long | 305 | 285 | +0.016 | [-0.077, +0.109] | 0.7759 |
| 1st half | 152 | 148 | -0.033 | [-0.164, +0.099] | 0.6805 |
| 2nd half | 153 | 137 | +0.065 | [-0.069, +0.198] | 0.4234 |
| AUDUSD@H1 | 21 | 21 | -0.008 | [-0.365, +0.348] | 0.9677 |
| AUDUSD@H4 | 5 | 5 | +0.585 | [-0.249, +1.420] | 0.2090 |
| BTCUSD@H1 | 8 | 8 | -0.244 | [-0.947, +0.459] | 0.5318 |
| BTCUSD@H4 | 3 | 3 | +0.192 | [-1.517, +1.902] | 0.7740 |
| ETHUSD@H1 | 15 | 15 | +0.097 | [-0.367, +0.562] | 0.7178 |
| ETHUSD@H4 | 10 | 10 | +0.013 | [-0.539, +0.564] | 0.9676 |
| EURUSD@H1 | 21 | 21 | -0.251 | [-0.622, +0.120] | 0.2574 |
| EURUSD@H4 | 5 | 5 | -0.175 | [-1.208, +0.859] | 0.7369 |
| GBPUSD@H1 | 24 | 24 | -0.223 | [-0.566, +0.119] | 0.2747 |
| GBPUSD@H4 | 4 | 4 | -0.216 | [-1.360, +0.928] | 0.6870 |
| GER40@H1 | 13 | 13 | -0.011 | [-0.500, +0.478] | 0.9693 |
| GER40@H4 | 2 | 2 | +0.215 | [-4.465, +4.894] | 0.8206 |
| NAS100@H1 | 11 | 11 | +0.238 | [-0.318, +0.794] | 0.4555 |
| NAS100@H4 | 1 | 1 | +0.986 | - | - |
| SOLUSD@H1 | 7 | 7 | +0.227 | [-0.570, +1.023] | 0.6001 |
| US500@H1 | 13 | 13 | +0.194 | [-0.312, +0.701] | 0.5066 |
| US500@H4 | 4 | 4 | -0.386 | [-1.483, +0.711] | 0.4680 |
| USDCAD@H1 | 26 | 26 | -0.018 | [-0.357, +0.321] | 0.9281 |
| USDCAD@H4 | 8 | 8 | +0.390 | [-0.218, +0.999] | 0.2639 |
| USDJPY@H1 | 21 | 21 | +0.155 | [-0.217, +0.526] | 0.4809 |
| USDJPY@H4 | 7 | 7 | -0.066 | [-0.810, +0.677] | 0.8677 |
| XAGUSD@H1 | 19 | 19 | +0.068 | [-0.342, +0.479] | 0.7759 |
| XAGUSD@H4 | 1 | 1 | -1.007 | - | - |
| XAUUSD@H1 | 13 | 13 | +0.199 | [-0.302, +0.701] | 0.4927 |
| XAUUSD@H4 | 7 | 7 | +0.338 | [-0.407, +1.083] | 0.4122 |
| XMRUSD@H1 | 4 | 4 | -0.128 | [-1.340, +1.083] | 0.8192 |
| XMRUSD@H4 | 1 | 1 | +1.031 | - | - |
| XRPUSD@H1 | 16 | 16 | -0.448 | [-0.849, -0.047] | 0.0692 |
| XRPUSD@H4 | 6 | 6 | +0.046 | [-0.865, +0.957] | 0.9232 |
| XTIUSD@H1 | 7 | 7 | +0.818 | [+0.470, +1.166] | 0.0038 |
| XTIUSD@H4 | 2 | 2 | -1.085 | [-1.265, -0.905] | 0.0167 |

Target before stop: 48% of events vs 48% baseline (excess +0.008, 90% CI [-0.039, +0.056]).
FDR: p 0.7759, BH q 0.9488 over 203 tests (every formation ever tested, the untested at p = 1).
Detected on 327 bars of 1157014; 305 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 334 trades, E -0.175R, 90% CI [-0.266, -0.084], PF 0.68, total -58.4R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@H1 | 13 | +1.8 | 1.344 | 0 | ok |
| XAUUSD@H4 | 8 | +3.2 | 2.568 | 0 | ok |
| NAS100@H1 | 12 | +0.5 | 1.095 | 0 | ok |
| NAS100@H4 | 3 | +2.9 | - | 0 | ok |
| EURUSD@H1 | 22 | -8.7 | 0.43 | 0 | ok |
| EURUSD@H4 | 7 | -3.3 | 0.361 | 0 | ok |
| GBPUSD@H1 | 24 | -8.3 | 0.499 | 0 | ok |
| GBPUSD@H4 | 5 | -3.2 | 0.221 | 0 | ok |
| USDJPY@H1 | 21 | +2.1 | 1.245 | 0 | ok |
| USDJPY@H4 | 7 | -2.4 | 0.441 | 0 | ok |
| BTCUSD@H1 | 8 | -2.9 | 0.439 | 0 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| BTCUSD@H4 | 3 | +0.4 | 1.345 | 0 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| XTIUSD@H1 | 9 | +4.0 | 2.919 | 0 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |
| XTIUSD@H4 | 3 | -3.1 | - | 0 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |
| US500@H1 | 14 | +0.6 | 1.112 | 0 | ok |
| US500@H4 | 5 | -1.5 | 0.532 | 0 | ok |
| GER40@H1 | 14 | -3.9 | 0.57 | 0 | ok |
| GER40@H4 | 3 | -0.4 | 0.696 | 0 | ok |
| AUDUSD@H1 | 22 | -5.5 | 0.616 | 0 | ok |
| AUDUSD@H4 | 8 | +2.8 | 2.377 | 0 | ok |
| ETHUSD@H1 | 17 | -0.0 | 0.998 | 0 | 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10) |
| ETHUSD@H4 | 11 | -0.4 | 0.92 | 0 | 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10) |
| SOLUSD@H1 | 7 | -2.0 | 0.424 | 0 | 71 of 120 months without bars (2016-04 .. 2022-02); 1 thin months (2022-03) |
| SOLUSD@H4 | 0 | +0.0 | - | 0 | 71 of 120 months without bars (2016-04 .. 2022-02); 1 thin months (2022-03) |
| USDCAD@H1 | 30 | -3.7 | 0.796 | 1 | ok |
| USDCAD@H4 | 9 | +3.4 | 2.642 | 0 | ok |
| XAGUSD@H1 | 21 | -9.8 | 0.233 | 0 | ok |
| XAGUSD@H4 | 1 | -1.1 | - | 0 | ok |
| XMRUSD@H1 | 4 | -2.3 | 0.046 | 0 | 104 of 120 months without bars (2016-04 .. 2024-11) |
| XMRUSD@H4 | 1 | +0.2 | - | 0 | 104 of 120 months without bars (2016-04 .. 2024-11) |
| XRPUSD@H1 | 16 | -15.2 | 0.013 | 0 | 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...) |
| XRPUSD@H4 | 6 | -2.4 | 0.336 | 0 | 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...) |

_Run time 486 s._
