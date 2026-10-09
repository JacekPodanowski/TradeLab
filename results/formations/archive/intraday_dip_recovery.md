# intraday_dip_recovery · REJECTED

Dip below the open by the average red-day drop recovers into the close (reversal). Claim: with the detected side, 1.0 ATR within 30 bars.
Tracks: US500, NAS100 × M15, H1. Tested 2026-10-09, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.00 R, 90% CI top +0.03 < 0.1; as a trade -0.14R after costs on 6243

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 3609 | 1154 | -0.003 | [-0.038, +0.031] | 0.8829 |
| high | 2059 | 778 | +0.015 | [-0.030, +0.060] | 0.5809 |
| low | 525 | 268 | -0.065 | [-0.150, +0.021] | 0.2145 |
| mid | 1025 | 537 | -0.008 | [-0.069, +0.053] | 0.8318 |
| long | 3609 | 1154 | -0.003 | [-0.038, +0.031] | 0.8829 |
| 1st half | 1804 | 581 | +0.002 | [-0.047, +0.051] | 0.9425 |
| 2nd half | 1805 | 573 | -0.008 | [-0.057, +0.040] | 0.7791 |
| NAS100@H1 | 708 | 708 | +0.004 | [-0.058, +0.066] | 0.9238 |
| NAS100@M15 | 1087 | 982 | -0.011 | [-0.061, +0.039] | 0.7087 |
| US500@H1 | 719 | 719 | -0.026 | [-0.087, +0.035] | 0.4800 |
| US500@M15 | 1095 | 980 | +0.016 | [-0.034, +0.065] | 0.5957 |

Target before stop: 51% of events vs 51% baseline (excess -0.001, 90% CI [-0.018, +0.016]).
FDR: p 0.8829, BH q 1.0000 over 202 tests (every formation ever tested, the untested at p = 1).
Detected on 6492 bars of 646506; 3609 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 6243 trades, E -0.143R, 90% CI [-0.169, -0.117], PF 0.73, total -893.8R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| US500@M15 | 1842 | -390.5 | 0.604 | 0 | ok |
| US500@H1 | 1284 | -195.3 | 0.714 | 2 | ok |
| NAS100@M15 | 1840 | -238.7 | 0.75 | 1 | ok |
| NAS100@H1 | 1277 | -69.3 | 0.891 | 6 | ok |

_Run time 132 s._
