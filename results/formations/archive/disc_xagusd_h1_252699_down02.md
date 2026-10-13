# disc_xagusd_h1_252699_down02 · REJECTED

A tight range (0.5 ATR high to low) over 12 bars, before a 2-ATR move down within 6 bars (XAGUSD H1) (breakout). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: XAGUSD × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.02 R, 90% CI top +0.05 < 0.1; as a trade -0.56R after costs on 5668

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 3750 | 2256 | +0.022 | [-0.010, +0.054] | 0.2523 |
| high | 1130 | 791 | -0.006 | [-0.061, +0.049] | 0.8554 |
| low | 1548 | 1057 | +0.016 | [-0.033, +0.066] | 0.5926 |
| mid | 1072 | 826 | +0.060 | [-0.001, +0.121] | 0.1076 |
| short | 3750 | 2256 | +0.022 | [-0.010, +0.054] | 0.2523 |
| 1st half | 1875 | 1110 | +0.006 | [-0.038, +0.050] | 0.8090 |
| 2nd half | 1875 | 1146 | +0.037 | [-0.008, +0.083] | 0.1737 |
| XAGUSD@H1 | 3750 | 2256 | +0.022 | [-0.010, +0.054] | 0.2523 |

Target before stop: 19% of events vs 18% baseline (excess +0.004, 90% CI [-0.006, +0.014]).
FDR: p 0.2523, BH q 0.7347 over 429 tests (every formation ever tested, the untested at p = 1).
Detected on 13391 bars of 65500; 3750 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 5668 trades, E -0.564R, 90% CI [-0.590, -0.538], PF 0.33, total -3196.6R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAGUSD@H1 | 5668 | -3196.6 | 0.33 | 48 | ok |

_Run time 8 s._
