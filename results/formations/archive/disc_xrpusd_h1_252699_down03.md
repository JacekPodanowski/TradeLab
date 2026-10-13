# disc_xrpusd_h1_252699_down03 · REJECTED

A steady rise of 2.0 ATR over 12 bars, before a 2-ATR move down within 6 bars (XRPUSD H1) (reversal). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: XRPUSD × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.02 R, 90% CI top +0.06 < 0.1; as a trade -0.75R after costs on 2166

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 1732 | 1179 | +0.015 | [-0.031, +0.061] | 0.5858 |
| high | 508 | 374 | -0.037 | [-0.117, +0.044] | 0.4535 |
| low | 644 | 476 | +0.025 | [-0.050, +0.101] | 0.5832 |
| mid | 580 | 457 | +0.050 | [-0.032, +0.132] | 0.3173 |
| short | 1732 | 1179 | +0.015 | [-0.031, +0.061] | 0.5858 |
| 1st half | 866 | 605 | +0.011 | [-0.053, +0.075] | 0.7796 |
| 2nd half | 866 | 574 | +0.020 | [-0.047, +0.086] | 0.6273 |
| XRPUSD@H1 | 1732 | 1179 | +0.015 | [-0.031, +0.061] | 0.5858 |

Target before stop: 18% of events vs 18% baseline (excess -0.008, 90% CI [-0.023, +0.007]).
FDR: p 0.5858, BH q 0.9722 over 497 tests (every formation ever tested, the untested at p = 1).
Detected on 5610 bars of 51345; 1732 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 2166 trades, E -0.746R, 90% CI [-0.785, -0.708], PF 0.20, total -1616.6R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XRPUSD@H1 | 2166 | -1616.6 | 0.196 | 2079 | 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...) |

_Run time 4 s._
