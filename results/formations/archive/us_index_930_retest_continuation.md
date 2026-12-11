# us_index_930_retest_continuation · REJECTED

US index 09:30 wide-body candle retest continuation (continuation). Claim: with the detected side, 1.2 ATR within 24 bars.
Tracks: NAS100, US500 × M15. Tested 2026-11-06, period 2016-05 .. 2026-05 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.02 R, 90% CI top +0.06 < 0.1; as a trade -0.15R after costs on 3973

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.2 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 3728 | 2097 | +0.023 | [-0.011, +0.057] | 0.2687 |
| high | 1088 | 657 | +0.005 | [-0.058, +0.068] | 0.8927 |
| low | 1596 | 1020 | +0.008 | [-0.042, +0.058] | 0.8002 |
| mid | 1044 | 754 | +0.065 | [+0.003, +0.127] | 0.0845 |
| long | 1927 | 1274 | +0.032 | [-0.017, +0.082] | 0.2801 |
| short | 1801 | 1214 | +0.013 | [-0.037, +0.063] | 0.6727 |
| 1st half | 1863 | 1045 | +0.023 | [-0.024, +0.070] | 0.4163 |
| 2nd half | 1865 | 1052 | +0.023 | [-0.027, +0.073] | 0.4513 |
| NAS100@M15 | 1833 | 1664 | +0.034 | [-0.007, +0.076] | 0.1701 |
| US500@M15 | 1895 | 1716 | +0.012 | [-0.029, +0.052] | 0.6292 |

Target before stop: 47% of events vs 46% baseline (excess +0.010, 90% CI [-0.005, +0.026]).
FDR: p 0.2687, BH q 0.6798 over 651 tests (every formation ever tested, the untested at p = 1).
Detected on 4209 bars of 518793; 3728 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.2 ATR, closed at the horizon), after costs: 3973 trades, E -0.151R, 90% CI [-0.183, -0.119], PF 0.74, total -600.2R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| NAS100@M15 | 1960 | -185.0 | 0.832 | 2 | ok |
| US500@M15 | 2013 | -415.2 | 0.656 | 13 | ok |

_Run time 15 s._
