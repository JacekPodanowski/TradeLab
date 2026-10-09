# overnight_gap_last_half_hour_continuation · REJECTED

Overnight gap continues into the last half hour (continuation). Claim: with the detected side, 1.0 ATR within 13 bars.
Tracks: NAS100, US500 × M30. Tested 2026-10-09, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.04 R, 90% CI top -0.01 < 0.1; as a trade -0.20R after costs on 5136

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 5140 | 2576 | -0.040 | [-0.067, -0.013] | 0.0144 |
| high | 1766 | 982 | -0.058 | [-0.104, -0.012] | 0.0391 |
| low | 1822 | 1042 | -0.037 | [-0.081, +0.008] | 0.1734 |
| mid | 1552 | 989 | -0.024 | [-0.071, +0.023] | 0.3997 |
| long | 2870 | 1565 | -0.035 | [-0.072, +0.001] | 0.1125 |
| short | 2270 | 1264 | -0.046 | [-0.088, -0.005] | 0.0657 |
| 1st half | 2569 | 1289 | -0.042 | [-0.080, -0.003] | 0.0725 |
| 2nd half | 2571 | 1287 | -0.039 | [-0.077, -0.000] | 0.0959 |
| NAS100@M30 | 2574 | 2574 | -0.026 | [-0.058, +0.006] | 0.1860 |
| US500@M30 | 2566 | 2566 | -0.054 | [-0.087, -0.022] | 0.0058 |

Target before stop: 48% of events vs 50% baseline (excess -0.020, 90% CI [-0.034, -0.007]).
FDR: p 0.0144, BH q 0.1271 over 203 tests (every formation ever tested, the untested at p = 1).
Detected on 5140 bars of 260050; 5140 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 5136 trades, E -0.201R, 90% CI [-0.227, -0.175], PF 0.65, total -1032.6R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| NAS100@M30 | 2573 | -370.1 | 0.736 | 1 | ok |
| US500@M30 | 2563 | -662.5 | 0.562 | 3 | ok |

_Run time 53 s._
