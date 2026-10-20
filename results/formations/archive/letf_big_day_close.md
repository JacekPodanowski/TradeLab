# letf_big_day_close · REJECTED

Leveraged-ETF rebalance into the close on big days (flow). Claim: with the detected side, 0.15 ATR within 25m.
Tracks: NAS100, US500 × M5. Tested 2026-10-20, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.00 R, 90% CI top +0.02 < 0.1; as a trade -0.02R after costs on 323

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 0.15 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 323 | 213 | +0.001 | [-0.019, +0.020] | 0.9558 |
| high | 124 | 87 | +0.027 | [+0.000, +0.054] | 0.0957 |
| low | 117 | 90 | -0.018 | [-0.052, +0.016] | 0.3758 |
| mid | 82 | 67 | -0.013 | [-0.048, +0.022] | 0.5317 |
| long | 115 | 79 | -0.011 | [-0.038, +0.015] | 0.4711 |
| short | 208 | 134 | +0.007 | [-0.020, +0.034] | 0.6520 |
| 1st half | 161 | 109 | +0.005 | [-0.023, +0.034] | 0.7525 |
| 2nd half | 162 | 104 | -0.004 | [-0.031, +0.023] | 0.8056 |
| NAS100@M5 | 173 | 173 | -0.003 | [-0.023, +0.016] | 0.7687 |
| US500@M5 | 150 | 150 | +0.005 | [-0.018, +0.029] | 0.7068 |

Target before stop: 40% of events vs 19% baseline (excess +0.210, 90% CI [+0.154, +0.266]).
FDR: p 0.9558, BH q 1.0000 over 595 tests (every formation ever tested, the untested at p = 1).
Detected on 323 bars of 1543595; 323 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 0.15 ATR, closed at the horizon), after costs: 323 trades, E -0.016R, 90% CI [-0.036, +0.004], PF 0.79, total -5.1R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| NAS100@M5 | 173 | -2.6 | 0.793 | 0 | ok |
| US500@M5 | 150 | -2.5 | 0.794 | 0 | ok |

_Run time 18 s._
