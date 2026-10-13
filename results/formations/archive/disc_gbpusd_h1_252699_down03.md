# disc_gbpusd_h1_252699_down03 · REJECTED

A tight range (1.1 ATR high to low) over 12 bars, before a 2-ATR move down within 6 bars (GBPUSD H1) (breakout). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: GBPUSD × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.01 R, 90% CI top +0.05 < 0.1; as a trade -0.09R after costs on 4221

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 3378 | 2145 | +0.014 | [-0.020, +0.048] | 0.4941 |
| high | 940 | 677 | +0.011 | [-0.052, +0.073] | 0.7810 |
| low | 1399 | 1022 | +0.025 | [-0.030, +0.080] | 0.4494 |
| mid | 1039 | 816 | +0.002 | [-0.056, +0.060] | 0.9511 |
| short | 3378 | 2145 | +0.014 | [-0.020, +0.048] | 0.4941 |
| 1st half | 1689 | 1068 | +0.033 | [-0.015, +0.080] | 0.2548 |
| 2nd half | 1689 | 1077 | -0.005 | [-0.053, +0.043] | 0.8682 |
| GBPUSD@H1 | 3378 | 2145 | +0.014 | [-0.020, +0.048] | 0.4941 |

Target before stop: 19% of events vs 19% baseline (excess +0.006, 90% CI [-0.005, +0.017]).
FDR: p 0.4941, BH q 0.8992 over 315 tests (every formation ever tested, the untested at p = 1).
Detected on 11559 bars of 68977; 3378 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 4221 trades, E -0.091R, 90% CI [-0.122, -0.060], PF 0.84, total -383.6R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| GBPUSD@H1 | 4221 | -383.6 | 0.844 | 1 | ok |

_Run time 7 s._
