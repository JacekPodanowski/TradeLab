# disc_ethusd_h1_252699_down02 · REJECTED

A tight range (1.5 ATR high to low) over 12 bars, before a 2-ATR move down within 6 bars (ETHUSD H1) (breakout). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: ETHUSD × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.03 R, 90% CI top +0.06 < 0.1; as a trade -0.37R after costs on 3802

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 2997 | 1828 | +0.025 | [-0.013, +0.064] | 0.2804 |
| high | 976 | 658 | +0.021 | [-0.050, +0.092] | 0.6301 |
| low | 1225 | 784 | +0.053 | [-0.008, +0.113] | 0.1537 |
| mid | 796 | 579 | -0.011 | [-0.079, +0.058] | 0.7944 |
| short | 2997 | 1828 | +0.025 | [-0.013, +0.064] | 0.2804 |
| 1st half | 1498 | 922 | -0.001 | [-0.060, +0.057] | 0.9686 |
| 2nd half | 1499 | 907 | +0.052 | [+0.002, +0.103] | 0.0889 |
| ETHUSD@H1 | 2997 | 1828 | +0.025 | [-0.013, +0.064] | 0.2804 |

Target before stop: 22% of events vs 20% baseline (excess +0.020, 90% CI [+0.008, +0.032]).
FDR: p 0.2804, BH q 0.7520 over 481 tests (every formation ever tested, the untested at p = 1).
Detected on 10767 bars of 58022; 2997 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 3802 trades, E -0.366R, 90% CI [-0.405, -0.326], PF 0.51, total -1389.8R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| ETHUSD@H1 | 3802 | -1389.8 | 0.512 | 766 | 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10) |

_Run time 6 s._
