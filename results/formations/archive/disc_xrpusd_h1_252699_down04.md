# disc_xrpusd_h1_252699_down04 · REJECTED

A steady fall of 2.8 ATR over 12 bars, before a 2-ATR move down within 6 bars (XRPUSD H1) (continuation). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: XRPUSD × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.02 R, 90% CI top +0.05 < 0.1; as a trade -0.73R after costs on 1297

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 1123 | 877 | -0.015 | [-0.076, +0.045] | 0.6805 |
| high | 359 | 288 | -0.081 | [-0.185, +0.022] | 0.1954 |
| low | 406 | 336 | +0.121 | [+0.015, +0.227] | 0.0611 |
| mid | 358 | 308 | -0.103 | [-0.208, +0.001] | 0.1047 |
| short | 1123 | 877 | -0.015 | [-0.076, +0.045] | 0.6805 |
| 1st half | 561 | 455 | +0.009 | [-0.080, +0.098] | 0.8698 |
| 2nd half | 562 | 422 | -0.039 | [-0.122, +0.044] | 0.4355 |
| XRPUSD@H1 | 1123 | 877 | -0.015 | [-0.076, +0.045] | 0.6805 |

Target before stop: 24% of events vs 18% baseline (excess +0.052, 90% CI [+0.031, +0.073]).
FDR: p 0.6805, BH q 1.0000 over 497 tests (every formation ever tested, the untested at p = 1).
Detected on 3290 bars of 51345; 1123 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 1297 trades, E -0.728R, 90% CI [-0.784, -0.672], PF 0.24, total -944.3R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XRPUSD@H1 | 1297 | -944.3 | 0.243 | 904 | 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...) |

_Run time 4 s._
