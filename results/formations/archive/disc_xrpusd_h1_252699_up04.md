# disc_xrpusd_h1_252699_up04 · REJECTED

A steady rise of 3.3 ATR over 12 bars, before a 2-ATR move up within 6 bars (XRPUSD H1) (continuation). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: XRPUSD × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.01 R, 90% CI top +0.06 < 0.1; as a trade -0.62R after costs on 1075

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 802 | 672 | -0.014 | [-0.088, +0.059] | 0.7481 |
| high | 257 | 218 | +0.024 | [-0.103, +0.151] | 0.7571 |
| low | 288 | 255 | +0.048 | [-0.081, +0.177] | 0.5404 |
| mid | 257 | 233 | -0.122 | [-0.246, +0.002] | 0.1042 |
| long | 802 | 672 | -0.014 | [-0.088, +0.059] | 0.7481 |
| 1st half | 401 | 344 | +0.004 | [-0.103, +0.111] | 0.9507 |
| 2nd half | 401 | 329 | -0.033 | [-0.134, +0.069] | 0.5957 |
| XRPUSD@H1 | 802 | 672 | -0.014 | [-0.088, +0.059] | 0.7481 |

Target before stop: 22% of events vs 15% baseline (excess +0.068, 90% CI [+0.044, +0.093]).
FDR: p 0.7481, BH q - over 497 tests (every formation ever tested, the untested at p = 1).
Detected on 2239 bars of 51345; 802 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 1075 trades, E -0.617R, 90% CI [-0.665, -0.569], PF 0.22, total -663.1R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XRPUSD@H1 | 1075 | -663.1 | 0.221 | 2 | 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...) |

_Run time 4 s._
