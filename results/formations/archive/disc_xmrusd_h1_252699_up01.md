# disc_xmrusd_h1_252699_up01 · REJECTED

A tight range (1.2 ATR high to low) over 12 bars, before a 2-ATR move up within 6 bars (XMRUSD H1) (breakout). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: XMRUSD × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.08 R, 90% CI top -0.01 < 0.1; as a trade -0.64R after costs on 1083

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 762 | 318 | -0.083 | [-0.153, -0.013] | 0.0527 |
| high | 251 | 118 | -0.117 | [-0.226, -0.008] | 0.0766 |
| low | 256 | 120 | -0.072 | [-0.191, +0.047] | 0.3164 |
| mid | 255 | 141 | -0.060 | [-0.190, +0.071] | 0.4506 |
| long | 762 | 318 | -0.083 | [-0.153, -0.013] | 0.0527 |
| 1st half | 381 | 156 | -0.026 | [-0.125, +0.073] | 0.6631 |
| 2nd half | 381 | 163 | -0.140 | [-0.240, -0.039] | 0.0228 |
| XMRUSD@H1 | 762 | 318 | -0.083 | [-0.153, -0.013] | 0.0527 |

Target before stop: 15% of events vs 16% baseline (excess -0.015, 90% CI [-0.037, +0.007]).
FDR: p 0.0527, BH q 0.3359 over 517 tests (every formation ever tested, the untested at p = 1).
Detected on 3475 bars of 11366; 762 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 1083 trades, E -0.639R, 90% CI [-0.675, -0.603], PF 0.14, total -692.0R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XMRUSD@H1 | 1083 | -692.0 | 0.145 | 0 | 104 of 120 months without bars (2016-04 .. 2024-11) |

_Run time 2 s._
