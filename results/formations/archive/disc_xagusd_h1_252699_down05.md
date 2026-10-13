# disc_xagusd_h1_252699_down05 · REJECTED

A steady fall of 3.0 ATR over 12 bars, before a 2-ATR move down within 6 bars (XAGUSD H1) (continuation). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: XAGUSD × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.03 R, 90% CI top +0.02 < 0.1; as a trade -0.58R after costs on 2087

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 1492 | 1230 | -0.034 | [-0.086, +0.018] | 0.2771 |
| high | 564 | 480 | -0.078 | [-0.162, +0.007] | 0.1294 |
| low | 505 | 441 | -0.012 | [-0.104, +0.080] | 0.8272 |
| mid | 423 | 387 | -0.003 | [-0.099, +0.094] | 0.9623 |
| short | 1492 | 1230 | -0.034 | [-0.086, +0.018] | 0.2771 |
| 1st half | 746 | 616 | -0.028 | [-0.102, +0.046] | 0.5308 |
| 2nd half | 746 | 614 | -0.041 | [-0.114, +0.033] | 0.3631 |
| XAGUSD@H1 | 1492 | 1230 | -0.034 | [-0.086, +0.018] | 0.2771 |

Target before stop: 20% of events vs 19% baseline (excess +0.016, 90% CI [-0.001, +0.033]).
FDR: p 0.2771, BH q 0.7701 over 429 tests (every formation ever tested, the untested at p = 1).
Detected on 4343 bars of 65500; 1492 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 2087 trades, E -0.576R, 90% CI [-0.618, -0.535], PF 0.33, total -1202.6R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAGUSD@H1 | 2087 | -1202.6 | 0.331 | 19 | ok |

_Run time 5 s._
