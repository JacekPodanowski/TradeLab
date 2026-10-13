# disc_eurusd_h1_252699_up05 · REJECTED

A steady rise of 2.1 ATR over 12 bars, before a 2-ATR move up within 6 bars (EURUSD H1) (continuation). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: EURUSD × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.03 R, 90% CI top +0.02 < 0.1; as a trade -0.14R after costs on 2572

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 2115 | 1612 | -0.026 | [-0.069, +0.017] | 0.3132 |
| high | 593 | 492 | -0.011 | [-0.089, +0.068] | 0.8254 |
| low | 823 | 667 | -0.033 | [-0.102, +0.036] | 0.4268 |
| mid | 699 | 604 | -0.031 | [-0.105, +0.043] | 0.4928 |
| long | 2115 | 1612 | -0.026 | [-0.069, +0.017] | 0.3132 |
| 1st half | 1057 | 797 | -0.010 | [-0.070, +0.050] | 0.7765 |
| 2nd half | 1058 | 816 | -0.042 | [-0.103, +0.019] | 0.2567 |
| EURUSD@H1 | 2115 | 1612 | -0.026 | [-0.069, +0.017] | 0.3132 |

Target before stop: 19% of events vs 19% baseline (excess -0.001, 90% CI [-0.015, +0.012]).
FDR: p 0.3132, BH q 0.7268 over 301 tests (every formation ever tested, the untested at p = 1).
Detected on 6126 bars of 68978; 2115 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 2572 trades, E -0.138R, 90% CI [-0.176, -0.100], PF 0.77, total -355.5R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| EURUSD@H1 | 2572 | -355.5 | 0.775 | 2 | ok |

_Run time 5 s._
