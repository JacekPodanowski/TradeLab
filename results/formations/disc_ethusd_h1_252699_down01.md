# disc_ethusd_h1_252699_down01 · REJECTED

A tight range (0.3 ATR high to low) over 12 bars, before a 2-ATR move down within 6 bars (ETHUSD H1) (breakout). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: ETHUSD × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.00 R, 90% CI top +0.03 < 0.1; as a trade -0.40R after costs on 4252

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 3209 | 1901 | -0.002 | [-0.038, +0.033] | 0.9133 |
| high | 1012 | 657 | -0.017 | [-0.081, +0.047] | 0.6600 |
| low | 1336 | 842 | +0.057 | [+0.002, +0.113] | 0.0893 |
| mid | 861 | 617 | -0.078 | [-0.144, -0.011] | 0.0556 |
| short | 3209 | 1901 | -0.002 | [-0.038, +0.033] | 0.9133 |
| 1st half | 1604 | 938 | +0.011 | [-0.040, +0.062] | 0.7298 |
| 2nd half | 1605 | 963 | -0.015 | [-0.065, +0.034] | 0.6086 |
| ETHUSD@H1 | 3209 | 1901 | -0.002 | [-0.038, +0.033] | 0.9133 |

Target before stop: 19% of events vs 20% baseline (excess -0.003, 90% CI [-0.015, +0.008]).
FDR: p 0.9133, BH q - over 481 tests (every formation ever tested, the untested at p = 1).
Detected on 11338 bars of 58022; 3209 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 4252 trades, E -0.402R, 90% CI [-0.437, -0.366], PF 0.47, total -1708.7R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| ETHUSD@H1 | 4252 | -1708.7 | 0.469 | 861 | 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10) |

_Run time 6 s._
