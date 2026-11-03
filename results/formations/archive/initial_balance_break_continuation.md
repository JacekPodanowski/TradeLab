# initial_balance_break_continuation · REJECTED

Initial-balance (first hour) break continuation (continuation). Claim: with the detected side, 1.0 ATR within 26 bars.
Tracks: NAS100, US500 × M15. Tested 2026-11-03, period 2016-05 .. 2026-05 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.00 R, 90% CI top +0.03 < 0.1; as a trade -0.17R after costs on 8353

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 5433 | 2497 | +0.003 | [-0.023, +0.030] | 0.8328 |
| high | 2032 | 1098 | +0.046 | [+0.002, +0.089] | 0.0817 |
| low | 1804 | 1016 | -0.003 | [-0.048, +0.041] | 0.9017 |
| mid | 1597 | 1028 | -0.043 | [-0.089, +0.003] | 0.1279 |
| long | 2982 | 1694 | -0.006 | [-0.041, +0.030] | 0.7954 |
| short | 2451 | 1410 | +0.014 | [-0.025, +0.054] | 0.5486 |
| 1st half | 2716 | 1251 | -0.001 | [-0.039, +0.036] | 0.9583 |
| 2nd half | 2717 | 1247 | +0.008 | [-0.030, +0.046] | 0.7266 |
| NAS100@M15 | 2607 | 2319 | +0.012 | [-0.021, +0.045] | 0.5604 |
| US500@M15 | 2826 | 2420 | -0.004 | [-0.036, +0.027] | 0.8216 |

Target before stop: 50% of events vs 50% baseline (excess +0.003, 90% CI [-0.010, +0.016]).
FDR: p 0.8328, BH q 1.0000 over 636 tests (every formation ever tested, the untested at p = 1).
Detected on 9223 bars of 518793; 5433 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 8353 trades, E -0.167R, 90% CI [-0.188, -0.146], PF 0.70, total -1394.8R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| NAS100@M15 | 3925 | -375.5 | 0.818 | 3 | ok |
| US500@M15 | 4428 | -1019.3 | 0.603 | 4 | ok |

_Run time 20 s._
