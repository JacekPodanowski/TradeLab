# silver_r12_last_half_hour_momentum · REJECTED

Silver last-half-hour momentum after a strong 12th half-hour (continuation). Claim: with the detected side, 1.0 ATR within 1 bars.
Tracks: XAGUSD × M30. Tested 2026-10-17, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.00 R, 90% CI top +0.02 < 0.1; as a trade -0.47R after costs on 2434

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 2450 | 2450 | +0.004 | [-0.010, +0.019] | 0.6327 |
| high | 910 | 910 | +0.011 | [-0.015, +0.037] | 0.4874 |
| low | 799 | 799 | -0.005 | [-0.028, +0.019] | 0.7538 |
| mid | 741 | 741 | +0.006 | [-0.020, +0.032] | 0.7232 |
| long | 1248 | 1248 | -0.001 | [-0.021, +0.019] | 0.9392 |
| short | 1202 | 1202 | +0.010 | [-0.011, +0.031] | 0.4512 |
| 1st half | 1225 | 1225 | -0.007 | [-0.027, +0.013] | 0.5867 |
| 2nd half | 1225 | 1225 | +0.015 | [-0.006, +0.036] | 0.2433 |
| XAGUSD@M30 | 2450 | 2450 | +0.004 | [-0.010, +0.019] | 0.6327 |

Target before stop: 4% of events vs 4% baseline (excess +0.008, 90% CI [+0.001, +0.015]).
FDR: p 0.6327, BH q 0.9433 over 583 tests (every formation ever tested, the untested at p = 1).
Detected on 2450 bars of 130912; 2450 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 2434 trades, E -0.470R, 90% CI [-0.485, -0.454], PF 0.08, total -1143.4R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAGUSD@M30 | 2434 | -1143.4 | 0.082 | 16 | ok |

_Run time 6 s._
