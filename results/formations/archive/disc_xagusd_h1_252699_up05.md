# disc_xagusd_h1_252699_up05 · REJECTED

A steady rise of 3.6 ATR over 12 bars, before a 2-ATR move up within 6 bars (XAGUSD H1) (continuation). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: XAGUSD × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: doesn't pay: excess +0.07 R (q 0.301), but as a trade -0.32R after costs, 90% CI top -0.28 < 0 on 1447

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 1136 | 982 | +0.074 | [+0.013, +0.134] | 0.0458 |
| high | 415 | 370 | +0.067 | [-0.032, +0.166] | 0.2662 |
| low | 358 | 331 | +0.040 | [-0.073, +0.152] | 0.5619 |
| mid | 363 | 334 | +0.115 | [+0.011, +0.219] | 0.0697 |
| long | 1136 | 982 | +0.074 | [+0.013, +0.134] | 0.0458 |
| 1st half | 568 | 491 | +0.093 | [+0.006, +0.181] | 0.0796 |
| 2nd half | 568 | 491 | +0.054 | [-0.030, +0.137] | 0.2919 |
| XAGUSD@H1 | 1136 | 982 | +0.074 | [+0.013, +0.134] | 0.0458 |

Target before stop: 21% of events vs 17% baseline (excess +0.040, 90% CI [+0.020, +0.060]).
FDR: p 0.0458, BH q 0.3015 over 429 tests (every formation ever tested, the untested at p = 1).
Detected on 3340 bars of 65500; 1136 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 1447 trades, E -0.321R, 90% CI [-0.365, -0.276], PF 0.49, total -464.0R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAGUSD@H1 | 1447 | -464.0 | 0.493 | 0 | ok |

_Run time 5 s._
