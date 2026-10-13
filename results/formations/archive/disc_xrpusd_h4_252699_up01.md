# disc_xrpusd_h4_252699_up01 · REJECTED

A tight range (0.8 ATR high to low) over 12 bars, before a 2-ATR move up within 6 bars (XRPUSD H4) (breakout). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: XRPUSD × H4. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.03 R, 90% CI top +0.02 < 0.1; as a trade -0.50R after costs on 1870

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 1224 | 1224 | -0.031 | [-0.085, +0.023] | 0.3481 |
| high | 329 | 329 | -0.057 | [-0.153, +0.039] | 0.3285 |
| low | 557 | 557 | -0.016 | [-0.101, +0.070] | 0.7645 |
| mid | 338 | 338 | -0.030 | [-0.129, +0.068] | 0.6141 |
| long | 1224 | 1224 | -0.031 | [-0.085, +0.023] | 0.3481 |
| 1st half | 612 | 612 | +0.003 | [-0.074, +0.080] | 0.9468 |
| 2nd half | 612 | 612 | -0.065 | [-0.140, +0.011] | 0.1584 |
| XRPUSD@H4 | 1224 | 1224 | -0.031 | [-0.085, +0.023] | 0.3481 |

Target before stop: 15% of events vs 17% baseline (excess -0.016, 90% CI [-0.033, +0.001]).
FDR: p 0.3481, BH q 0.7963 over 502 tests (every formation ever tested, the untested at p = 1).
Detected on 6070 bars of 13672; 1224 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 1870 trades, E -0.503R, 90% CI [-0.537, -0.469], PF 0.28, total -940.9R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XRPUSD@H4 | 1870 | -940.9 | 0.279 | 3 | 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...) |

_Run time 5 s._
