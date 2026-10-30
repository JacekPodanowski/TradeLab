# london_outer_level_take · REJECTED

London/Asia outer level taken by NY (directional) (continuation). Claim: with the detected side, 1.0 ATR within 24 bars.
Tracks: NAS100, US500 × M5, M15. Tested 2026-10-30, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.02 R, 90% CI top +0.00 < 0.1; as a trade -0.24R after costs on 10244

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 10282 | 2576 | -0.020 | [-0.044, +0.004] | 0.1612 |
| high | 5129 | 1589 | -0.012 | [-0.046, +0.022] | 0.5581 |
| low | 1786 | 715 | -0.072 | [-0.122, -0.022] | 0.0187 |
| mid | 3367 | 1362 | -0.006 | [-0.044, +0.032] | 0.7928 |
| long | 5658 | 1861 | -0.025 | [-0.060, +0.009] | 0.2301 |
| short | 4624 | 1632 | -0.014 | [-0.053, +0.024] | 0.5409 |
| 1st half | 5140 | 1289 | -0.053 | [-0.086, -0.020] | 0.0084 |
| 2nd half | 5142 | 1287 | +0.012 | [-0.022, +0.047] | 0.5554 |
| NAS100@M15 | 2570 | 2570 | -0.027 | [-0.060, +0.005] | 0.1690 |
| NAS100@M5 | 2573 | 2573 | -0.002 | [-0.034, +0.031] | 0.9237 |
| US500@M15 | 2569 | 2569 | -0.032 | [-0.065, +0.000] | 0.1015 |
| US500@M5 | 2570 | 2570 | -0.020 | [-0.053, +0.012] | 0.3061 |

Target before stop: 49% of events vs 50% baseline (excess -0.010, 90% CI [-0.022, +0.002]).
FDR: p 0.1612, BH q 0.5368 over 628 tests (every formation ever tested, the untested at p = 1).
Detected on 10282 bars of 2062410; 10282 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 10244 trades, E -0.240R, 90% CI [-0.262, -0.218], PF 0.58, total -2457.8R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| NAS100@M5 | 2569 | -471.8 | 0.668 | 4 | ok |
| NAS100@M15 | 2568 | -380.1 | 0.728 | 2 | ok |
| US500@M5 | 2546 | -891.7 | 0.429 | 24 | ok |
| US500@M15 | 2561 | -714.1 | 0.529 | 8 | ok |

_Run time 45 s._
