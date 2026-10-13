# disc_xrpusd_h1_252699_down02 · REJECTED

A tight range (1.4 ATR high to low) over 12 bars, before a 2-ATR move down within 6 bars (XRPUSD H1) (breakout). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: XRPUSD × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.01 R, 90% CI top +0.05 < 0.1; as a trade -0.75R after costs on 2791

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 2583 | 1462 | +0.013 | [-0.026, +0.051] | 0.5818 |
| high | 769 | 459 | +0.028 | [-0.040, +0.096] | 0.5015 |
| low | 1020 | 633 | +0.017 | [-0.047, +0.081] | 0.6643 |
| mid | 794 | 538 | -0.007 | [-0.076, +0.062] | 0.8752 |
| short | 2583 | 1462 | +0.013 | [-0.026, +0.051] | 0.5818 |
| 1st half | 1291 | 759 | -0.009 | [-0.065, +0.047] | 0.7941 |
| 2nd half | 1292 | 704 | +0.035 | [-0.019, +0.088] | 0.2849 |
| XRPUSD@H1 | 2583 | 1462 | +0.013 | [-0.026, +0.051] | 0.5818 |

Target before stop: 20% of events vs 18% baseline (excess +0.019, 90% CI [+0.006, +0.032]).
FDR: p 0.5818, BH q 0.9783 over 497 tests (every formation ever tested, the untested at p = 1).
Detected on 9612 bars of 51345; 2583 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 2791 trades, E -0.748R, 90% CI [-0.787, -0.709], PF 0.22, total -2088.6R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XRPUSD@H1 | 2791 | -2088.6 | 0.219 | 3485 | 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...) |

_Run time 5 s._
