# disc_xrpusd_h1_252699_down01 · REJECTED

A tight range (0.4 ATR high to low) over 12 bars, before a 2-ATR move down within 6 bars (XRPUSD H1) (breakout). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: XRPUSD × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.03 R, 90% CI top +0.07 < 0.1; as a trade -0.79R after costs on 3002

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 2653 | 1460 | +0.033 | [-0.005, +0.071] | 0.1522 |
| high | 752 | 458 | +0.051 | [-0.018, +0.121] | 0.2255 |
| low | 1075 | 653 | +0.069 | [+0.008, +0.130] | 0.0623 |
| mid | 826 | 551 | -0.030 | [-0.099, +0.038] | 0.4664 |
| short | 2653 | 1460 | +0.033 | [-0.005, +0.071] | 0.1522 |
| 1st half | 1326 | 726 | +0.013 | [-0.039, +0.066] | 0.6760 |
| 2nd half | 1327 | 735 | +0.053 | [-0.002, +0.108] | 0.1134 |
| XRPUSD@H1 | 2653 | 1460 | +0.033 | [-0.005, +0.071] | 0.1522 |

Target before stop: 19% of events vs 18% baseline (excess +0.011, 90% CI [-0.001, +0.024]).
FDR: p 0.1522, BH q 0.5718 over 497 tests (every formation ever tested, the untested at p = 1).
Detected on 9739 bars of 51345; 2653 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 3002 trades, E -0.788R, 90% CI [-0.823, -0.752], PF 0.19, total -2364.5R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XRPUSD@H1 | 3002 | -2364.5 | 0.192 | 3830 | 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...) |

_Run time 5 s._
