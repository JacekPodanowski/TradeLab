# disc_xrpusd_h1_252699_up02 · REJECTED

A tight range (1.5 ATR high to low) over 12 bars, before a 2-ATR move up within 6 bars (XRPUSD H1) (breakout). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: XRPUSD × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.01 R, 90% CI top +0.05 < 0.1; as a trade -0.64R after costs on 3173

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 2472 | 1423 | +0.013 | [-0.027, +0.052] | 0.5989 |
| high | 723 | 470 | +0.078 | [+0.009, +0.147] | 0.0616 |
| low | 956 | 623 | +0.006 | [-0.062, +0.073] | 0.8936 |
| mid | 793 | 552 | -0.039 | [-0.105, +0.028] | 0.3385 |
| long | 2472 | 1423 | +0.013 | [-0.027, +0.052] | 0.5989 |
| 1st half | 1236 | 721 | +0.007 | [-0.049, +0.063] | 0.8303 |
| 2nd half | 1236 | 702 | +0.018 | [-0.038, +0.074] | 0.5956 |
| XRPUSD@H1 | 2472 | 1423 | +0.013 | [-0.027, +0.052] | 0.5989 |

Target before stop: 18% of events vs 15% baseline (excess +0.029, 90% CI [+0.016, +0.041]).
FDR: p 0.5989, BH q 0.9692 over 497 tests (every formation ever tested, the untested at p = 1).
Detected on 9480 bars of 51345; 2472 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 3173 trades, E -0.638R, 90% CI [-0.664, -0.611], PF 0.18, total -2023.4R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XRPUSD@H1 | 3173 | -2023.4 | 0.181 | 10 | 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...) |

_Run time 4 s._
