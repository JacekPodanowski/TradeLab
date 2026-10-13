# disc_audusd_h1_252699_down02 · REJECTED

A steady rise of 2.2 ATR over 12 bars, before a 2-ATR move down within 6 bars (AUDUSD H1) (reversal). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: AUDUSD × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.02 R, 90% CI top +0.06 < 0.1; as a trade -0.07R after costs on 2911

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 2113 | 1572 | +0.016 | [-0.026, +0.059] | 0.5209 |
| high | 608 | 499 | -0.047 | [-0.124, +0.029] | 0.3106 |
| low | 858 | 681 | +0.051 | [-0.015, +0.118] | 0.2058 |
| mid | 647 | 564 | +0.030 | [-0.048, +0.109] | 0.5284 |
| short | 2113 | 1572 | +0.016 | [-0.026, +0.059] | 0.5209 |
| 1st half | 1056 | 790 | +0.033 | [-0.027, +0.093] | 0.3689 |
| 2nd half | 1057 | 783 | +0.000 | [-0.059, +0.059] | 0.9990 |
| AUDUSD@H1 | 2113 | 1572 | +0.016 | [-0.026, +0.059] | 0.5209 |

Target before stop: 18% of events vs 19% baseline (excess -0.006, 90% CI [-0.019, +0.008]).
FDR: p 0.5209, BH q 0.9701 over 448 tests (every formation ever tested, the untested at p = 1).
Detected on 6136 bars of 68978; 2113 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 2911 trades, E -0.071R, 90% CI [-0.106, -0.036], PF 0.87, total -206.3R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| AUDUSD@H1 | 2911 | -206.3 | 0.875 | 2 | ok |

_Run time 6 s._
