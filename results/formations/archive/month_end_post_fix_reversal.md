# month_end_post_fix_reversal · REJECTED

Month-end post-fix reversal (reversal). Claim: with the detected side, 1.0 ATR within 15 bars.
Tracks: EURUSD, GBPUSD, USDJPY × M1, M5. Tested 2026-10-28, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: doesn't pay: excess +0.02 R (q 1.000), but as a trade -0.21R after costs, 90% CI top -0.12 < 0 on 662

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 662 | 120 | +0.016 | [-0.071, +0.102] | 0.7642 |
| high | 558 | 118 | -0.017 | [-0.111, +0.077] | 0.7618 |
| low | 22 | 11 | +0.358 | [+0.002, +0.714] | 0.0983 |
| mid | 82 | 56 | +0.147 | [-0.057, +0.351] | 0.2321 |
| long | 307 | 110 | -0.131 | [-0.248, -0.014] | 0.0660 |
| short | 355 | 116 | +0.143 | [+0.034, +0.251] | 0.0316 |
| 1st half | 329 | 59 | +0.038 | [-0.088, +0.164] | 0.6173 |
| 2nd half | 333 | 61 | -0.006 | [-0.127, +0.114] | 0.9302 |
| EURUSD@M1 | 113 | 113 | -0.005 | [-0.162, +0.152] | 0.9589 |
| EURUSD@M5 | 110 | 110 | +0.055 | [-0.101, +0.212] | 0.5589 |
| GBPUSD@M1 | 114 | 114 | +0.033 | [-0.123, +0.188] | 0.7269 |
| GBPUSD@M5 | 105 | 105 | +0.057 | [-0.105, +0.218] | 0.5598 |
| USDJPY@M1 | 110 | 110 | -0.200 | [-0.356, -0.045] | 0.0348 |
| USDJPY@M5 | 110 | 110 | +0.156 | [+0.001, +0.311] | 0.0980 |

Target before stop: 50% of events vs 48% baseline (excess +0.015, 90% CI [-0.029, +0.059]).
FDR: p 0.7642, BH q 1.0000 over 619 tests (every formation ever tested, the untested at p = 1).
Detected on 662 bars of 14790277; 662 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 662 trades, E -0.205R, 90% CI [-0.290, -0.120], PF 0.65, total -135.9R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| EURUSD@M1 | 113 | -28.0 | 0.594 | 0 | ok |
| EURUSD@M5 | 110 | -10.7 | 0.818 | 0 | ok |
| GBPUSD@M1 | 114 | -24.6 | 0.64 | 0 | ok |
| GBPUSD@M5 | 105 | -4.2 | 0.92 | 0 | ok |
| USDJPY@M1 | 110 | -62.5 | 0.298 | 0 | ok |
| USDJPY@M5 | 110 | -5.8 | 0.891 | 0 | ok |

_Run time 123 s._
