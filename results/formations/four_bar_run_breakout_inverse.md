# four_bar_run_breakout_inverse · REJECTED

Four-bar run continuation (inverse) (continuation). Claim: against the detected side, 1.0 ATR within 20 bars.
Tracks: XAUUSD, NAS100, US500 × M5, M15. Tested 2026-10-15, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: edge +0.04 R (q 0.000) doesn't pay: -0.31R after costs; with a 1.83-ATR stop -0.22R

## How it was tested

Together with [four_bar_run_breakout](four_bar_run_breakout.md), on the same events, each traded the other way against the other way's baseline: 22988 events, excess +0.037 R, 90% CI [+0.025, +0.049], p 0.0000, BH q 0.0000 (the same events and the same trial, so the inverse adds no test to the FDR total).

## Mini-backtest

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 24022 trades, E -0.313R, 90% CI [-0.325, -0.302], PF 0.49, total -7525.6R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@M5 | 6829 | -1897.6 | 0.55 | 13 | ok |
| XAUUSD@M15 | 2423 | -348.2 | 0.738 | 3 | ok |
| NAS100@M5 | 6135 | -2039.6 | 0.458 | 550 | ok |
| NAS100@M15 | 2307 | -498.9 | 0.62 | 75 | ok |
| US500@M5 | 4425 | -2063.8 | 0.313 | 941 | ok |
| US500@M15 | 1903 | -677.4 | 0.44 | 117 | ok |

Costs 0.367 ATR a round trip, so the claim was traded once more with a 1.83-ATR stop (5 x the costs): 24266 trades, E -0.222R, 90% CI [-0.231, -0.213], PF 0.5: rejected.
