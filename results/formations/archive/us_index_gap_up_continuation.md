# us_index_gap_up_continuation · REJECTED

US index gap-up session continuation (continuation). Claim: with the detected side, 1.0 ATR within 48 bars.
Tracks: US500, NAS100 × M5. Tested 2026-11-09, period 2016-05 .. 2026-05 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.03 R, 90% CI top +0.07 < 0.1; as a trade -0.18R after costs on 1865

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 1865 | 1110 | +0.027 | [-0.019, +0.072] | 0.3359 |
| high | 923 | 571 | -0.029 | [-0.094, +0.035] | 0.4555 |
| low | 313 | 221 | +0.095 | [-0.006, +0.197] | 0.1226 |
| mid | 629 | 453 | +0.074 | [-0.001, +0.150] | 0.1031 |
| long | 1009 | 606 | -0.004 | [-0.065, +0.057] | 0.9144 |
| short | 856 | 506 | +0.063 | [-0.006, +0.131] | 0.1310 |
| 1st half | 932 | 563 | +0.050 | [-0.013, +0.114] | 0.1896 |
| 2nd half | 933 | 547 | +0.003 | [-0.063, +0.068] | 0.9461 |
| NAS100@M5 | 1046 | 1046 | +0.050 | [-0.000, +0.101] | 0.1031 |
| US500@M5 | 819 | 819 | -0.004 | [-0.062, +0.054] | 0.9090 |

Target before stop: 51% of events vs 50% baseline (excess +0.013, 90% CI [-0.010, +0.035]).
FDR: p 0.3359, BH q 0.7427 over 670 tests (every formation ever tested, the untested at p = 1).
Detected on 1865 bars of 1543988; 1865 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 1865 trades, E -0.183R, 90% CI [-0.225, -0.140], PF 0.66, total -340.4R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| US500@M5 | 819 | -215.4 | 0.544 | 0 | ok |
| NAS100@M5 | 1046 | -125.0 | 0.77 | 0 | ok |

_Run time 39 s._
