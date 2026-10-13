# disc_solusd_h1_252699_up01 · REJECTED

A tight range (0.4 ATR high to low) over 12 bars, before a 2-ATR move up within 6 bars (SOLUSD H1) (breakout). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: SOLUSD × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.04 R, 90% CI top +0.08 < 0.1; as a trade -0.56R after costs on 2729

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 2013 | 996 | +0.037 | [-0.007, +0.082] | 0.1675 |
| high | 630 | 348 | +0.080 | [+0.005, +0.155] | 0.0799 |
| low | 788 | 441 | +0.058 | [-0.017, +0.132] | 0.2030 |
| mid | 595 | 379 | -0.034 | [-0.115, +0.047] | 0.4862 |
| long | 2013 | 996 | +0.037 | [-0.007, +0.082] | 0.1675 |
| 1st half | 1006 | 487 | +0.016 | [-0.047, +0.078] | 0.6827 |
| 2nd half | 1007 | 510 | +0.059 | [-0.005, +0.123] | 0.1264 |
| SOLUSD@H1 | 2013 | 996 | +0.037 | [-0.007, +0.082] | 0.1675 |

Target before stop: 18% of events vs 16% baseline (excess +0.027, 90% CI [+0.012, +0.041]).
FDR: p 0.1675, BH q 0.6049 over 508 tests (every formation ever tested, the untested at p = 1).
Detected on 7917 bars of 34374; 2013 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 2729 trades, E -0.556R, 90% CI [-0.586, -0.525], PF 0.26, total -1516.6R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| SOLUSD@H1 | 2729 | -1516.6 | 0.258 | 14 | 71 of 120 months without bars (2016-04 .. 2022-02); 1 thin months (2022-03) |

_Run time 4 s._
