# disc_audusd_h1_252699_down04 · REJECTED

A steady fall of 2.1 ATR over 12 bars, before a 2-ATR move down within 6 bars (AUDUSD H1) (continuation). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: AUDUSD × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.04 R, 90% CI top -0.00 < 0.1; as a trade -0.13R after costs on 3217

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 2663 | 1809 | -0.040 | [-0.078, -0.003] | 0.0785 |
| high | 810 | 601 | +0.009 | [-0.061, +0.078] | 0.8367 |
| low | 1006 | 767 | -0.101 | [-0.160, -0.042] | 0.0050 |
| mid | 847 | 694 | -0.015 | [-0.080, +0.051] | 0.7149 |
| short | 2663 | 1809 | -0.040 | [-0.078, -0.003] | 0.0785 |
| 1st half | 1331 | 905 | -0.020 | [-0.073, +0.033] | 0.5396 |
| 2nd half | 1332 | 904 | -0.060 | [-0.114, -0.007] | 0.0616 |
| AUDUSD@H1 | 2663 | 1809 | -0.040 | [-0.078, -0.003] | 0.0785 |

Target before stop: 18% of events vs 18% baseline (excess -0.007, 90% CI [-0.019, +0.005]).
FDR: p 0.0785, BH q 0.4280 over 448 tests (every formation ever tested, the untested at p = 1).
Detected on 8840 bars of 68978; 2663 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 3217 trades, E -0.126R, 90% CI [-0.160, -0.092], PF 0.79, total -404.5R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| AUDUSD@H1 | 3217 | -404.5 | 0.79 | 3 | ok |

_Run time 7 s._
