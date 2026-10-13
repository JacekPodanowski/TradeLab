# disc_eurusd_h4_252699_down01 · REJECTED

A steady rise of 2.0 ATR over 12 bars, before a 2-ATR move down within 6 bars (EURUSD H4) (reversal). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: EURUSD × H4. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.02 R, 90% CI top +0.08 < 0.1; as a trade -0.02R after costs on 1548

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 878 | 878 | +0.016 | [-0.052, +0.084] | 0.7064 |
| high | 234 | 234 | +0.065 | [-0.068, +0.197] | 0.4217 |
| low | 372 | 372 | -0.003 | [-0.110, +0.104] | 0.9658 |
| mid | 272 | 272 | -0.002 | [-0.120, +0.117] | 0.9828 |
| short | 878 | 878 | +0.016 | [-0.052, +0.084] | 0.7064 |
| 1st half | 439 | 439 | +0.027 | [-0.072, +0.125] | 0.6558 |
| 2nd half | 439 | 439 | +0.005 | [-0.090, +0.099] | 0.9369 |
| EURUSD@H4 | 878 | 878 | +0.016 | [-0.052, +0.084] | 0.7064 |

Target before stop: 20% of events vs 20% baseline (excess +0.001, 90% CI [-0.021, +0.023]).
FDR: p 0.7064, BH q 1.0000 over 365 tests (every formation ever tested, the untested at p = 1).
Detected on 3595 bars of 17259; 878 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 1548 trades, E -0.022R, 90% CI [-0.075, +0.030], PF 0.96, total -34.7R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| EURUSD@H4 | 1548 | -34.7 | 0.96 | 5 | ok |

_Run time 5 s._
