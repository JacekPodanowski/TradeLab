# td_sequential_exhaustion_reversal · REJECTED

TD Sequential 9-13 exhaustion reversal (reversal). Claim: with the detected side, 1.0 ATR within 10 bars.
Tracks: XAUUSD, NAS100, EURUSD, GBPUSD, USDJPY, BTCUSD, XTIUSD × H1, H4. Tested 2026-11-03, period 2016-05 .. 2026-05 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.02 R, 90% CI top +0.00 < 0.1; as a trade -0.14R after costs on 4863

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 4726 | 2228 | -0.021 | [-0.045, +0.003] | 0.1510 |
| high | 1560 | 1058 | -0.007 | [-0.049, +0.034] | 0.7644 |
| low | 1810 | 1217 | -0.047 | [-0.087, -0.008] | 0.0466 |
| mid | 1356 | 1041 | -0.002 | [-0.047, +0.043] | 0.9461 |
| long | 1916 | 1329 | -0.018 | [-0.056, +0.020] | 0.4329 |
| short | 2810 | 1717 | -0.023 | [-0.054, +0.008] | 0.2191 |
| 1st half | 2363 | 1148 | -0.054 | [-0.088, -0.021] | 0.0079 |
| 2nd half | 2363 | 1080 | +0.012 | [-0.022, +0.047] | 0.5628 |
| BTCUSD@H1 | 472 | 472 | -0.061 | [-0.137, +0.016] | 0.1903 |
| BTCUSD@H4 | 119 | 119 | -0.207 | [-0.357, -0.057] | 0.0238 |
| EURUSD@H1 | 558 | 558 | +0.030 | [-0.037, +0.098] | 0.4623 |
| EURUSD@H4 | 124 | 124 | -0.110 | [-0.257, +0.037] | 0.2185 |
| GBPUSD@H1 | 570 | 570 | +0.113 | [+0.046, +0.180] | 0.0059 |
| GBPUSD@H4 | 119 | 119 | +0.055 | [-0.098, +0.208] | 0.5526 |
| NAS100@H1 | 577 | 577 | -0.092 | [-0.159, -0.025] | 0.0248 |
| NAS100@H4 | 143 | 143 | -0.043 | [-0.180, +0.095] | 0.6078 |
| USDJPY@H1 | 599 | 599 | -0.034 | [-0.100, +0.032] | 0.3942 |
| USDJPY@H4 | 140 | 140 | -0.044 | [-0.182, +0.094] | 0.5962 |
| XAUUSD@H1 | 533 | 533 | -0.022 | [-0.092, +0.048] | 0.6087 |
| XAUUSD@H4 | 127 | 127 | -0.141 | [-0.284, +0.002] | 0.1055 |
| XTIUSD@H1 | 528 | 528 | -0.038 | [-0.109, +0.033] | 0.3802 |
| XTIUSD@H4 | 117 | 117 | +0.125 | [-0.026, +0.277] | 0.1729 |

Target before stop: 46% of events vs 47% baseline (excess -0.010, 90% CI [-0.022, +0.002]).
FDR: p 0.1510, BH q 0.5227 over 637 tests (every formation ever tested, the untested at p = 1).
Detected on 4726 bars of 564964; 4726 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 4863 trades, E -0.141R, 90% CI [-0.164, -0.117], PF 0.74, total -685.0R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@H1 | 536 | -63.9 | 0.778 | 0 | ok |
| XAUUSD@H4 | 149 | -26.7 | 0.691 | 0 | ok |
| NAS100@H1 | 576 | -121.9 | 0.631 | 1 | ok |
| NAS100@H4 | 173 | -22.1 | 0.765 | 0 | ok |
| EURUSD@H1 | 556 | -40.7 | 0.856 | 2 | ok |
| EURUSD@H4 | 149 | -20.2 | 0.76 | 1 | ok |
| GBPUSD@H1 | 570 | +15.3 | 1.059 | 0 | ok |
| GBPUSD@H4 | 137 | -3.9 | 0.944 | 0 | ok |
| USDJPY@H1 | 599 | -97.2 | 0.711 | 0 | ok |
| USDJPY@H4 | 162 | -26.4 | 0.713 | 0 | ok |
| BTCUSD@H1 | 465 | -139.5 | 0.526 | 11 | 13 of 120 months without bars (2016-05 .. 2017-05); 1 thin months (2017-06) |
| BTCUSD@H4 | 119 | -44.4 | 0.457 | 0 | 13 of 120 months without bars (2016-05 .. 2017-05); 1 thin months (2017-06) |
| XTIUSD@H1 | 533 | -88.8 | 0.703 | 1 | 14 of 120 months without bars (2016-05 .. 2017-06); 1 thin months (2017-07) |
| XTIUSD@H4 | 139 | -4.7 | 0.933 | 2 | 14 of 120 months without bars (2016-05 .. 2017-06); 1 thin months (2017-07) |

_Run time 73 s._
