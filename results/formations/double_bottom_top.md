# double_bottom_top · REJECTED

Double bottom / double top with a neckline break (reversal). Claim: with the detected side, 1.5 ATR within 20 bars.
Tracks: XAUUSD, NAS100, EURUSD, GBPUSD, USDJPY, BTCUSD, XTIUSD × H1, H4. Tested 2026-10-06, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: edge +0.07 R (q 0.002) doesn't pay: -0.06R after costs

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.5 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 4273 | 2098 | +0.073 | [+0.041, +0.105] | 0.0001 |
| high | 1453 | 1020 | +0.046 | [-0.009, +0.101] | 0.1660 |
| low | 1510 | 1058 | +0.048 | [-0.005, +0.102] | 0.1370 |
| mid | 1310 | 1000 | +0.131 | [+0.074, +0.188] | 0.0001 |
| long | 2183 | 1442 | +0.068 | [+0.024, +0.112] | 0.0113 |
| short | 2090 | 1398 | +0.078 | [+0.033, +0.123] | 0.0042 |
| 1st half | 2135 | 1109 | +0.084 | [+0.040, +0.129] | 0.0019 |
| 2nd half | 2138 | 989 | +0.062 | [+0.017, +0.107] | 0.0233 |
| BTCUSD@H1 | 418 | 414 | +0.139 | [+0.038, +0.240] | 0.0243 |
| BTCUSD@H4 | 111 | 111 | +0.148 | [-0.050, +0.345] | 0.2170 |
| EURUSD@H1 | 556 | 546 | +0.077 | [-0.010, +0.163] | 0.1440 |
| EURUSD@H4 | 134 | 133 | +0.032 | [-0.143, +0.207] | 0.7636 |
| GBPUSD@H1 | 569 | 562 | +0.077 | [-0.008, +0.163] | 0.1368 |
| GBPUSD@H4 | 117 | 117 | -0.130 | [-0.312, +0.051] | 0.2362 |
| NAS100@H1 | 484 | 468 | +0.074 | [-0.018, +0.166] | 0.1875 |
| NAS100@H4 | 136 | 136 | +0.123 | [-0.055, +0.300] | 0.2542 |
| USDJPY@H1 | 509 | 501 | +0.133 | [+0.043, +0.223] | 0.0153 |
| USDJPY@H4 | 115 | 115 | -0.112 | [-0.297, +0.073] | 0.3177 |
| XAUUSD@H1 | 474 | 471 | +0.086 | [-0.007, +0.179] | 0.1293 |
| XAUUSD@H4 | 121 | 121 | +0.047 | [-0.137, +0.231] | 0.6734 |
| XTIUSD@H1 | 410 | 404 | +0.005 | [-0.098, +0.108] | 0.9365 |
| XTIUSD@H4 | 119 | 119 | +0.054 | [-0.136, +0.244] | 0.6390 |

Target before stop: 42% of events vs 39% baseline (excess +0.030, 90% CI [+0.017, +0.042]).
FDR: p 0.0001, BH q 0.0021 over 104 tests (every formation ever tested, the untested at p = 1).
Detected on 4918 bars of 545588; 4273 events after the no-overlap rule.

## Mini-backtest

The claim as a trade (1-ATR stop, target 1.5 ATR, closed at the horizon), after costs: 4835 trades, E -0.058R, 90% CI [-0.087, -0.029], PF 0.91, total -279.5R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@H1 | 517 | -17.6 | 0.943 | 1 | ok |
| XAUUSD@H4 | 156 | -11.6 | 0.882 | 0 | ok |
| NAS100@H1 | 544 | -12.6 | 0.961 | 0 | ok |
| NAS100@H4 | 180 | +29.1 | 1.306 | 0 | ok |
| EURUSD@H1 | 609 | -36.4 | 0.905 | 2 | ok |
| EURUSD@H4 | 162 | +8.2 | 1.087 | 0 | ok |
| GBPUSD@H1 | 628 | -26.6 | 0.932 | 0 | ok |
| GBPUSD@H4 | 152 | -45.5 | 0.587 | 0 | ok |
| USDJPY@H1 | 556 | -4.2 | 0.987 | 2 | ok |
| USDJPY@H4 | 141 | -22.7 | 0.759 | 0 | ok |
| BTCUSD@H1 | 455 | -65.2 | 0.778 | 6 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| BTCUSD@H4 | 118 | -3.0 | 0.958 | 0 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| XTIUSD@H1 | 462 | -66.6 | 0.776 | 0 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |
| XTIUSD@H4 | 155 | -4.9 | 0.948 | 0 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |

_Run time 3619 s._
