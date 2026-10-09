# v_top_h4_wide · REJECTED

V top on H4 (straight rally, apex, right side retraces 38.2%) (widened) (reversal). Claim: with the detected side, 2.0 ATR within 5d.
Tracks: XAUUSD, NAS100, EURUSD, GBPUSD, USDJPY, BTCUSD, XTIUSD, AUDUSD, ETHUSD, GER40, SOLUSD, US500, USDCAD, XAGUSD, XMRUSD, XRPUSD × H4. Tested 2026-10-09, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: doesn't pay: excess +0.07 R (q 0.245), but as a trade -0.15R after costs, 90% CI top -0.10 < 0 on 2636

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 1697 | 1042 | +0.075 | [+0.011, +0.138] | 0.0527 |
| high | 619 | 464 | +0.078 | [-0.028, +0.183] | 0.2246 |
| low | 557 | 428 | +0.099 | [-0.006, +0.205] | 0.1220 |
| mid | 521 | 400 | +0.045 | [-0.061, +0.150] | 0.4855 |
| short | 1697 | 1042 | +0.075 | [+0.011, +0.138] | 0.0527 |
| 1st half | 848 | 542 | +0.072 | [-0.017, +0.162] | 0.1831 |
| 2nd half | 849 | 500 | +0.077 | [-0.013, +0.168] | 0.1606 |
| AUDUSD@H4 | 123 | 123 | -0.032 | [-0.237, +0.174] | 0.7986 |
| BTCUSD@H4 | 121 | 121 | +0.125 | [-0.095, +0.345] | 0.3482 |
| ETHUSD@H4 | 109 | 109 | +0.300 | [+0.067, +0.533] | 0.0348 |
| EURUSD@H4 | 118 | 118 | +0.021 | [-0.193, +0.236] | 0.8690 |
| GBPUSD@H4 | 112 | 112 | -0.094 | [-0.310, +0.123] | 0.4751 |
| GER40@H4 | 107 | 107 | +0.169 | [-0.063, +0.401] | 0.2299 |
| NAS100@H4 | 120 | 120 | -0.045 | [-0.249, +0.160] | 0.7177 |
| SOLUSD@H4 | 62 | 62 | +0.044 | [-0.261, +0.349] | 0.8112 |
| US500@H4 | 118 | 118 | +0.023 | [-0.188, +0.235] | 0.8560 |
| USDCAD@H4 | 116 | 116 | +0.146 | [-0.072, +0.364] | 0.2684 |
| USDJPY@H4 | 108 | 108 | +0.125 | [-0.101, +0.350] | 0.3601 |
| XAGUSD@H4 | 132 | 132 | -0.055 | [-0.250, +0.139] | 0.6374 |
| XAUUSD@H4 | 123 | 123 | +0.270 | [+0.057, +0.482] | 0.0379 |
| XMRUSD@H4 | 22 | 22 | -0.136 | [-0.605, +0.332] | 0.6218 |
| XRPUSD@H4 | 88 | 88 | +0.039 | [-0.208, +0.285] | 0.7951 |
| XTIUSD@H4 | 118 | 118 | +0.135 | [-0.080, +0.351] | 0.2995 |

Target before stop: 33% of events vs 31% baseline (excess +0.023, 90% CI [+0.002, +0.044]).
FDR: p 0.0527, BH q 0.2450 over 158 tests (every formation ever tested, the untested at p = 1).
Detected on 2597 bars of 235676; 1697 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 2636 trades, E -0.149R, 90% CI [-0.198, -0.099], PF 0.80, total -391.6R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@H4 | 185 | +2.5 | 1.021 | 0 | ok |
| NAS100@H4 | 197 | -38.1 | 0.734 | 1 | ok |
| EURUSD@H4 | 192 | +20.4 | 1.165 | 1 | ok |
| GBPUSD@H4 | 184 | -13.3 | 0.895 | 0 | ok |
| USDJPY@H4 | 175 | -14.9 | 0.881 | 0 | ok |
| BTCUSD@H4 | 151 | -3.6 | 0.965 | 0 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| XTIUSD@H4 | 176 | -25.0 | 0.8 | 0 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |
| AUDUSD@H4 | 210 | -27.8 | 0.814 | 0 | ok |
| ETHUSD@H4 | 142 | -8.8 | 0.912 | 0 | 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10) |
| GER40@H4 | 171 | +4.0 | 1.036 | 0 | ok |
| SOLUSD@H4 | 80 | -30.0 | 0.551 | 2 | 71 of 120 months without bars (2016-04 .. 2022-02); 1 thin months (2022-03) |
| US500@H4 | 199 | -33.5 | 0.769 | 2 | ok |
| USDCAD@H4 | 196 | -37.9 | 0.735 | 0 | ok |
| XAGUSD@H4 | 221 | -84.1 | 0.531 | 2 | ok |
| XMRUSD@H4 | 33 | -21.9 | 0.315 | 0 | 104 of 120 months without bars (2016-04 .. 2024-11) |
| XRPUSD@H4 | 124 | -79.6 | 0.309 | 9 | 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...) |

_Run time 156 s._
