# disc_xtiusd_h1_252699_down05 · REJECTED

A steady fall of 3.1 ATR over 12 bars, before a 2-ATR move down within 6 bars (XTIUSD H1) (continuation). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: XTIUSD × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.01 R, 90% CI top +0.07 < 0.1; as a trade -0.15R after costs on 1495

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 1105 | 979 | +0.011 | [-0.050, +0.073] | 0.7608 |
| high | 440 | 393 | +0.010 | [-0.088, +0.107] | 0.8683 |
| low | 325 | 304 | +0.010 | [-0.105, +0.125] | 0.8842 |
| mid | 340 | 311 | +0.015 | [-0.099, +0.128] | 0.8327 |
| short | 1105 | 979 | +0.011 | [-0.050, +0.073] | 0.7608 |
| 1st half | 552 | 488 | +0.019 | [-0.068, +0.106] | 0.7198 |
| 2nd half | 553 | 491 | +0.004 | [-0.083, +0.091] | 0.9426 |
| XTIUSD@H1 | 1105 | 979 | +0.011 | [-0.050, +0.073] | 0.7608 |

Target before stop: 25% of events vs 22% baseline (excess +0.030, 90% CI [+0.010, +0.051]).
FDR: p 0.7608, BH q 1.0000 over 353 tests (every formation ever tested, the untested at p = 1).
Detected on 2860 bars of 51190; 1105 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 1495 trades, E -0.153R, 90% CI [-0.207, -0.100], PF 0.76, total -229.4R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XTIUSD@H1 | 1495 | -229.4 | 0.763 | 1 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |

_Run time 4 s._
