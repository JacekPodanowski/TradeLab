# disc_gbpusd_h1_252699_up01 · REJECTED

A tight range (0.2 ATR high to low) over 12 bars, before a 2-ATR move up within 6 bars (GBPUSD H1) (breakout). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: GBPUSD × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.00 R, 90% CI top +0.03 < 0.1; as a trade -0.10R after costs on 4116

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 3233 | 2166 | -0.002 | [-0.036, +0.032] | 0.9185 |
| high | 869 | 646 | +0.006 | [-0.057, +0.069] | 0.8801 |
| low | 1386 | 1047 | +0.001 | [-0.053, +0.054] | 0.9857 |
| mid | 978 | 789 | -0.013 | [-0.074, +0.048] | 0.7271 |
| long | 3233 | 2166 | -0.002 | [-0.036, +0.032] | 0.9185 |
| 1st half | 1616 | 1083 | +0.010 | [-0.037, +0.057] | 0.7320 |
| 2nd half | 1617 | 1084 | -0.014 | [-0.063, +0.035] | 0.6371 |
| GBPUSD@H1 | 3233 | 2166 | -0.002 | [-0.036, +0.032] | 0.9185 |

Target before stop: 18% of events vs 18% baseline (excess -0.001, 90% CI [-0.012, +0.010]).
FDR: p 0.9185, BH q 1.0000 over 315 tests (every formation ever tested, the untested at p = 1).
Detected on 10634 bars of 68977; 3233 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 4116 trades, E -0.096R, 90% CI [-0.126, -0.065], PF 0.84, total -394.5R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| GBPUSD@H1 | 4116 | -394.5 | 0.835 | 5 | ok |

_Run time 6 s._
