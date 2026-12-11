# us_index_open_gap_fill · REJECTED

US index open-gap fill (reversal). Claim: with the detected side, 1.0 ATR within 30 bars.
Tracks: US500, NAS100 × M5, M15. Tested 2026-11-09, period 2016-05 .. 2026-05 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.00 R, 90% CI top +0.04 < 0.1; as a trade -0.23R after costs on 4931

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 4985 | 1543 | +0.000 | [-0.035, +0.036] | 0.9982 |
| high | 1764 | 664 | +0.005 | [-0.052, +0.063] | 0.8796 |
| low | 1589 | 631 | -0.001 | [-0.061, +0.059] | 0.9767 |
| mid | 1632 | 763 | -0.005 | [-0.060, +0.051] | 0.8927 |
| long | 2190 | 670 | +0.051 | [-0.003, +0.105] | 0.1173 |
| short | 2795 | 878 | -0.040 | [-0.087, +0.007] | 0.1626 |
| 1st half | 2491 | 779 | -0.050 | [-0.099, -0.001] | 0.0914 |
| 2nd half | 2494 | 764 | +0.050 | [-0.001, +0.101] | 0.1077 |
| NAS100@M15 | 1351 | 1351 | +0.007 | [-0.038, +0.051] | 0.8049 |
| NAS100@M5 | 1373 | 1373 | -0.072 | [-0.116, -0.027] | 0.0077 |
| US500@M15 | 1129 | 1129 | +0.044 | [-0.005, +0.093] | 0.1400 |
| US500@M5 | 1132 | 1132 | +0.035 | [-0.013, +0.084] | 0.2325 |

Target before stop: 50% of events vs 50% baseline (excess -0.000, 90% CI [-0.018, +0.017]).
FDR: p 0.9982, BH q 1.0000 over 665 tests (every formation ever tested, the untested at p = 1).
Detected on 4985 bars of 2062781; 4985 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 4931 trades, E -0.226R, 90% CI [-0.261, -0.192], PF 0.62, total -1115.9R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| US500@M5 | 1093 | -356.5 | 0.483 | 39 | ok |
| US500@M15 | 1125 | -217.5 | 0.663 | 4 | ok |
| NAS100@M5 | 1364 | -351.9 | 0.578 | 9 | ok |
| NAS100@M15 | 1349 | -190.0 | 0.745 | 2 | ok |

_Run time 38 s._
