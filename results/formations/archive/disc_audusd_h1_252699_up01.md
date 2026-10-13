# disc_audusd_h1_252699_up01 · REJECTED

A tight range (1.0 ATR high to low) over 12 bars, before a 2-ATR move up within 6 bars (AUDUSD H1) (breakout). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: AUDUSD × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.02 R, 90% CI top +0.06 < 0.1; as a trade -0.09R after costs on 4131

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 3377 | 2097 | +0.023 | [-0.011, +0.056] | 0.2694 |
| high | 882 | 651 | +0.066 | [+0.000, +0.131] | 0.0991 |
| low | 1514 | 1037 | -0.000 | [-0.052, +0.051] | 0.9898 |
| mid | 981 | 791 | +0.020 | [-0.044, +0.083] | 0.6108 |
| long | 3377 | 2097 | +0.023 | [-0.011, +0.056] | 0.2694 |
| 1st half | 1688 | 1046 | +0.041 | [-0.006, +0.088] | 0.1503 |
| 2nd half | 1689 | 1051 | +0.004 | [-0.044, +0.053] | 0.8847 |
| AUDUSD@H1 | 3377 | 2097 | +0.023 | [-0.011, +0.056] | 0.2694 |

Target before stop: 18% of events vs 18% baseline (excess +0.001, 90% CI [-0.010, +0.011]).
FDR: p 0.2694, BH q 0.7622 over 448 tests (every formation ever tested, the untested at p = 1).
Detected on 10929 bars of 68978; 3377 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 4131 trades, E -0.093R, 90% CI [-0.124, -0.063], PF 0.84, total -385.9R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| AUDUSD@H1 | 4131 | -385.9 | 0.84 | 7 | ok |

_Run time 6 s._
