# disc_solusd_h1_252699_down01 · REJECTED

A tight range (0.4 ATR high to low) over 12 bars, before a 2-ATR move down within 6 bars (SOLUSD H1) (breakout). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: SOLUSD × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.03 R, 90% CI top +0.07 < 0.1; as a trade -0.55R after costs on 2389

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 2045 | 998 | +0.025 | [-0.019, +0.069] | 0.3496 |
| high | 651 | 351 | +0.044 | [-0.031, +0.118] | 0.3365 |
| low | 794 | 445 | -0.010 | [-0.081, +0.062] | 0.8254 |
| mid | 600 | 387 | +0.051 | [-0.035, +0.137] | 0.3292 |
| short | 2045 | 998 | +0.025 | [-0.019, +0.069] | 0.3496 |
| 1st half | 1022 | 489 | +0.045 | [-0.020, +0.111] | 0.2566 |
| 2nd half | 1023 | 510 | +0.005 | [-0.054, +0.064] | 0.8894 |
| SOLUSD@H1 | 2045 | 998 | +0.025 | [-0.019, +0.069] | 0.3496 |

Target before stop: 21% of events vs 19% baseline (excess +0.022, 90% CI [+0.008, +0.037]).
FDR: p 0.3496, BH q 0.8046 over 508 tests (every formation ever tested, the untested at p = 1).
Detected on 8154 bars of 34374; 2045 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 2389 trades, E -0.552R, 90% CI [-0.596, -0.508], PF 0.35, total -1318.7R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| SOLUSD@H1 | 2389 | -1318.7 | 0.346 | 2564 | 71 of 120 months without bars (2016-04 .. 2022-02); 1 thin months (2022-03) |

_Run time 4 s._
