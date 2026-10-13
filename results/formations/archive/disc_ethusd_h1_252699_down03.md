# disc_ethusd_h1_252699_down03 · REJECTED

A steady rise of 1.8 ATR over 12 bars, before a 2-ATR move down within 6 bars (ETHUSD H1) (reversal). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: ETHUSD × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.04 R, 90% CI top +0.00 < 0.1; as a trade -0.39R after costs on 3538

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 2422 | 1613 | -0.037 | [-0.078, +0.004] | 0.1416 |
| high | 804 | 560 | -0.033 | [-0.104, +0.038] | 0.4479 |
| low | 913 | 668 | +0.021 | [-0.046, +0.089] | 0.6000 |
| mid | 705 | 538 | -0.116 | [-0.191, -0.042] | 0.0106 |
| short | 2422 | 1613 | -0.037 | [-0.078, +0.004] | 0.1416 |
| 1st half | 1211 | 813 | -0.028 | [-0.089, +0.033] | 0.4497 |
| 2nd half | 1211 | 800 | -0.045 | [-0.100, +0.010] | 0.1756 |
| ETHUSD@H1 | 2422 | 1613 | -0.037 | [-0.078, +0.004] | 0.1416 |

Target before stop: 17% of events vs 20% baseline (excess -0.027, 90% CI [-0.039, -0.014]).
FDR: p 0.1416, BH q 0.5525 over 481 tests (every formation ever tested, the untested at p = 1).
Detected on 8106 bars of 58022; 2422 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 3538 trades, E -0.393R, 90% CI [-0.432, -0.355], PF 0.47, total -1391.4R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| ETHUSD@H1 | 3538 | -1391.4 | 0.472 | 432 | 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10) |

_Run time 8 s._
