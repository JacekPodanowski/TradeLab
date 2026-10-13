# disc_ger40_h1_252699_down01 · REJECTED

A tight range (0.7 ATR high to low) over 12 bars, before a 2-ATR move down within 6 bars (GER40 H1) (breakout). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: GER40 × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.00 R, 90% CI top +0.03 < 0.1; as a trade -0.14R after costs on 4603

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 3519 | 2154 | -0.003 | [-0.036, +0.031] | 0.8978 |
| high | 1001 | 700 | +0.021 | [-0.041, +0.083] | 0.5799 |
| low | 1496 | 1007 | +0.004 | [-0.047, +0.056] | 0.8857 |
| mid | 1022 | 801 | -0.036 | [-0.097, +0.025] | 0.3302 |
| short | 3519 | 2154 | -0.003 | [-0.036, +0.031] | 0.8978 |
| 1st half | 1759 | 1066 | +0.000 | [-0.047, +0.047] | 0.9935 |
| 2nd half | 1760 | 1088 | -0.005 | [-0.052, +0.042] | 0.8499 |
| GER40@H1 | 3519 | 2154 | -0.003 | [-0.036, +0.031] | 0.8978 |

Target before stop: 20% of events vs 20% baseline (excess +0.002, 90% CI [-0.009, +0.013]).
FDR: p 0.8978, BH q 1.0000 over 413 tests (every formation ever tested, the untested at p = 1).
Detected on 12551 bars of 64373; 3519 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 4603 trades, E -0.143R, 90% CI [-0.172, -0.114], PF 0.76, total -658.3R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| GER40@H1 | 4603 | -658.3 | 0.764 | 13 | ok |

_Run time 7 s._
