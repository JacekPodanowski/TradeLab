# prior_bar_breach_commitment · REJECTED

Prior-bar breach commitment (breakout). Claim: with the detected side, 1.0 ATR within 6 bars.
Tracks: NAS100, US500 × H1, H4. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.00 R, 90% CI top +0.01 < 0.1; as a trade -0.16R after costs on 37085

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 27239 | 2581 | -0.002 | [-0.012, +0.008] | 0.7819 |
| high | 9234 | 1333 | -0.012 | [-0.029, +0.005] | 0.2409 |
| low | 10178 | 1440 | +0.005 | [-0.010, +0.019] | 0.6156 |
| mid | 7827 | 1557 | +0.003 | [-0.016, +0.021] | 0.8123 |
| long | 13711 | 2579 | -0.003 | [-0.020, +0.014] | 0.7680 |
| short | 13528 | 2579 | -0.000 | [-0.017, +0.017] | 0.9839 |
| 1st half | 13619 | 1283 | -0.007 | [-0.021, +0.006] | 0.3821 |
| 2nd half | 13620 | 1299 | +0.004 | [-0.010, +0.018] | 0.6418 |
| NAS100@H1 | 11069 | 2581 | +0.000 | [-0.013, +0.013] | 0.9969 |
| NAS100@H4 | 2538 | 1841 | -0.018 | [-0.048, +0.012] | 0.3178 |
| US500@H1 | 11084 | 2581 | +0.004 | [-0.009, +0.017] | 0.5795 |
| US500@H4 | 2548 | 1828 | -0.019 | [-0.048, +0.010] | 0.2881 |

Target before stop: 41% of events vs 41% baseline (excess +0.002, 90% CI [-0.003, +0.008]).
FDR: p 0.7819, BH q 1.0000 over 512 tests (every formation ever tested, the untested at p = 1).
Detected on 51886 bars of 165317; 27239 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 37085 trades, E -0.161R, 90% CI [-0.171, -0.151], PF 0.69, total -5961.7R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| NAS100@H1 | 14173 | -1692.3 | 0.756 | 24 | ok |
| NAS100@H4 | 4214 | -385.6 | 0.822 | 5 | ok |
| US500@H1 | 14558 | -3283.6 | 0.581 | 57 | ok |
| US500@H4 | 4140 | -600.2 | 0.726 | 13 | ok |

_Run time 32 s._
