# round_number_breakout · REJECTED

Round-number grid breakout continuation (breakout). Claim: with the detected side, 1.0 ATR within 48 bars.
Tracks: XAUUSD, NAS100, US500 × H1. Tested 2026-10-12, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.00 R, 90% CI top +0.03 < 0.1; as a trade -0.12R after costs on 8714

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 3512 | 2015 | +0.001 | [-0.028, +0.030] | 0.9626 |
| high | 1423 | 934 | +0.009 | [-0.038, +0.056] | 0.7505 |
| low | 1075 | 785 | +0.038 | [-0.014, +0.089] | 0.2310 |
| mid | 1014 | 778 | -0.050 | [-0.102, +0.003] | 0.1198 |
| long | 1830 | 1369 | -0.010 | [-0.050, +0.031] | 0.6950 |
| short | 1682 | 1230 | +0.012 | [-0.030, +0.054] | 0.6333 |
| 1st half | 1756 | 1103 | +0.026 | [-0.015, +0.068] | 0.2919 |
| 2nd half | 1756 | 913 | -0.025 | [-0.066, +0.017] | 0.3257 |
| NAS100@H1 | 1658 | 1419 | -0.006 | [-0.047, +0.034] | 0.7961 |
| US500@H1 | 1126 | 1066 | +0.008 | [-0.040, +0.057] | 0.7809 |
| XAUUSD@H1 | 728 | 713 | +0.006 | [-0.056, +0.067] | 0.8782 |

Target before stop: 50% of events vs 50% baseline (excess -0.000, 90% CI [-0.015, +0.015]).
FDR: p 0.9626, BH q 1.0000 over 253 tests (every formation ever tested, the untested at p = 1).
Detected on 10345 bars of 196650; 3512 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 8714 trades, E -0.124R, 90% CI [-0.143, -0.106], PF 0.77, total -1083.8R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@H1 | 1369 | -50.2 | 0.928 | 1 | ok |
| NAS100@H1 | 4786 | -607.6 | 0.767 | 9 | ok |
| US500@H1 | 2559 | -425.9 | 0.699 | 7 | ok |

_Run time 18 s._
