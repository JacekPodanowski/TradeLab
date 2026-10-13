# outside_day_reversal · REJECTED

Outside-day open reversal (reversal). Claim: against the detected side, 1.0 ATR within 20 bars.
Tracks: NAS100, US500, GER40, BTCUSD × M15, H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.00 R, 90% CI top +0.04 < 0.1; as a trade -0.26R after costs on 3812

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 3884 | 1496 | +0.001 | [-0.035, +0.038] | 0.9556 |
| high | 1645 | 740 | -0.019 | [-0.075, +0.037] | 0.5747 |
| low | 1155 | 619 | +0.020 | [-0.039, +0.080] | 0.5775 |
| mid | 1084 | 645 | +0.012 | [-0.049, +0.073] | 0.7437 |
| long | 2264 | 906 | -0.016 | [-0.061, +0.029] | 0.5583 |
| short | 1620 | 681 | +0.025 | [-0.035, +0.086] | 0.4855 |
| 1st half | 1941 | 730 | +0.034 | [-0.017, +0.086] | 0.2683 |
| 2nd half | 1943 | 766 | -0.032 | [-0.084, +0.020] | 0.3141 |
| BTCUSD@H1 | 1121 | 1121 | +0.044 | [-0.005, +0.093] | 0.1371 |
| BTCUSD@M15 | 1151 | 1151 | +0.006 | [-0.043, +0.054] | 0.8498 |
| GER40@H1 | 209 | 209 | -0.084 | [-0.199, +0.031] | 0.2292 |
| GER40@M15 | 257 | 257 | -0.278 | [-0.386, -0.169] | 0.0000 |
| NAS100@H1 | 261 | 261 | +0.103 | [+0.002, +0.204] | 0.0930 |
| NAS100@M15 | 323 | 323 | +0.037 | [-0.051, +0.125] | 0.4910 |
| US500@H1 | 244 | 244 | +0.017 | [-0.088, +0.122] | 0.7884 |
| US500@M15 | 318 | 318 | -0.016 | [-0.103, +0.072] | 0.7707 |

Target before stop: 49% of events vs 48% baseline (excess +0.004, 90% CI [-0.014, +0.023]).
FDR: p 0.9556, BH q 1.0000 over 267 tests (every formation ever tested, the untested at p = 1).
Detected on 3886 bars of 1266273; 3884 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 3812 trades, E -0.258R, 90% CI [-0.291, -0.225], PF 0.56, total -982.7R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| NAS100@M15 | 321 | -69.2 | 0.575 | 2 | ok |
| NAS100@H1 | 261 | -11.3 | 0.908 | 0 | ok |
| US500@M15 | 300 | -128.8 | 0.29 | 18 | ok |
| US500@H1 | 245 | -53.7 | 0.596 | 0 | ok |
| GER40@M15 | 237 | -119.4 | 0.31 | 20 | ok |
| GER40@H1 | 208 | -62.2 | 0.528 | 2 | ok |
| BTCUSD@M15 | 1123 | -342.0 | 0.501 | 31 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| BTCUSD@H1 | 1117 | -196.1 | 0.686 | 11 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |

_Run time 72 s._
