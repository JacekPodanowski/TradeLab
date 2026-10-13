# gap_fill_extension · REJECTED

Opening-gap fill then extension (continuation). Claim: with the detected side, 1.0 ATR within 12 bars.
Tracks: NAS100, US500 × M15. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.01 R, 90% CI top +0.02 < 0.1; as a trade -0.20R after costs on 4615

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 3291 | 1596 | -0.010 | [-0.041, +0.021] | 0.5886 |
| high | 1309 | 734 | -0.032 | [-0.083, +0.018] | 0.2926 |
| low | 983 | 593 | -0.021 | [-0.075, +0.034] | 0.5304 |
| mid | 999 | 671 | +0.029 | [-0.027, +0.085] | 0.3928 |
| long | 1581 | 817 | -0.026 | [-0.072, +0.020] | 0.3559 |
| short | 1710 | 917 | +0.004 | [-0.038, +0.047] | 0.8704 |
| 1st half | 1645 | 811 | -0.068 | [-0.111, -0.025] | 0.0096 |
| 2nd half | 1646 | 785 | +0.047 | [+0.002, +0.092] | 0.0827 |
| NAS100@M15 | 1671 | 1361 | -0.013 | [-0.053, +0.027] | 0.5962 |
| US500@M15 | 1620 | 1319 | -0.007 | [-0.048, +0.033] | 0.7595 |

Target before stop: 48% of events vs 49% baseline (excess -0.005, 90% CI [-0.020, +0.011]).
FDR: p 0.5886, BH q 1.0000 over 447 tests (every formation ever tested, the untested at p = 1).
Detected on 4934 bars of 518815; 3291 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 4615 trades, E -0.201R, 90% CI [-0.227, -0.175], PF 0.65, total -927.3R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| NAS100@M15 | 2357 | -349.7 | 0.729 | 0 | ok |
| US500@M15 | 2258 | -577.5 | 0.572 | 4 | ok |

_Run time 18 s._
