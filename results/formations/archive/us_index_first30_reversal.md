# us_index_first30_reversal · REJECTED

Large first-30-minute move -> late-session reversal (US index) (reversal). Claim: against the detected side, 1.0 ATR within 20 bars.
Tracks: US500, NAS100 × M15. Tested 2026-11-10, period 2016-05 .. 2026-05 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.06 R, 90% CI top -0.00 < 0.1; as a trade -0.13R after costs on 1298

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 1114 | 787 | -0.060 | [-0.117, -0.003] | 0.0811 |
| high | 603 | 406 | -0.005 | [-0.083, +0.073] | 0.9147 |
| low | 203 | 175 | -0.110 | [-0.231, +0.012] | 0.1380 |
| mid | 308 | 249 | -0.135 | [-0.240, -0.031] | 0.0334 |
| long | 567 | 420 | -0.027 | [-0.108, +0.053] | 0.5743 |
| short | 547 | 392 | -0.094 | [-0.176, -0.013] | 0.0575 |
| 1st half | 557 | 398 | -0.073 | [-0.152, +0.006] | 0.1269 |
| 2nd half | 557 | 389 | -0.047 | [-0.129, +0.035] | 0.3439 |
| NAS100@M15 | 783 | 764 | -0.082 | [-0.141, -0.023] | 0.0215 |
| US500@M15 | 331 | 321 | -0.009 | [-0.099, +0.082] | 0.8769 |

Target before stop: 47% of events vs 50% baseline (excess -0.030, 90% CI [-0.058, -0.002]).
FDR: p 0.0811, BH q 0.3803 over 675 tests (every formation ever tested, the untested at p = 1).
Detected on 1343 bars of 518793; 1114 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 1298 trades, E -0.134R, 90% CI [-0.185, -0.083], PF 0.76, total -173.9R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| US500@M15 | 376 | -40.1 | 0.801 | 1 | ok |
| NAS100@M15 | 922 | -133.7 | 0.742 | 0 | ok |

_Run time 14 s._
