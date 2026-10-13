# disc_eurusd_h1_252699_up03 · REJECTED

A tight range (1.5 ATR high to low) over 12 bars, before a 2-ATR move up within 6 bars (EURUSD H1) (breakout). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: EURUSD × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.00 R, 90% CI top +0.03 < 0.1; as a trade -0.11R after costs on 3594

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 2992 | 2014 | -0.002 | [-0.038, +0.033] | 0.9146 |
| high | 787 | 608 | +0.033 | [-0.037, +0.102] | 0.4394 |
| low | 1280 | 947 | -0.019 | [-0.074, +0.036] | 0.5756 |
| mid | 925 | 767 | -0.009 | [-0.072, +0.053] | 0.8066 |
| long | 2992 | 2014 | -0.002 | [-0.038, +0.033] | 0.9146 |
| 1st half | 1496 | 987 | +0.031 | [-0.019, +0.082] | 0.3093 |
| 2nd half | 1496 | 1028 | -0.036 | [-0.086, +0.014] | 0.2348 |
| EURUSD@H1 | 2992 | 2014 | -0.002 | [-0.038, +0.033] | 0.9146 |

Target before stop: 18% of events vs 18% baseline (excess -0.003, 90% CI [-0.015, +0.008]).
FDR: p 0.9146, BH q 1.0000 over 301 tests (every formation ever tested, the untested at p = 1).
Detected on 9485 bars of 68978; 2992 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 3594 trades, E -0.107R, 90% CI [-0.139, -0.074], PF 0.82, total -384.0R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| EURUSD@H1 | 3594 | -384.0 | 0.818 | 6 | ok |

_Run time 7 s._
