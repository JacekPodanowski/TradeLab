# disc_eurusd_h1_252699_up04 · REJECTED

A steady fall of 2.3 ATR over 12 bars, before a 2-ATR move up within 6 bars (EURUSD H1) (reversal). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: EURUSD × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: doesn't pay: excess +0.07 R (q 0.126), but as a trade -0.07R after costs, 90% CI top -0.03 < 0 on 2546

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 1826 | 1462 | +0.070 | [+0.022, +0.118] | 0.0159 |
| high | 544 | 457 | +0.039 | [-0.044, +0.122] | 0.4395 |
| low | 748 | 634 | +0.108 | [+0.031, +0.184] | 0.0209 |
| mid | 534 | 484 | +0.049 | [-0.039, +0.136] | 0.3625 |
| long | 1826 | 1462 | +0.070 | [+0.022, +0.118] | 0.0159 |
| 1st half | 913 | 727 | +0.045 | [-0.023, +0.113] | 0.2718 |
| 2nd half | 913 | 735 | +0.095 | [+0.027, +0.162] | 0.0209 |
| EURUSD@H1 | 1826 | 1462 | +0.070 | [+0.022, +0.118] | 0.0159 |

Target before stop: 22% of events vs 20% baseline (excess +0.018, 90% CI [+0.003, +0.034]).
FDR: p 0.0159, BH q 0.1257 over 301 tests (every formation ever tested, the untested at p = 1).
Detected on 4898 bars of 68978; 1826 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 2546 trades, E -0.073R, 90% CI [-0.113, -0.032], PF 0.87, total -185.6R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| EURUSD@H1 | 2546 | -185.6 | 0.874 | 3 | ok |

_Run time 5 s._
