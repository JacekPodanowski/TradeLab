# disc_ger40_h1_252699_down02 · REJECTED

A tight range (1.0 ATR high to low) over 12 bars, before a 2-ATR move down within 6 bars (GER40 H1) (breakout). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: GER40 × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.03 R, 90% CI top +0.01 < 0.1; as a trade -0.16R after costs on 4601

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 3361 | 2101 | -0.026 | [-0.060, +0.008] | 0.2128 |
| high | 972 | 697 | -0.079 | [-0.141, -0.018] | 0.0331 |
| low | 1394 | 953 | -0.005 | [-0.058, +0.047] | 0.8697 |
| mid | 995 | 778 | -0.002 | [-0.066, +0.062] | 0.9577 |
| short | 3361 | 2101 | -0.026 | [-0.060, +0.008] | 0.2128 |
| 1st half | 1680 | 1032 | -0.041 | [-0.089, +0.007] | 0.1590 |
| 2nd half | 1681 | 1070 | -0.010 | [-0.059, +0.038] | 0.7220 |
| GER40@H1 | 3361 | 2101 | -0.026 | [-0.060, +0.008] | 0.2128 |

Target before stop: 19% of events vs 20% baseline (excess -0.010, 90% CI [-0.021, +0.001]).
FDR: p 0.2128, BH q 0.6703 over 413 tests (every formation ever tested, the untested at p = 1).
Detected on 11687 bars of 64373; 3361 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 4601 trades, E -0.157R, 90% CI [-0.186, -0.128], PF 0.74, total -723.5R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| GER40@H1 | 4601 | -723.5 | 0.741 | 11 | ok |

_Run time 7 s._
