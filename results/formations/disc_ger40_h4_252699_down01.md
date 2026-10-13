# disc_ger40_h4_252699_down01 · REJECTED

A tight range (1.5 ATR high to low) over 12 bars, before a 2-ATR move down within 6 bars (GER40 H4) (breakout). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: GER40 × H4. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.00 R, 90% CI top +0.06 < 0.1; as a trade -0.11R after costs on 2053

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 1159 | 1159 | +0.004 | [-0.056, +0.064] | 0.9123 |
| high | 315 | 315 | -0.015 | [-0.126, +0.096] | 0.8234 |
| low | 494 | 494 | +0.011 | [-0.083, +0.106] | 0.8446 |
| mid | 350 | 350 | +0.011 | [-0.098, +0.120] | 0.8682 |
| short | 1159 | 1159 | +0.004 | [-0.056, +0.064] | 0.9123 |
| 1st half | 579 | 579 | -0.043 | [-0.128, +0.041] | 0.3964 |
| 2nd half | 580 | 580 | +0.051 | [-0.034, +0.137] | 0.3213 |
| GER40@H4 | 1159 | 1159 | +0.004 | [-0.056, +0.064] | 0.9123 |

Target before stop: 21% of events vs 21% baseline (excess -0.005, 90% CI [-0.025, +0.014]).
FDR: p 0.9123, BH q 1.0000 over 417 tests (every formation ever tested, the untested at p = 1).
Detected on 5465 bars of 16919; 1159 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 2053 trades, E -0.115R, 90% CI [-0.158, -0.071], PF 0.81, total -235.8R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| GER40@H4 | 2053 | -235.8 | 0.805 | 4 | ok |

_Run time 5 s._
