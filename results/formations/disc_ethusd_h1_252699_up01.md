# disc_ethusd_h1_252699_up01 · REJECTED

A tight range (0.5 ATR high to low) over 12 bars, before a 2-ATR move up within 6 bars (ETHUSD H1) (breakout). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: ETHUSD × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.00 R, 90% CI top +0.04 < 0.1; as a trade -0.33R after costs on 4698

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 3512 | 1976 | +0.002 | [-0.032, +0.036] | 0.9135 |
| high | 1090 | 693 | +0.026 | [-0.031, +0.084] | 0.4512 |
| low | 1458 | 878 | -0.037 | [-0.093, +0.019] | 0.2709 |
| mid | 964 | 667 | +0.035 | [-0.027, +0.098] | 0.3547 |
| long | 3512 | 1976 | +0.002 | [-0.032, +0.036] | 0.9135 |
| 1st half | 1756 | 994 | -0.021 | [-0.070, +0.028] | 0.4846 |
| 2nd half | 1756 | 983 | +0.025 | [-0.022, +0.073] | 0.3776 |
| ETHUSD@H1 | 3512 | 1976 | +0.002 | [-0.032, +0.036] | 0.9135 |

Target before stop: 16% of events vs 17% baseline (excess -0.006, 90% CI [-0.016, +0.004]).
FDR: p 0.9135, BH q 1.0000 over 481 tests (every formation ever tested, the untested at p = 1).
Detected on 13149 bars of 58022; 3512 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 4698 trades, E -0.326R, 90% CI [-0.354, -0.298], PF 0.50, total -1532.8R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| ETHUSD@H1 | 4698 | -1532.8 | 0.497 | 35 | 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10) |

_Run time 5 s._
