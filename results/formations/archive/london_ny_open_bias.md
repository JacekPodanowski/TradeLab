# london_ny_open_bias · REJECTED

NY open position vs London midpoint predicts first break (continuation). Claim: with the detected side, 1.0 ATR within 12 bars.
Tracks: NAS100, US500 × M15, M30. Tested 2026-11-09, period 2016-05 .. 2026-05 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.02 R, 90% CI top +0.04 < 0.1; as a trade -0.30R after costs on 15986

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 11938 | 2578 | +0.017 | [-0.006, +0.040] | 0.2175 |
| high | 3920 | 1048 | +0.005 | [-0.035, +0.045] | 0.8416 |
| low | 4547 | 1208 | +0.037 | [+0.002, +0.073] | 0.0848 |
| mid | 3471 | 1125 | +0.005 | [-0.033, +0.044] | 0.8230 |
| long | 6762 | 1875 | +0.018 | [-0.015, +0.050] | 0.3761 |
| short | 5176 | 1498 | +0.017 | [-0.021, +0.054] | 0.4612 |
| 1st half | 5969 | 1294 | +0.024 | [-0.007, +0.056] | 0.2088 |
| 2nd half | 5969 | 1285 | +0.010 | [-0.023, +0.044] | 0.6099 |
| NAS100@M15 | 3034 | 2577 | +0.023 | [-0.006, +0.052] | 0.1924 |
| NAS100@M30 | 2951 | 2578 | +0.029 | [-0.000, +0.058] | 0.1052 |
| US500@M15 | 3016 | 2576 | +0.020 | [-0.010, +0.049] | 0.2680 |
| US500@M30 | 2937 | 2576 | -0.003 | [-0.032, +0.027] | 0.8776 |

Target before stop: 50% of events vs 50% baseline (excess +0.009, 90% CI [-0.003, +0.020]).
FDR: p 0.2175, BH q 0.6087 over 669 tests (every formation ever tested, the untested at p = 1).
Detected on 25700 bars of 780184; 11938 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 15986 trades, E -0.303R, 90% CI [-0.322, -0.284], PF 0.49, total -4844.4R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| NAS100@M15 | 4635 | -1283.7 | 0.531 | 70 | ok |
| NAS100@M30 | 3386 | -579.4 | 0.685 | 5 | ok |
| US500@M15 | 4575 | -1926.4 | 0.344 | 246 | ok |
| US500@M30 | 3390 | -1054.8 | 0.477 | 56 | ok |

_Run time 29 s._
