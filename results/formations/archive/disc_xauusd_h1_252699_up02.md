# disc_xauusd_h1_252699_up02 · REJECTED

A tight range (0.9 ATR high to low) over 12 bars, before a 2-ATR move up within 6 bars (XAUUSD H1) (breakout). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: XAUUSD × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.01 R, 90% CI top +0.04 < 0.1; as a trade -0.08R after costs on 3707

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 2869 | 1975 | +0.009 | [-0.027, +0.045] | 0.6906 |
| high | 798 | 625 | -0.001 | [-0.067, +0.065] | 0.9827 |
| low | 1253 | 910 | +0.018 | [-0.038, +0.075] | 0.5949 |
| mid | 818 | 674 | +0.003 | [-0.064, +0.071] | 0.9344 |
| long | 2869 | 1975 | +0.009 | [-0.027, +0.045] | 0.6906 |
| 1st half | 1434 | 976 | -0.009 | [-0.059, +0.041] | 0.7643 |
| 2nd half | 1435 | 999 | +0.027 | [-0.026, +0.079] | 0.4011 |
| XAUUSD@H1 | 2869 | 1975 | +0.009 | [-0.027, +0.045] | 0.6906 |

Target before stop: 19% of events vs 19% baseline (excess +0.001, 90% CI [-0.011, +0.012]).
FDR: p 0.6906, BH q 0.9581 over 284 tests (every formation ever tested, the untested at p = 1).
Detected on 9113 bars of 65510; 2869 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 3707 trades, E -0.076R, 90% CI [-0.107, -0.045], PF 0.86, total -281.8R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@H1 | 3707 | -281.8 | 0.863 | 2 | ok |

_Run time 6 s._
