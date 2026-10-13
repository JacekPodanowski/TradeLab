# disc_eurusd_h1_252699_down05 · REJECTED

A steady rise of 3.1 ATR over 12 bars, before a 2-ATR move down within 6 bars (EURUSD H1) (reversal). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: EURUSD × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.02 R, 90% CI top +0.07 < 0.1; as a trade -0.08R after costs on 1920

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 1341 | 1112 | +0.017 | [-0.037, +0.070] | 0.6083 |
| high | 406 | 355 | +0.045 | [-0.053, +0.142] | 0.4480 |
| low | 508 | 448 | +0.035 | [-0.053, +0.124] | 0.5123 |
| mid | 427 | 393 | -0.032 | [-0.127, +0.062] | 0.5732 |
| short | 1341 | 1112 | +0.017 | [-0.037, +0.070] | 0.6083 |
| 1st half | 670 | 548 | -0.032 | [-0.105, +0.041] | 0.4729 |
| 2nd half | 671 | 565 | +0.065 | [-0.013, +0.143] | 0.1687 |
| EURUSD@H1 | 1341 | 1112 | +0.017 | [-0.037, +0.070] | 0.6083 |

Target before stop: 20% of events vs 20% baseline (excess -0.006, 90% CI [-0.024, +0.011]).
FDR: p 0.6083, BH q 0.9298 over 301 tests (every formation ever tested, the untested at p = 1).
Detected on 3428 bars of 68978; 1341 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 1920 trades, E -0.080R, 90% CI [-0.125, -0.035], PF 0.86, total -153.6R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| EURUSD@H1 | 1920 | -153.6 | 0.863 | 1 | ok |

_Run time 6 s._
