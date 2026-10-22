# nas100_stress_day_peak_fade_wide · REJECTED

NAS100 stress-day afternoon peak fade (widened) (reversal). Claim: against the detected side, 2.0 ATR within 25m.
Tracks: NAS100, AUDUSD, BTCUSD, ETHUSD, EURJPY, EURUSD, GBPJPY, GBPUSD, GER40, JP225, NZDUSD, SOLUSD, UK100, US500, USDCAD, USDCHF, USDJPY, XAGUSD, XAUUSD, XMRUSD, XNGUSD, XRPUSD, XTIUSD × M5. Tested 2026-10-22, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: doesn't pay: excess +0.09 R (q 0.239), but as a trade -0.34R after costs, 90% CI top -0.26 < 0 on 928

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 1153 | 713 | +0.095 | [+0.022, +0.168] | 0.0329 |
| high | 429 | 291 | +0.053 | [-0.061, +0.168] | 0.4441 |
| low | 352 | 268 | +0.138 | [+0.013, +0.263] | 0.0699 |
| mid | 372 | 282 | +0.102 | [-0.021, +0.226] | 0.1735 |
| short | 1153 | 713 | +0.095 | [+0.022, +0.168] | 0.0329 |
| 1st half | 575 | 353 | +0.062 | [-0.044, +0.169] | 0.3334 |
| 2nd half | 578 | 360 | +0.127 | [+0.026, +0.228] | 0.0382 |
| AUDUSD@M5 | 18 | 18 | +0.820 | [+0.374, +1.266] | 0.0053 |
| BTCUSD@M5 | 79 | 79 | +0.289 | [+0.041, +0.536] | 0.0557 |
| ETHUSD@M5 | 72 | 72 | +0.089 | [-0.152, +0.331] | 0.5397 |
| EURJPY@M5 | 12 | 12 | +0.103 | [-0.364, +0.570] | 0.6994 |
| EURUSD@M5 | 2 | 2 | -0.286 | [-4.776, +4.203] | 0.7562 |
| GBPJPY@M5 | 11 | 11 | -0.003 | [-0.519, +0.513] | 0.9921 |
| GBPUSD@M5 | 8 | 8 | -0.575 | [-0.982, -0.168] | 0.0317 |
| GER40@M5 | 73 | 73 | +0.114 | [-0.127, +0.356] | 0.4331 |
| JP225@M5 | 109 | 109 | +0.130 | [-0.076, +0.336] | 0.2975 |
| NAS100@M5 | 120 | 120 | +0.191 | [-0.008, +0.391] | 0.1147 |
| NZDUSD@M5 | 14 | 14 | +0.648 | [+0.093, +1.204] | 0.0593 |
| SOLUSD@M5 | 33 | 33 | -0.223 | [-0.536, +0.091] | 0.2387 |
| UK100@M5 | 40 | 40 | -0.049 | [-0.395, +0.296] | 0.8110 |
| US500@M5 | 81 | 81 | +0.055 | [-0.198, +0.308] | 0.7180 |
| USDCAD@M5 | 4 | 4 | +0.895 | [-0.731, +2.522] | 0.2857 |
| USDCHF@M5 | 5 | 5 | -0.220 | [-1.287, +0.847] | 0.6833 |
| USDJPY@M5 | 7 | 7 | +0.241 | [-0.490, +0.973] | 0.5452 |
| XAGUSD@M5 | 133 | 133 | +0.039 | [-0.116, +0.195] | 0.6778 |
| XAUUSD@M5 | 59 | 59 | -0.189 | [-0.428, +0.050] | 0.1906 |
| XMRUSD@M5 | 14 | 14 | +0.080 | [-0.548, +0.708] | 0.8253 |
| XNGUSD@M5 | 86 | 86 | +0.044 | [-0.112, +0.200] | 0.6369 |
| XRPUSD@M5 | 49 | 49 | +0.036 | [-0.244, +0.317] | 0.8285 |
| XTIUSD@M5 | 124 | 124 | +0.120 | [-0.017, +0.256] | 0.1483 |

Target before stop: 18% of events vs 13% baseline (excess +0.050, 90% CI [+0.027, +0.074]).
FDR: p 0.0329, BH q 0.2391 over 599 tests (every formation ever tested, the untested at p = 1).
Detected on 1153 bars of 16514489; 1153 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 928 trades, E -0.339R, 90% CI [-0.416, -0.262], PF 0.51, total -314.3R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| NAS100@M5 | 120 | +7.8 | 1.12 | 0 | ok |
| AUDUSD@M5 | 18 | +6.8 | 2.105 | 0 | ok |
| BTCUSD@M5 | 71 | -3.1 | 0.925 | 8 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| ETHUSD@M5 | 49 | -17.1 | 0.52 | 23 | 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10) |
| EURJPY@M5 | 12 | -2.5 | 0.525 | 0 | ok |
| EURUSD@M5 | 2 | -0.9 | 0.234 | 0 | ok |
| GBPJPY@M5 | 11 | -5.3 | 0.17 | 0 | ok |
| GBPUSD@M5 | 8 | -6.0 | 0.048 | 0 | ok |
| GER40@M5 | 73 | -15.8 | 0.663 | 0 | ok |
| JP225@M5 | 107 | -43.7 | 0.455 | 2 | ok |
| NZDUSD@M5 | 14 | +3.3 | 1.533 | 0 | ok |
| SOLUSD@M5 | 19 | -21.7 | - | 14 | 71 of 120 months without bars (2016-04 .. 2022-02); 1 thin months (2022-03) |
| UK100@M5 | 40 | -24.2 | 0.264 | 0 | ok |
| US500@M5 | 81 | -19.3 | 0.659 | 0 | ok |
| USDCAD@M5 | 4 | +3.0 | 3.488 | 0 | ok |
| USDCHF@M5 | 5 | -2.4 | 0.35 | 0 | ok |
| USDJPY@M5 | 7 | +0.3 | 1.143 | 0 | ok |
| XAGUSD@M5 | 80 | -76.1 | 0.115 | 53 | ok |
| XAUUSD@M5 | 59 | -22.5 | 0.435 | 0 | ok |
| XMRUSD@M5 | 0 | +0.0 | - | 14 | 104 of 120 months without bars (2016-04 .. 2024-11) |
| XNGUSD@M5 | 14 | -16.1 | 0.012 | 72 | 15 of 120 months without bars (2016-04 .. 2017-06); 6 thin months (2017-07, 2018-07, 2019-03, 2019-04 ...) |
| XRPUSD@M5 | 10 | -7.9 | 0.163 | 39 | 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...) |
| XTIUSD@M5 | 124 | -50.7 | 0.318 | 0 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |

_Run time 315 s._
