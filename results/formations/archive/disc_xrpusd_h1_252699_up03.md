# disc_xrpusd_h1_252699_up03 · REJECTED

A steady fall of 2.7 ATR over 12 bars, before a 2-ATR move up within 6 bars (XRPUSD H1) (reversal). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: XRPUSD × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.01 R, 90% CI top +0.04 < 0.1; as a trade -0.61R after costs on 2111

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 1358 | 1007 | -0.009 | [-0.060, +0.042] | 0.7728 |
| high | 424 | 326 | +0.013 | [-0.079, +0.105] | 0.8101 |
| low | 513 | 402 | -0.039 | [-0.126, +0.048] | 0.4654 |
| mid | 421 | 356 | +0.004 | [-0.084, +0.093] | 0.9333 |
| long | 1358 | 1007 | -0.009 | [-0.060, +0.042] | 0.7728 |
| 1st half | 679 | 519 | +0.035 | [-0.035, +0.105] | 0.4136 |
| 2nd half | 679 | 489 | -0.053 | [-0.127, +0.022] | 0.2430 |
| XRPUSD@H1 | 1358 | 1007 | -0.009 | [-0.060, +0.042] | 0.7728 |

Target before stop: 13% of events vs 15% baseline (excess -0.020, 90% CI [-0.035, -0.005]).
FDR: p 0.7728, BH q - over 497 tests (every formation ever tested, the untested at p = 1).
Detected on 4080 bars of 51345; 1358 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 2111 trades, E -0.606R, 90% CI [-0.636, -0.576], PF 0.19, total -1278.4R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XRPUSD@H1 | 2111 | -1278.4 | 0.188 | 4 | 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...) |

_Run time 4 s._
