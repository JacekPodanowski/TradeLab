# disc_xrpusd_h1_252699_up01 · REJECTED

A tight range (0.5 ATR high to low) over 12 bars, before a 2-ATR move up within 6 bars (XRPUSD H1) (breakout). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: XRPUSD × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.01 R, 90% CI top +0.04 < 0.1; as a trade -0.64R after costs on 3979

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 2917 | 1524 | +0.006 | [-0.028, +0.041] | 0.7552 |
| high | 833 | 474 | +0.015 | [-0.046, +0.077] | 0.6829 |
| low | 1175 | 687 | -0.019 | [-0.076, +0.037] | 0.5731 |
| mid | 909 | 583 | +0.032 | [-0.028, +0.092] | 0.3799 |
| long | 2917 | 1524 | +0.006 | [-0.028, +0.041] | 0.7552 |
| 1st half | 1458 | 781 | +0.022 | [-0.026, +0.071] | 0.4473 |
| 2nd half | 1459 | 743 | -0.009 | [-0.058, +0.039] | 0.7482 |
| XRPUSD@H1 | 2917 | 1524 | +0.006 | [-0.028, +0.041] | 0.7552 |

Target before stop: 15% of events vs 15% baseline (excess -0.002, 90% CI [-0.013, +0.008]).
FDR: p 0.7552, BH q 1.0000 over 497 tests (every formation ever tested, the untested at p = 1).
Detected on 11183 bars of 51345; 2917 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 3979 trades, E -0.640R, 90% CI [-0.662, -0.617], PF 0.16, total -2545.1R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XRPUSD@H1 | 3979 | -2545.1 | 0.164 | 15 | 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...) |

_Run time 5 s._
