# disc_xagusd_h1_252699_up02 · REJECTED

A tight range (0.7 ATR high to low) over 12 bars, before a 2-ATR move up within 6 bars (XAGUSD H1) (breakout). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: XAGUSD × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.03 R, 90% CI top -0.00 < 0.1; as a trade -0.40R after costs on 4799

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 3782 | 2261 | -0.034 | [-0.065, -0.003] | 0.0681 |
| high | 1135 | 789 | -0.048 | [-0.103, +0.007] | 0.1530 |
| low | 1531 | 1055 | -0.050 | [-0.101, +0.001] | 0.1039 |
| mid | 1116 | 845 | +0.001 | [-0.055, +0.057] | 0.9765 |
| long | 3782 | 2261 | -0.034 | [-0.065, -0.003] | 0.0681 |
| 1st half | 1891 | 1114 | -0.023 | [-0.067, +0.021] | 0.3884 |
| 2nd half | 1891 | 1147 | -0.045 | [-0.089, -0.002] | 0.0843 |
| XAGUSD@H1 | 3782 | 2261 | -0.034 | [-0.065, -0.003] | 0.0681 |

Target before stop: 17% of events vs 18% baseline (excess -0.010, 90% CI [-0.020, -0.000]).
FDR: p 0.0681, BH q 0.3836 over 429 tests (every formation ever tested, the untested at p = 1).
Detected on 13579 bars of 65500; 3782 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 4799 trades, E -0.402R, 90% CI [-0.424, -0.380], PF 0.39, total -1928.2R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAGUSD@H1 | 4799 | -1928.2 | 0.39 | 3 | ok |

_Run time 6 s._
