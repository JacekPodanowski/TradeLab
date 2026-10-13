# disc_xagusd_h1_252699_up01 · REJECTED

A tight range (0.7 ATR high to low) over 12 bars, before a 2-ATR move up within 6 bars (XAGUSD H1) (breakout). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: XAGUSD × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.00 R, 90% CI top +0.03 < 0.1; as a trade -0.39R after costs on 4363

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 3297 | 2157 | -0.002 | [-0.036, +0.032] | 0.9327 |
| high | 981 | 727 | +0.007 | [-0.054, +0.069] | 0.8427 |
| low | 1391 | 997 | +0.017 | [-0.037, +0.070] | 0.6093 |
| mid | 925 | 768 | -0.039 | [-0.102, +0.024] | 0.3096 |
| long | 3297 | 2157 | -0.002 | [-0.036, +0.032] | 0.9327 |
| 1st half | 1648 | 1076 | -0.014 | [-0.062, +0.034] | 0.6274 |
| 2nd half | 1649 | 1082 | +0.011 | [-0.038, +0.059] | 0.7192 |
| XAGUSD@H1 | 3297 | 2157 | -0.002 | [-0.036, +0.032] | 0.9327 |

Target before stop: 17% of events vs 18% baseline (excess -0.007, 90% CI [-0.018, +0.004]).
FDR: p 0.9327, BH q 1.0000 over 429 tests (every formation ever tested, the untested at p = 1).
Detected on 10915 bars of 65500; 3297 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 4363 trades, E -0.391R, 90% CI [-0.414, -0.367], PF 0.40, total -1704.1R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAGUSD@H1 | 4363 | -1704.1 | 0.401 | 1 | ok |

_Run time 7 s._
