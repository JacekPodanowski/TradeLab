# disc_xmrusd_h1_252699_down02 · REJECTED

A tight range (1.3 ATR high to low) over 12 bars, before a 2-ATR move down within 6 bars (XMRUSD H1) (breakout). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: XMRUSD × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.03 R, 90% CI top +0.03 < 0.1; as a trade -1.03R after costs on 1395

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 738 | 324 | -0.034 | [-0.097, +0.030] | 0.3859 |
| high | 242 | 121 | +0.028 | [-0.083, +0.140] | 0.6733 |
| low | 247 | 127 | -0.046 | [-0.154, +0.062] | 0.4836 |
| mid | 249 | 136 | -0.082 | [-0.190, +0.027] | 0.2144 |
| short | 738 | 324 | -0.034 | [-0.097, +0.030] | 0.3859 |
| 1st half | 369 | 161 | -0.081 | [-0.172, +0.011] | 0.1466 |
| 2nd half | 369 | 163 | +0.013 | [-0.076, +0.103] | 0.8047 |
| XMRUSD@H1 | 738 | 324 | -0.034 | [-0.097, +0.030] | 0.3859 |

Target before stop: 13% of events vs 15% baseline (excess -0.022, 90% CI [-0.041, -0.002]).
FDR: p 0.3859, BH q 0.8132 over 517 tests (every formation ever tested, the untested at p = 1).
Detected on 3379 bars of 11366; 738 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 1395 trades, E -1.034R, 90% CI [-1.075, -0.992], PF 0.09, total -1441.9R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XMRUSD@H1 | 1395 | -1441.9 | 0.086 | 612 | 104 of 120 months without bars (2016-04 .. 2024-11) |

_Run time 2 s._
