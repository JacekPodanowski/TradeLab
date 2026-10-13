# disc_ethusd_h4_252699_down02 · REJECTED

A steady fall of 2.1 ATR over 12 bars, before a 2-ATR move down within 6 bars (ETHUSD H4) (continuation). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: ETHUSD × H4. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: doesn't pay: excess +0.05 R (q 0.710), but as a trade -0.17R after costs, 90% CI top -0.11 < 0 on 1349

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 963 | 963 | +0.047 | [-0.021, +0.114] | 0.2559 |
| high | 314 | 314 | -0.079 | [-0.191, +0.034] | 0.2514 |
| low | 412 | 412 | +0.179 | [+0.071, +0.286] | 0.0063 |
| mid | 237 | 237 | -0.017 | [-0.151, +0.117] | 0.8315 |
| short | 963 | 963 | +0.047 | [-0.021, +0.114] | 0.2559 |
| 1st half | 481 | 481 | +0.069 | [-0.029, +0.167] | 0.2459 |
| 2nd half | 482 | 482 | +0.024 | [-0.069, +0.117] | 0.6700 |
| ETHUSD@H4 | 963 | 963 | +0.047 | [-0.021, +0.114] | 0.2559 |

Target before stop: 24% of events vs 20% baseline (excess +0.037, 90% CI [+0.015, +0.060]).
FDR: p 0.2559, BH q 0.7099 over 487 tests (every formation ever tested, the untested at p = 1).
Detected on 4055 bars of 14878; 963 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 1349 trades, E -0.171R, 90% CI [-0.230, -0.113], PF 0.74, total -231.3R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| ETHUSD@H4 | 1349 | -231.3 | 0.738 | 5 | 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10) |

_Run time 5 s._
