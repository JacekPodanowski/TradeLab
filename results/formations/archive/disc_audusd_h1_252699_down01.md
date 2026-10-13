# disc_audusd_h1_252699_down01 · REJECTED

A tight range (1.1 ATR high to low) over 12 bars, before a 2-ATR move down within 6 bars (AUDUSD H1) (breakout). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: AUDUSD × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.00 R, 90% CI top +0.03 < 0.1; as a trade -0.11R after costs on 4033

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 3309 | 2110 | -0.002 | [-0.036, +0.032] | 0.9367 |
| high | 848 | 642 | -0.030 | [-0.096, +0.037] | 0.4662 |
| low | 1456 | 1018 | +0.009 | [-0.044, +0.062] | 0.7764 |
| mid | 1005 | 804 | +0.006 | [-0.054, +0.067] | 0.8618 |
| short | 3309 | 2110 | -0.002 | [-0.036, +0.032] | 0.9367 |
| 1st half | 1654 | 1056 | -0.014 | [-0.062, +0.034] | 0.6258 |
| 2nd half | 1655 | 1055 | +0.011 | [-0.038, +0.059] | 0.7133 |
| AUDUSD@H1 | 3309 | 2110 | -0.002 | [-0.036, +0.032] | 0.9367 |

Target before stop: 20% of events vs 19% baseline (excess +0.008, 90% CI [-0.003, +0.019]).
FDR: p 0.9367, BH q 1.0000 over 448 tests (every formation ever tested, the untested at p = 1).
Detected on 10478 bars of 68978; 3309 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 4033 trades, E -0.110R, 90% CI [-0.142, -0.079], PF 0.82, total -445.3R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| AUDUSD@H1 | 4033 | -445.3 | 0.816 | 2 | ok |

_Run time 8 s._
