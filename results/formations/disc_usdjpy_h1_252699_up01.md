# disc_usdjpy_h1_252699_up01 · REJECTED

A tight range (0.6 ATR high to low) over 12 bars, before a 2-ATR move up within 6 bars (USDJPY H1) (breakout). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: USDJPY × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.00 R, 90% CI top +0.03 < 0.1; as a trade -0.11R after costs on 4556

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 3533 | 2142 | -0.000 | [-0.033, +0.032] | 0.9813 |
| high | 982 | 692 | -0.017 | [-0.079, +0.044] | 0.6434 |
| low | 1571 | 1011 | -0.001 | [-0.050, +0.048] | 0.9799 |
| mid | 980 | 765 | +0.017 | [-0.047, +0.081] | 0.6619 |
| long | 3533 | 2142 | -0.000 | [-0.033, +0.032] | 0.9813 |
| 1st half | 1766 | 1052 | +0.003 | [-0.043, +0.048] | 0.9246 |
| 2nd half | 1767 | 1090 | -0.004 | [-0.050, +0.043] | 0.9007 |
| USDJPY@H1 | 3533 | 2142 | -0.000 | [-0.033, +0.032] | 0.9813 |

Target before stop: 18% of events vs 18% baseline (excess +0.001, 90% CI [-0.010, +0.011]).
FDR: p 0.9813, BH q 1.0000 over 329 tests (every formation ever tested, the untested at p = 1).
Detected on 11879 bars of 68978; 3533 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 4556 trades, E -0.108R, 90% CI [-0.137, -0.080], PF 0.81, total -493.6R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| USDJPY@H1 | 4556 | -493.6 | 0.814 | 8 | ok |

_Run time 6 s._
