# eia_inventory_shock_reversal_wide · REJECTED

EIA crude inventory shock reversal (widened) (reversal). Claim: against the detected side, 1.0 ATR within 25m.
Tracks: XTIUSD, AUDUSD, BTCUSD, ETHUSD, EURJPY, EURUSD, GBPJPY, GBPUSD, GER40, JP225, NAS100, NZDUSD, SOLUSD, UK100, US500, USDCAD, USDCHF, USDJPY, XAGUSD, XAUUSD, XMRUSD, XNGUSD, XRPUSD × M5. Tested 2026-11-08, period 2016-05 .. 2026-05 (the 6-month holdout untouched).

**Verdict:** rejected: doesn't pay: excess +0.03 R (q 0.953), but as a trade -0.34R after costs, 90% CI top -0.23 < 0 on 251

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 260 | 168 | +0.033 | [-0.088, +0.155] | 0.6496 |
| high | 107 | 77 | +0.098 | [-0.087, +0.283] | 0.3804 |
| low | 69 | 62 | -0.001 | [-0.223, +0.220] | 0.9914 |
| mid | 84 | 69 | -0.020 | [-0.197, +0.157] | 0.8493 |
| long | 140 | 106 | -0.012 | [-0.171, +0.148] | 0.9041 |
| short | 120 | 93 | +0.086 | [-0.077, +0.248] | 0.3823 |
| 1st half | 130 | 83 | +0.083 | [-0.080, +0.246] | 0.3978 |
| 2nd half | 130 | 85 | -0.017 | [-0.197, +0.164] | 0.8794 |
| AUDUSD@M5 | 6 | 6 | +0.342 | [-0.510, +1.194] | 0.4553 |
| BTCUSD@M5 | 12 | 12 | -0.611 | [-1.016, -0.206] | 0.0203 |
| ETHUSD@M5 | 16 | 16 | +0.096 | [-0.320, +0.512] | 0.6927 |
| EURJPY@M5 | 6 | 6 | +0.305 | [-0.551, +1.160] | 0.5053 |
| EURUSD@M5 | 5 | 5 | +0.185 | [-0.856, +1.226] | 0.7236 |
| GBPJPY@M5 | 6 | 6 | -0.007 | [-0.914, +0.900] | 0.9882 |
| GBPUSD@M5 | 9 | 9 | +0.105 | [-0.547, +0.756] | 0.7725 |
| GER40@M5 | 4 | 4 | -0.323 | [-1.433, +0.787] | 0.5428 |
| JP225@M5 | 11 | 11 | -0.103 | [-0.683, +0.478] | 0.7553 |
| NAS100@M5 | 8 | 8 | -0.254 | [-0.947, +0.438] | 0.5091 |
| NZDUSD@M5 | 6 | 6 | +0.336 | [-0.515, +1.188] | 0.4621 |
| SOLUSD@M5 | 6 | 6 | +0.345 | [-0.484, +1.174] | 0.4403 |
| UK100@M5 | 8 | 8 | -0.182 | [-0.848, +0.483] | 0.6196 |
| US500@M5 | 11 | 11 | -0.102 | [-0.673, +0.470] | 0.7535 |
| USDCAD@M5 | 34 | 34 | -0.059 | [-0.352, +0.235] | 0.7370 |
| USDCHF@M5 | 6 | 6 | -0.558 | [-1.224, +0.108] | 0.1519 |
| USDJPY@M5 | 5 | 5 | -0.227 | [-1.274, +0.819] | 0.6675 |
| XAGUSD@M5 | 4 | 4 | -0.076 | [-1.372, +1.220] | 0.8990 |
| XAUUSD@M5 | 5 | 5 | -0.200 | [-1.245, +0.845] | 0.7041 |
| XMRUSD@M5 | 1 | 1 | +0.827 | - | - |
| XNGUSD@M5 | 4 | 4 | +0.757 | [+0.166, +1.349] | 0.0571 |
| XRPUSD@M5 | 9 | 9 | +0.349 | [-0.274, +0.972] | 0.3284 |
| XTIUSD@M5 | 78 | 77 | +0.160 | [-0.027, +0.348] | 0.1582 |

Target before stop: 50% of events vs 44% baseline (excess +0.053, 90% CI [-0.008, +0.115]).
FDR: p 0.6496, BH q 0.9533 over 659 tests (every formation ever tested, the untested at p = 1).
Detected on 260 bars of 16567543; 260 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 251 trades, E -0.339R, 90% CI [-0.447, -0.230], PF 0.46, total -85.0R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XTIUSD@M5 | 78 | -17.1 | 0.602 | 0 | 14 of 120 months without bars (2016-05 .. 2017-06); 1 thin months (2017-07) |
| AUDUSD@M5 | 6 | +0.7 | 1.289 | 0 | ok |
| BTCUSD@M5 | 9 | -7.2 | 0.032 | 3 | 13 of 120 months without bars (2016-05 .. 2017-05); 1 thin months (2017-06) |
| ETHUSD@M5 | 12 | -7.6 | 0.204 | 4 | 16 of 120 months without bars (2016-05 .. 2017-08); 2 thin months (2017-09, 2018-10) |
| EURJPY@M5 | 6 | -1.1 | 0.685 | 0 | ok |
| EURUSD@M5 | 5 | -1.6 | 0.518 | 0 | ok |
| GBPJPY@M5 | 6 | -3.1 | 0.342 | 0 | ok |
| GBPUSD@M5 | 9 | -0.3 | 0.926 | 0 | ok |
| GER40@M5 | 4 | -1.7 | 0.318 | 0 | ok |
| JP225@M5 | 11 | -6.5 | 0.215 | 0 | ok |
| NAS100@M5 | 8 | -2.6 | 0.491 | 0 | ok |
| NZDUSD@M5 | 6 | +0.2 | 1.088 | 0 | ok |
| SOLUSD@M5 | 6 | -5.5 | - | 0 | 70 of 120 months without bars (2016-05 .. 2022-02); 1 thin months (2022-03) |
| UK100@M5 | 8 | -3.4 | 0.363 | 0 | ok |
| US500@M5 | 11 | -4.7 | 0.396 | 0 | ok |
| USDCAD@M5 | 34 | -6.4 | 0.679 | 0 | ok |
| USDCHF@M5 | 6 | -4.3 | 0.171 | 0 | ok |
| USDJPY@M5 | 5 | -1.9 | 0.462 | 0 | ok |
| XAGUSD@M5 | 4 | -2.0 | 0.261 | 0 | ok |
| XAUUSD@M5 | 5 | -1.7 | 0.49 | 0 | ok |
| XMRUSD@M5 | 1 | -0.6 | - | 0 | 103 of 120 months without bars (2016-05 .. 2024-11) |
| XNGUSD@M5 | 3 | -2.7 | - | 1 | 14 of 120 months without bars (2016-05 .. 2017-06); 6 thin months (2017-07, 2018-07, 2019-03, 2019-04 ...) |
| XRPUSD@M5 | 8 | -4.0 | 0.186 | 1 | 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...) |

_Run time 270 s._
