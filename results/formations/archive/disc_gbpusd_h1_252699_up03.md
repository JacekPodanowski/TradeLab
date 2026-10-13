# disc_gbpusd_h1_252699_up03 · REJECTED

A tight range (1.3 ATR high to low) over 12 bars, before a 2-ATR move up within 6 bars (GBPUSD H1) (breakout). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: GBPUSD × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.00 R, 90% CI top +0.03 < 0.1; as a trade -0.09R after costs on 3937

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 3226 | 2097 | -0.001 | [-0.036, +0.033] | 0.9522 |
| high | 905 | 679 | +0.026 | [-0.038, +0.090] | 0.5106 |
| low | 1357 | 983 | -0.037 | [-0.091, +0.017] | 0.2642 |
| mid | 964 | 781 | +0.023 | [-0.040, +0.086] | 0.5436 |
| long | 3226 | 2097 | -0.001 | [-0.036, +0.033] | 0.9522 |
| 1st half | 1613 | 1035 | +0.000 | [-0.049, +0.049] | 0.9947 |
| 2nd half | 1613 | 1063 | -0.003 | [-0.052, +0.047] | 0.9279 |
| GBPUSD@H1 | 3226 | 2097 | -0.001 | [-0.036, +0.033] | 0.9522 |

Target before stop: 18% of events vs 18% baseline (excess +0.005, 90% CI [-0.006, +0.016]).
FDR: p 0.9522, BH q 1.0000 over 315 tests (every formation ever tested, the untested at p = 1).
Detected on 10674 bars of 68977; 3226 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 3937 trades, E -0.092R, 90% CI [-0.122, -0.061], PF 0.84, total -360.8R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| GBPUSD@H1 | 3937 | -360.8 | 0.841 | 5 | ok |

_Run time 5 s._
