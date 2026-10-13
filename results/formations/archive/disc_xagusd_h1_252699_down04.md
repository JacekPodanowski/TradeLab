# disc_xagusd_h1_252699_down04 · REJECTED

A steady rise of 2.5 ATR over 12 bars, before a 2-ATR move down within 6 bars (XAGUSD H1) (reversal). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: XAGUSD × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.02 R, 90% CI top +0.07 < 0.1; as a trade -0.56R after costs on 3404

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 1958 | 1518 | +0.023 | [-0.020, +0.067] | 0.3756 |
| high | 635 | 514 | -0.020 | [-0.092, +0.052] | 0.6502 |
| low | 703 | 594 | -0.008 | [-0.083, +0.068] | 0.8685 |
| mid | 620 | 533 | +0.103 | [+0.024, +0.182] | 0.0328 |
| short | 1958 | 1518 | +0.023 | [-0.020, +0.067] | 0.3756 |
| 1st half | 979 | 772 | -0.020 | [-0.081, +0.042] | 0.5975 |
| 2nd half | 979 | 746 | +0.067 | [+0.004, +0.129] | 0.0782 |
| XAGUSD@H1 | 1958 | 1518 | +0.023 | [-0.020, +0.067] | 0.3756 |

Target before stop: 18% of events vs 18% baseline (excess -0.004, 90% CI [-0.017, +0.010]).
FDR: p 0.3756, BH q 0.8360 over 429 tests (every formation ever tested, the untested at p = 1).
Detected on 5987 bars of 65500; 1958 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 3404 trades, E -0.563R, 90% CI [-0.596, -0.530], PF 0.33, total -1915.8R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAGUSD@H1 | 3404 | -1915.8 | 0.327 | 11 | ok |

_Run time 7 s._
