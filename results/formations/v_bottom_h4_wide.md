# v_bottom_h4_wide · REJECTED

V bottom on H4 (straight decline, apex, right side retraces 38.2%) (widened) (reversal). Claim: with the detected side, 2.0 ATR within 5d.
Tracks: XAUUSD, NAS100, EURUSD, GBPUSD, USDJPY, BTCUSD, XTIUSD, AUDUSD, ETHUSD, GER40, SOLUSD, US500, USDCAD, XAGUSD, XMRUSD, XRPUSD × H4. Tested 2026-10-09, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.03 R, 90% CI top +0.09 < 0.1; as a trade -0.08R after costs on 2417

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 1576 | 974 | +0.027 | [-0.039, +0.093] | 0.5018 |
| high | 661 | 430 | -0.025 | [-0.125, +0.076] | 0.6862 |
| low | 473 | 378 | +0.103 | [-0.011, +0.217] | 0.1382 |
| mid | 442 | 381 | +0.023 | [-0.095, +0.141] | 0.7479 |
| long | 1576 | 974 | +0.027 | [-0.039, +0.093] | 0.5018 |
| 1st half | 788 | 515 | +0.073 | [-0.021, +0.167] | 0.2012 |
| 2nd half | 788 | 460 | -0.019 | [-0.112, +0.074] | 0.7382 |
| AUDUSD@H4 | 111 | 111 | +0.147 | [-0.081, +0.375] | 0.2881 |
| BTCUSD@H4 | 108 | 108 | +0.146 | [-0.092, +0.384] | 0.3098 |
| ETHUSD@H4 | 99 | 99 | +0.033 | [-0.204, +0.270] | 0.8157 |
| EURUSD@H4 | 123 | 123 | -0.101 | [-0.302, +0.100] | 0.4055 |
| GBPUSD@H4 | 128 | 128 | +0.077 | [-0.134, +0.288] | 0.5474 |
| GER40@H4 | 116 | 116 | +0.083 | [-0.141, +0.306] | 0.5402 |
| NAS100@H4 | 99 | 99 | +0.008 | [-0.230, +0.247] | 0.9535 |
| SOLUSD@H4 | 61 | 61 | -0.066 | [-0.357, +0.226] | 0.7071 |
| US500@H4 | 105 | 105 | -0.049 | [-0.276, +0.179] | 0.7216 |
| USDCAD@H4 | 114 | 114 | +0.082 | [-0.144, +0.308] | 0.5483 |
| USDJPY@H4 | 107 | 107 | +0.106 | [-0.121, +0.332] | 0.4395 |
| XAGUSD@H4 | 108 | 108 | +0.023 | [-0.197, +0.242] | 0.8650 |
| XAUUSD@H4 | 104 | 104 | -0.011 | [-0.241, +0.218] | 0.9339 |
| XMRUSD@H4 | 14 | 14 | -0.511 | [-1.119, +0.097] | 0.1605 |
| XRPUSD@H4 | 93 | 93 | -0.017 | [-0.252, +0.218] | 0.9024 |
| XTIUSD@H4 | 86 | 86 | -0.053 | [-0.306, +0.199] | 0.7259 |

Target before stop: 34% of events vs 33% baseline (excess +0.008, 90% CI [-0.014, +0.030]).
FDR: p 0.5018, BH q 0.8142 over 158 tests (every formation ever tested, the untested at p = 1).
Detected on 2413 bars of 235676; 1576 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 2417 trades, E -0.084R, 90% CI [-0.136, -0.032], PF 0.88, total -203.0R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@H4 | 144 | +11.5 | 1.126 | 0 | ok |
| NAS100@H4 | 176 | -18.4 | 0.848 | 1 | ok |
| EURUSD@H4 | 193 | -5.9 | 0.955 | 0 | ok |
| GBPUSD@H4 | 208 | -25.5 | 0.829 | 0 | ok |
| USDJPY@H4 | 164 | +15.6 | 1.156 | 0 | ok |
| BTCUSD@H4 | 144 | -14.8 | 0.851 | 0 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| XTIUSD@H4 | 129 | -4.3 | 0.949 | 0 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |
| AUDUSD@H4 | 186 | +9.7 | 1.079 | 1 | ok |
| ETHUSD@H4 | 133 | -20.8 | 0.774 | 0 | 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10) |
| GER40@H4 | 187 | -3.2 | 0.974 | 0 | ok |
| SOLUSD@H4 | 87 | -49.0 | 0.312 | 0 | 71 of 120 months without bars (2016-04 .. 2022-02); 1 thin months (2022-03) |
| US500@H4 | 187 | -2.3 | 0.98 | 1 | ok |
| USDCAD@H4 | 180 | +14.4 | 1.122 | 1 | ok |
| XAGUSD@H4 | 162 | -42.7 | 0.616 | 0 | ok |
| XMRUSD@H4 | 23 | -14.0 | 0.287 | 0 | 104 of 120 months without bars (2016-04 .. 2024-11) |
| XRPUSD@H4 | 114 | -53.4 | 0.391 | 1 | 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...) |

_Run time 156 s._
