# cp_123_trend_change · REJECTED

1-2-3 trend change (chart-pattern catalogue, #31) (reversal). Claim: with the detected side, 1.0 ATR within 1d.
Tracks: XAUUSD, NAS100, EURUSD, GBPUSD, USDJPY, BTCUSD, XTIUSD, US500, GER40 × H1, H4. Tested 2026-10-09, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.02 R, 90% CI top +0.04 < 0.1; as a trade -0.10R after costs on 10787

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 10201 | 2508 | +0.020 | [+0.003, +0.037] | 0.0541 |
| high | 3286 | 1537 | +0.008 | [-0.022, +0.038] | 0.6656 |
| low | 3809 | 1647 | +0.024 | [-0.003, +0.051] | 0.1444 |
| mid | 3106 | 1660 | +0.027 | [-0.003, +0.058] | 0.1398 |
| long | 5326 | 2137 | +0.031 | [+0.007, +0.054] | 0.0353 |
| short | 4875 | 2063 | +0.008 | [-0.017, +0.032] | 0.5956 |
| 1st half | 5100 | 1289 | +0.028 | [+0.004, +0.052] | 0.0550 |
| 2nd half | 5101 | 1219 | +0.011 | [-0.012, +0.035] | 0.4278 |
| BTCUSD@H1 | 849 | 787 | +0.050 | [-0.007, +0.106] | 0.1489 |
| BTCUSD@H4 | 214 | 212 | +0.163 | [+0.064, +0.263] | 0.0074 |
| EURUSD@H1 | 941 | 860 | +0.025 | [-0.028, +0.078] | 0.4361 |
| EURUSD@H4 | 205 | 203 | +0.050 | [-0.059, +0.158] | 0.4501 |
| GBPUSD@H1 | 1011 | 927 | +0.007 | [-0.045, +0.059] | 0.8295 |
| GBPUSD@H4 | 219 | 218 | +0.022 | [-0.083, +0.127] | 0.7278 |
| GER40@H1 | 954 | 888 | -0.038 | [-0.091, +0.016] | 0.2454 |
| GER40@H4 | 208 | 206 | -0.118 | [-0.226, -0.011] | 0.0709 |
| NAS100@H1 | 920 | 858 | -0.001 | [-0.054, +0.053] | 0.9870 |
| NAS100@H4 | 206 | 204 | +0.040 | [-0.068, +0.148] | 0.5427 |
| US500@H1 | 912 | 851 | +0.010 | [-0.044, +0.063] | 0.7642 |
| US500@H4 | 189 | 188 | +0.057 | [-0.056, +0.169] | 0.4064 |
| USDJPY@H1 | 1022 | 941 | +0.034 | [-0.017, +0.085] | 0.2696 |
| USDJPY@H4 | 214 | 211 | +0.058 | [-0.046, +0.162] | 0.3546 |
| XAUUSD@H1 | 930 | 866 | +0.021 | [-0.032, +0.075] | 0.5159 |
| XAUUSD@H4 | 208 | 205 | +0.099 | [-0.009, +0.207] | 0.1302 |
| XTIUSD@H1 | 812 | 746 | +0.038 | [-0.020, +0.096] | 0.2828 |
| XTIUSD@H4 | 187 | 186 | -0.033 | [-0.147, +0.081] | 0.6318 |

Target before stop: 49% of events vs 48% baseline (excess +0.013, 90% CI [+0.004, +0.021]).
FDR: p 0.0541, BH q 0.2704 over 190 tests (every formation ever tested, the untested at p = 1).
Detected on 10398 bars of 721882; 10201 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 10787 trades, E -0.103R, 90% CI [-0.119, -0.086], PF 0.80, total -1108.9R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@H1 | 955 | -89.6 | 0.825 | 1 | ok |
| XAUUSD@H4 | 254 | +9.7 | 1.089 | 0 | ok |
| NAS100@H1 | 950 | -100.8 | 0.799 | 3 | ok |
| NAS100@H4 | 259 | -5.0 | 0.956 | 2 | ok |
| EURUSD@H1 | 961 | -80.7 | 0.843 | 2 | ok |
| EURUSD@H4 | 245 | -0.8 | 0.993 | 0 | ok |
| GBPUSD@H1 | 1052 | -107.2 | 0.813 | 2 | ok |
| GBPUSD@H4 | 270 | -1.1 | 0.991 | 2 | ok |
| USDJPY@H1 | 1047 | -101.6 | 0.819 | 3 | ok |
| USDJPY@H4 | 259 | +4.7 | 1.041 | 0 | ok |
| BTCUSD@H1 | 854 | -167.0 | 0.658 | 16 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| BTCUSD@H4 | 216 | -2.4 | 0.975 | 0 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| XTIUSD@H1 | 840 | -94.6 | 0.79 | 0 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |
| XTIUSD@H4 | 237 | -32.7 | 0.734 | 1 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |
| US500@H1 | 932 | -176.0 | 0.661 | 4 | ok |
| US500@H4 | 230 | -15.9 | 0.849 | 1 | ok |
| GER40@H1 | 977 | -112.2 | 0.786 | 2 | ok |
| GER40@H4 | 249 | -36.0 | 0.722 | 1 | ok |

_Run time 708 s._
