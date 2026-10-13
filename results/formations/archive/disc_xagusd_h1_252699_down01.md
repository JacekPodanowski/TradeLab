# disc_xagusd_h1_252699_down01 · REJECTED

A tight range (1.1 ATR high to low) over 12 bars, before a 2-ATR move down within 6 bars (XAGUSD H1) (breakout). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: XAGUSD × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: edge +0.06 R (q 0.062) doesn't pay: -0.54R after costs; with a 3.06-ATR stop -0.15R

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 3111 | 2070 | +0.060 | [+0.025, +0.094] | 0.0046 |
| high | 950 | 709 | +0.081 | [+0.021, +0.141] | 0.0274 |
| low | 1270 | 928 | +0.063 | [+0.007, +0.119] | 0.0629 |
| mid | 891 | 709 | +0.032 | [-0.033, +0.097] | 0.4144 |
| short | 3111 | 2070 | +0.060 | [+0.025, +0.094] | 0.0046 |
| 1st half | 1555 | 1026 | +0.049 | [+0.001, +0.096] | 0.0936 |
| 2nd half | 1556 | 1044 | +0.071 | [+0.020, +0.121] | 0.0209 |
| XAGUSD@H1 | 3111 | 2070 | +0.060 | [+0.025, +0.094] | 0.0046 |

Target before stop: 19% of events vs 19% baseline (excess +0.007, 90% CI [-0.004, +0.018]).
FDR: p 0.0046, BH q 0.0621 over 429 tests (every formation ever tested, the untested at p = 1).
Detected on 10399 bars of 65500; 3111 events after the no-overlap rule.

## Mini-backtest

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 5018 trades, E -0.545R, 90% CI [-0.572, -0.517], PF 0.34, total -2732.7R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAGUSD@H1 | 5018 | -2732.7 | 0.342 | 31 | ok |

Costs 0.613 ATR a round trip, so the claim was traded once more with a 3.06-ATR stop (5 x the costs): 3431 trades, E -0.152R, 90% CI [-0.167, -0.138], PF 0.49: rejected.

_Run time 11 s._
