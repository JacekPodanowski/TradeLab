# orb_internal_direction_continuation · REJECTED

ORB bar internal direction predicts first break (continuation). Claim: with the detected side, 1.0 ATR within 30 bars.
Tracks: NAS100, US500 × M15. Tested 2026-11-09, period 2016-05 .. 2026-05 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.00 R, 90% CI top +0.02 < 0.1; as a trade -0.21R after costs on 5122

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 5130 | 2577 | -0.004 | [-0.030, +0.023] | 0.8126 |
| high | 2404 | 1355 | -0.013 | [-0.052, +0.027] | 0.5981 |
| low | 1120 | 697 | +0.000 | [-0.054, +0.054] | 0.9970 |
| mid | 1606 | 1064 | +0.007 | [-0.038, +0.051] | 0.8096 |
| long | 2667 | 1617 | -0.019 | [-0.058, +0.020] | 0.4137 |
| short | 2463 | 1515 | +0.013 | [-0.027, +0.053] | 0.5963 |
| 1st half | 2564 | 1290 | -0.010 | [-0.047, +0.027] | 0.6636 |
| 2nd half | 2566 | 1287 | +0.002 | [-0.036, +0.040] | 0.9269 |
| NAS100@M15 | 2571 | 2571 | -0.004 | [-0.037, +0.028] | 0.8270 |
| US500@M15 | 2559 | 2559 | -0.003 | [-0.036, +0.029] | 0.8650 |

Target before stop: 50% of events vs 50% baseline (excess -0.002, 90% CI [-0.015, +0.011]).
FDR: p 0.8126, BH q 1.0000 over 669 tests (every formation ever tested, the untested at p = 1).
Detected on 5130 bars of 518793; 5130 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 5122 trades, E -0.207R, 90% CI [-0.232, -0.182], PF 0.64, total -1058.6R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| NAS100@M15 | 2569 | -355.9 | 0.744 | 2 | ok |
| US500@M15 | 2553 | -702.7 | 0.537 | 6 | ok |

_Run time 12 s._
