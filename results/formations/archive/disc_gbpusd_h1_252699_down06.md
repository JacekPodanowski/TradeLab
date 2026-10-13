# disc_gbpusd_h1_252699_down06 · REJECTED

A steady fall of 3.3 ATR over 12 bars, before a 2-ATR move down within 6 bars (GBPUSD H1) (continuation). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: GBPUSD × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.01 R, 90% CI top +0.06 < 0.1; as a trade -0.10R after costs on 1267

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 1010 | 931 | -0.006 | [-0.070, +0.059] | 0.8876 |
| high | 371 | 350 | -0.041 | [-0.143, +0.061] | 0.5068 |
| low | 327 | 312 | +0.007 | [-0.108, +0.121] | 0.9244 |
| mid | 312 | 299 | +0.024 | [-0.098, +0.145] | 0.7458 |
| short | 1010 | 931 | -0.006 | [-0.070, +0.059] | 0.8876 |
| 1st half | 505 | 470 | +0.049 | [-0.044, +0.142] | 0.3869 |
| 2nd half | 505 | 461 | -0.060 | [-0.150, +0.030] | 0.2717 |
| GBPUSD@H1 | 1010 | 931 | -0.006 | [-0.070, +0.059] | 0.8876 |

Target before stop: 22% of events vs 21% baseline (excess +0.008, 90% CI [-0.013, +0.029]).
FDR: p 0.8876, BH q 1.0000 over 315 tests (every formation ever tested, the untested at p = 1).
Detected on 2274 bars of 68977; 1010 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 1267 trades, E -0.105R, 90% CI [-0.161, -0.048], PF 0.83, total -132.5R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| GBPUSD@H1 | 1267 | -132.5 | 0.831 | 1 | ok |

_Run time 6 s._
