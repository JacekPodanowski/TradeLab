# disc_btcusd_h1_252699_down02 · REJECTED

A tight range (1.2 ATR high to low) over 12 bars, before a 2-ATR move down within 6 bars (BTCUSD H1) (breakout). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: BTCUSD × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.00 R, 90% CI top +0.04 < 0.1; as a trade -0.28R after costs on 4234

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 3275 | 1934 | +0.003 | [-0.031, +0.038] | 0.8690 |
| high | 1113 | 720 | -0.012 | [-0.070, +0.045] | 0.7230 |
| low | 1284 | 800 | +0.023 | [-0.033, +0.078] | 0.5007 |
| mid | 878 | 635 | -0.004 | [-0.074, +0.066] | 0.9197 |
| short | 3275 | 1934 | +0.003 | [-0.031, +0.038] | 0.8690 |
| 1st half | 1637 | 975 | -0.020 | [-0.072, +0.032] | 0.5246 |
| 2nd half | 1638 | 959 | +0.027 | [-0.020, +0.073] | 0.3403 |
| BTCUSD@H1 | 3275 | 1934 | +0.003 | [-0.031, +0.038] | 0.8690 |

Target before stop: 20% of events vs 18% baseline (excess +0.018, 90% CI [+0.007, +0.030]).
FDR: p 0.8690, BH q 1.0000 over 341 tests (every formation ever tested, the untested at p = 1).
Detected on 12112 bars of 59557; 3275 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 4234 trades, E -0.282R, 90% CI [-0.315, -0.250], PF 0.58, total -1195.5R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| BTCUSD@H1 | 4234 | -1195.5 | 0.584 | 369 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |

_Run time 9 s._
