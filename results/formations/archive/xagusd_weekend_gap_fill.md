# xagusd_weekend_gap_fill · REJECTED

Silver weekend gap fill, measured after the reopen hour (reversal). Claim: with the detected side, 1.0 ATR within 24 bars.
Tracks: XAGUSD × H1. Tested 2026-10-23, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: doesn't pay: excess +0.07 R (q 0.701), but as a trade -0.29R after costs, 90% CI top -0.19 < 0 on 257

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 244 | 244 | +0.067 | [-0.038, +0.173] | 0.2933 |
| high | 119 | 119 | -0.051 | [-0.203, +0.102] | 0.5832 |
| low | 62 | 62 | +0.227 | [+0.019, +0.436] | 0.0732 |
| mid | 63 | 63 | +0.133 | [-0.077, +0.344] | 0.2952 |
| long | 92 | 92 | +0.088 | [-0.087, +0.262] | 0.4070 |
| short | 152 | 152 | +0.055 | [-0.079, +0.189] | 0.4961 |
| 1st half | 122 | 122 | +0.077 | [-0.074, +0.227] | 0.3998 |
| 2nd half | 122 | 122 | +0.058 | [-0.092, +0.209] | 0.5224 |
| XAGUSD@H1 | 244 | 244 | +0.067 | [-0.038, +0.173] | 0.2933 |

Target before stop: 54% of events vs 51% baseline (excess +0.034, 90% CI [-0.019, +0.087]).
FDR: p 0.2933, BH q 0.7010 over 604 tests (every formation ever tested, the untested at p = 1).
Detected on 244 bars of 65500; 244 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 257 trades, E -0.287R, 90% CI [-0.384, -0.191], PF 0.53, total -73.8R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAGUSD@H1 | 257 | -73.8 | 0.53 | 1 | ok |

_Run time 5 s._
