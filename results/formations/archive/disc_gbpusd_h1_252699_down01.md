# disc_gbpusd_h1_252699_down01 · REJECTED

A tight range (0.4 ATR high to low) over 12 bars, before a 2-ATR move down within 6 bars (GBPUSD H1) (breakout). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: GBPUSD × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.03 R, 90% CI top +0.07 < 0.1; as a trade -0.07R after costs on 4103

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 3238 | 2154 | +0.033 | [-0.002, +0.068] | 0.1170 |
| high | 880 | 672 | -0.005 | [-0.071, +0.061] | 0.9064 |
| low | 1372 | 1015 | +0.046 | [-0.009, +0.100] | 0.1666 |
| mid | 986 | 789 | +0.050 | [-0.013, +0.113] | 0.1881 |
| short | 3238 | 2154 | +0.033 | [-0.002, +0.068] | 0.1170 |
| 1st half | 1619 | 1071 | +0.010 | [-0.039, +0.059] | 0.7331 |
| 2nd half | 1619 | 1084 | +0.057 | [+0.006, +0.107] | 0.0640 |
| GBPUSD@H1 | 3238 | 2154 | +0.033 | [-0.002, +0.068] | 0.1170 |

Target before stop: 20% of events vs 19% baseline (excess +0.011, 90% CI [+0.000, +0.023]).
FDR: p 0.1170, BH q 0.4409 over 315 tests (every formation ever tested, the untested at p = 1).
Detected on 10356 bars of 68977; 3238 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 4103 trades, E -0.074R, 90% CI [-0.105, -0.042], PF 0.87, total -302.7R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| GBPUSD@H1 | 4103 | -302.7 | 0.875 | 1 | ok |

_Run time 7 s._
