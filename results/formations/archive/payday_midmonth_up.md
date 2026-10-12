# payday_midmonth_up · REJECTED

Mid-month payday drift (timing). Claim: with the detected side, 1.0 ATR within 24 bars.
Tracks: NAS100, US500 × M15, M30. Tested 2026-10-12, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: doesn't pay: excess -0.05 R (q 0.888), but as a trade -0.22R after costs, 90% CI top -0.09 < 0 on 336

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 336 | 84 | -0.050 | [-0.201, +0.101] | 0.5817 |
| high | 90 | 31 | +0.071 | [-0.208, +0.349] | 0.6696 |
| low | 126 | 38 | -0.089 | [-0.340, +0.162] | 0.5532 |
| mid | 120 | 43 | -0.100 | [-0.330, +0.130] | 0.4674 |
| long | 336 | 84 | -0.050 | [-0.201, +0.101] | 0.5817 |
| 1st half | 168 | 42 | -0.134 | [-0.350, +0.082] | 0.3020 |
| 2nd half | 168 | 42 | +0.034 | [-0.183, +0.250] | 0.7954 |
| NAS100@M15 | 84 | 84 | -0.085 | [-0.267, +0.097] | 0.4404 |
| NAS100@M30 | 84 | 84 | -0.083 | [-0.266, +0.099] | 0.4493 |
| US500@M15 | 84 | 84 | +0.016 | [-0.167, +0.198] | 0.8873 |
| US500@M30 | 84 | 84 | -0.048 | [-0.231, +0.134] | 0.6613 |

Target before stop: 49% of events vs 51% baseline (excess -0.025, 90% CI [-0.101, +0.050]).
FDR: p 0.5817, BH q 0.8877 over 261 tests (every formation ever tested, the untested at p = 1).
Detected on 336 bars of 780266; 336 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 336 trades, E -0.216R, 90% CI [-0.347, -0.085], PF 0.60, total -72.6R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| NAS100@M15 | 84 | -15.6 | 0.645 | 0 | ok |
| NAS100@M30 | 84 | -12.7 | 0.706 | 0 | ok |
| US500@M15 | 84 | -26.2 | 0.457 | 0 | ok |
| US500@M30 | 84 | -18.0 | 0.599 | 0 | ok |

_Run time 18 s._
