# mp_ib_extreme_order · REJECTED

Initial Balance extreme order (breakout). Claim: with the detected side, 1.0 ATR within 8 bars.
Tracks: NAS100, US500 × M15. Tested 2026-10-12, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.03 R, 90% CI top +0.06 < 0.1; as a trade -0.16R after costs on 5021

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 5028 | 2558 | +0.033 | [+0.006, +0.061] | 0.0485 |
| high | 1851 | 1058 | +0.010 | [-0.036, +0.056] | 0.7267 |
| low | 1707 | 1003 | +0.054 | [+0.009, +0.099] | 0.0496 |
| mid | 1470 | 983 | +0.039 | [-0.010, +0.088] | 0.1901 |
| long | 2522 | 1471 | +0.023 | [-0.017, +0.064] | 0.3439 |
| short | 2506 | 1465 | +0.043 | [+0.003, +0.084] | 0.0770 |
| 1st half | 2513 | 1282 | +0.005 | [-0.033, +0.044] | 0.8194 |
| 2nd half | 2515 | 1276 | +0.061 | [+0.021, +0.101] | 0.0111 |
| NAS100@M15 | 2503 | 2503 | +0.052 | [+0.020, +0.085] | 0.0085 |
| US500@M15 | 2525 | 2525 | +0.014 | [-0.018, +0.047] | 0.4747 |

Target before stop: 51% of events vs 50% baseline (excess +0.016, 90% CI [+0.002, +0.029]).
FDR: p 0.0485, BH q 0.2566 over 245 tests (every formation ever tested, the untested at p = 1).
Detected on 5028 bars of 518815; 5028 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 5021 trades, E -0.161R, 90% CI [-0.187, -0.134], PF 0.70, total -806.0R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| NAS100@M15 | 2501 | -207.2 | 0.838 | 2 | ok |
| US500@M15 | 2520 | -598.8 | 0.586 | 5 | ok |

_Run time 14 s._
