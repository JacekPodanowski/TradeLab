# morning_evening_star · REJECTED

Morning star / evening star (reversal). Claim: with the detected side, 1.0 ATR within 8 bars.
Tracks: XAUUSD, NAS100, EURUSD, GBPUSD, USDJPY, BTCUSD, XTIUSD × H1, H4. Tested 2026-10-12, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.00 R, 90% CI top +0.02 < 0.1; as a trade -0.12R after costs on 5672

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 5431 | 2283 | +0.001 | [-0.021, +0.023] | 0.9511 |
| high | 1752 | 1145 | +0.006 | [-0.033, +0.045] | 0.8044 |
| low | 2133 | 1285 | -0.014 | [-0.049, +0.021] | 0.5171 |
| mid | 1546 | 1137 | +0.015 | [-0.025, +0.056] | 0.5351 |
| long | 2677 | 1715 | -0.003 | [-0.034, +0.029] | 0.8871 |
| short | 2754 | 1703 | +0.004 | [-0.027, +0.035] | 0.8190 |
| 1st half | 2715 | 1165 | +0.006 | [-0.025, +0.037] | 0.7573 |
| 2nd half | 2716 | 1118 | -0.004 | [-0.036, +0.027] | 0.8272 |
| BTCUSD@H1 | 564 | 525 | +0.017 | [-0.055, +0.088] | 0.7014 |
| BTCUSD@H4 | 147 | 145 | -0.074 | [-0.204, +0.056] | 0.3474 |
| EURUSD@H1 | 666 | 607 | -0.020 | [-0.081, +0.040] | 0.5754 |
| EURUSD@H4 | 131 | 129 | -0.048 | [-0.190, +0.094] | 0.5771 |
| GBPUSD@H1 | 663 | 612 | -0.034 | [-0.096, +0.027] | 0.3534 |
| GBPUSD@H4 | 135 | 134 | -0.098 | [-0.239, +0.044] | 0.2548 |
| NAS100@H1 | 704 | 633 | +0.031 | [-0.026, +0.088] | 0.3703 |
| NAS100@H4 | 155 | 151 | -0.035 | [-0.167, +0.096] | 0.6596 |
| USDJPY@H1 | 636 | 584 | -0.019 | [-0.081, +0.044] | 0.6266 |
| USDJPY@H4 | 129 | 129 | -0.044 | [-0.188, +0.100] | 0.6118 |
| XAUUSD@H1 | 657 | 609 | +0.041 | [-0.023, +0.105] | 0.2919 |
| XAUUSD@H4 | 163 | 158 | +0.004 | [-0.122, +0.130] | 0.9607 |
| XTIUSD@H1 | 555 | 526 | +0.070 | [+0.003, +0.137] | 0.0871 |
| XTIUSD@H4 | 126 | 123 | -0.024 | [-0.169, +0.120] | 0.7814 |

Target before stop: 46% of events vs 45% baseline (excess +0.005, 90% CI [-0.007, +0.016]).
FDR: p 0.9511, BH q 1.0000 over 256 tests (every formation ever tested, the untested at p = 1).
Detected on 5632 bars of 563500; 5431 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 5672 trades, E -0.121R, 90% CI [-0.143, -0.099], PF 0.77, total -686.3R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@H1 | 678 | -36.9 | 0.891 | 1 | ok |
| XAUUSD@H4 | 201 | -17.8 | 0.833 | 0 | ok |
| NAS100@H1 | 709 | -78.5 | 0.777 | 1 | ok |
| NAS100@H4 | 182 | -26.0 | 0.738 | 0 | ok |
| EURUSD@H1 | 668 | -72.4 | 0.79 | 1 | ok |
| EURUSD@H4 | 166 | -18.4 | 0.8 | 0 | ok |
| GBPUSD@H1 | 661 | -79.0 | 0.77 | 3 | ok |
| GBPUSD@H4 | 160 | -22.5 | 0.75 | 1 | ok |
| USDJPY@H1 | 641 | -86.2 | 0.756 | 3 | ok |
| USDJPY@H4 | 159 | -11.0 | 0.867 | 0 | ok |
| BTCUSD@H1 | 570 | -137.0 | 0.59 | 9 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| BTCUSD@H4 | 148 | -28.6 | 0.661 | 0 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| XTIUSD@H1 | 565 | -48.7 | 0.825 | 1 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |
| XTIUSD@H4 | 164 | -23.4 | 0.741 | 1 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |

_Run time 53 s._
