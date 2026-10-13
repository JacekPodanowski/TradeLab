# disc_xauusd_h1_252699_down04 · REJECTED

A steady fall of 2.3 ATR over 12 bars, before a 2-ATR move down within 6 bars (XAUUSD H1) (continuation). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: XAUUSD × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.00 R, 90% CI top +0.05 < 0.1; as a trade -0.10R after costs on 2662

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 2139 | 1578 | +0.004 | [-0.039, +0.046] | 0.8819 |
| high | 707 | 558 | +0.006 | [-0.070, +0.082] | 0.8964 |
| low | 868 | 696 | -0.012 | [-0.079, +0.055] | 0.7712 |
| mid | 564 | 473 | +0.025 | [-0.055, +0.105] | 0.6019 |
| short | 2139 | 1578 | +0.004 | [-0.039, +0.046] | 0.8819 |
| 1st half | 1069 | 786 | -0.019 | [-0.078, +0.040] | 0.6048 |
| 2nd half | 1070 | 792 | +0.026 | [-0.035, +0.088] | 0.4826 |
| XAUUSD@H1 | 2139 | 1578 | +0.004 | [-0.039, +0.046] | 0.8819 |

Target before stop: 20% of events vs 18% baseline (excess +0.013, 90% CI [-0.001, +0.026]).
FDR: p 0.8819, BH q 1.0000 over 284 tests (every formation ever tested, the untested at p = 1).
Detected on 6884 bars of 65510; 2139 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 2662 trades, E -0.104R, 90% CI [-0.142, -0.065], PF 0.82, total -275.9R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@H1 | 2662 | -275.9 | 0.824 | 2 | ok |

_Run time 5 s._
