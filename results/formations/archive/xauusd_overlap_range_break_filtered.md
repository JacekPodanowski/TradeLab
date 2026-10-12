# xauusd_overlap_range_break_filtered · REJECTED

Gold low-wick range break during the London/NY overlap (breakout). Claim: with the detected side, 1.0 ATR within 20 bars.
Tracks: XAUUSD × M15. Tested 2026-10-12, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.06 R, 90% CI top -0.01 < 0.1; as a trade -0.23R after costs on 1731

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 1354 | 1268 | -0.058 | [-0.102, -0.014] | 0.0298 |
| high | 363 | 349 | -0.103 | [-0.190, -0.017] | 0.0487 |
| low | 538 | 509 | -0.043 | [-0.113, +0.026] | 0.3061 |
| mid | 453 | 438 | -0.040 | [-0.117, +0.038] | 0.3992 |
| long | 743 | 743 | -0.054 | [-0.114, +0.006] | 0.1399 |
| short | 611 | 611 | -0.063 | [-0.130, +0.003] | 0.1178 |
| 1st half | 677 | 633 | -0.029 | [-0.091, +0.034] | 0.4482 |
| 2nd half | 677 | 635 | -0.088 | [-0.150, -0.025] | 0.0212 |
| XAUUSD@M15 | 1354 | 1268 | -0.058 | [-0.102, -0.014] | 0.0298 |

Target before stop: 47% of events vs 49% baseline (excess -0.027, 90% CI [-0.050, -0.005]).
FDR: p 0.0298, BH q 0.1693 over 246 tests (every formation ever tested, the untested at p = 1).
Detected on 1810 bars of 261868; 1354 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 1731 trades, E -0.233R, 90% CI [-0.271, -0.195], PF 0.61, total -403.4R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@M15 | 1731 | -403.4 | 0.613 | 4 | ok |

_Run time 10 s._
