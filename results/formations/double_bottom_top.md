# double_bottom_top · REJECTED

Double bottom / double top with a neckline break (reversal). Claim: with the detected side, 1.5 ATR within 20 bars.
Tracks: XAUUSD, NAS100, EURUSD, GBPUSD, USDJPY, BTCUSD, XTIUSD × H1, H4. Tested 2026-10-06, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: edge +0.07 R (q 0.003) doesn't pay: -0.06R after costs

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.5 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 4273 | 2098 | +0.071 | [+0.040, +0.103] | 0.0002 |
| high | 1453 | 1020 | +0.044 | [-0.011, +0.099] | 0.1845 |
| low | 1510 | 1058 | +0.046 | [-0.008, +0.100] | 0.1606 |
| mid | 1310 | 1000 | +0.131 | [+0.074, +0.188] | 0.0001 |
| long | 2183 | 1442 | +0.065 | [+0.021, +0.109] | 0.0145 |
| short | 2090 | 1398 | +0.078 | [+0.032, +0.123] | 0.0046 |
| 1st half | 2135 | 1109 | +0.081 | [+0.037, +0.126] | 0.0027 |
| 2nd half | 2138 | 989 | +0.062 | [+0.017, +0.107] | 0.0242 |
| BTCUSD@H1 | 418 | 414 | +0.143 | [+0.042, +0.245] | 0.0203 |
| BTCUSD@H4 | 111 | 111 | +0.140 | [-0.057, +0.337] | 0.2422 |
| EURUSD@H1 | 556 | 546 | +0.068 | [-0.019, +0.154] | 0.1972 |
| EURUSD@H4 | 134 | 133 | +0.038 | [-0.138, +0.213] | 0.7235 |
| GBPUSD@H1 | 569 | 562 | +0.070 | [-0.016, +0.155] | 0.1797 |
| GBPUSD@H4 | 117 | 117 | -0.139 | [-0.320, +0.043] | 0.2076 |
| NAS100@H1 | 484 | 468 | +0.079 | [-0.014, +0.171] | 0.1617 |
| NAS100@H4 | 136 | 136 | +0.127 | [-0.051, +0.304] | 0.2402 |
| USDJPY@H1 | 509 | 501 | +0.132 | [+0.041, +0.222] | 0.0166 |
| USDJPY@H4 | 115 | 115 | -0.100 | [-0.286, +0.086] | 0.3747 |
| XAUUSD@H1 | 474 | 471 | +0.078 | [-0.015, +0.171] | 0.1650 |
| XAUUSD@H4 | 121 | 121 | +0.035 | [-0.150, +0.219] | 0.7571 |
| XTIUSD@H1 | 410 | 404 | +0.014 | [-0.089, +0.117] | 0.8253 |
| XTIUSD@H4 | 119 | 119 | +0.049 | [-0.141, +0.239] | 0.6720 |

Target before stop: 42% of events vs 39% baseline (excess +0.029, 90% CI [+0.017, +0.042]).
FDR: p 0.0002, BH q 0.0027 over 120 tests (every formation ever tested, the untested at p = 1).
Detected on 4918 bars of 559060; 4273 events after the no-overlap rule.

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

_Run time 158 s._
