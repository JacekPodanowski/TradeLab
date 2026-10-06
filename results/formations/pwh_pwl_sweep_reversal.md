# pwh_pwl_sweep_reversal · REJECTED

Previous-week high/low sweep and reversal (reversal). Claim: with the detected side, 1.5 ATR within 2d.
Tracks: EURUSD, GBPUSD, USDJPY, XAUUSD × H1. Tested 2026-10-06, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.02 R, 90% CI top +0.06 < 0.1; as a trade -0.10R after costs on 4648

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.5 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 2446 | 1585 | +0.016 | [-0.026, +0.057] | 0.5279 |
| high | 981 | 743 | -0.005 | [-0.069, +0.060] | 0.9050 |
| low | 715 | 590 | +0.003 | [-0.072, +0.078] | 0.9455 |
| mid | 750 | 657 | +0.055 | [-0.018, +0.128] | 0.2171 |
| long | 1157 | 916 | -0.001 | [-0.060, +0.057] | 0.9751 |
| short | 1289 | 1016 | +0.031 | [-0.025, +0.088] | 0.3646 |
| 1st half | 1223 | 790 | -0.030 | [-0.087, +0.027] | 0.3899 |
| 2nd half | 1223 | 795 | +0.062 | [+0.001, +0.122] | 0.0931 |
| EURUSD@H1 | 619 | 615 | +0.074 | [-0.006, +0.154] | 0.1297 |
| GBPUSD@H1 | 612 | 610 | -0.030 | [-0.110, +0.050] | 0.5343 |
| USDJPY@H1 | 607 | 602 | -0.022 | [-0.101, +0.058] | 0.6523 |
| XAUUSD@H1 | 608 | 605 | +0.041 | [-0.039, +0.121] | 0.4021 |

Target before stop: 38% of events vs 38% baseline (excess +0.008, 90% CI [-0.008, +0.025]).
FDR: p 0.5279, BH q 0.8314 over 111 tests (every formation ever tested, the untested at p = 1).
Detected on 5642 bars of 268384; 2446 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.5 ATR, closed at the horizon), after costs: 4648 trades, E -0.102R, 90% CI [-0.133, -0.070], PF 0.84, total -472.0R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| EURUSD@H1 | 1201 | -43.4 | 0.94 | 0 | ok |
| GBPUSD@H1 | 1163 | -156.4 | 0.792 | 0 | ok |
| USDJPY@H1 | 1178 | -146.9 | 0.808 | 0 | ok |
| XAUUSD@H1 | 1106 | -125.3 | 0.822 | 2 | ok |

_Run time 72 s._
