# zscore_extreme_reversion_inverse · REJECTED

M1 Z-Score Extreme Reversion (inverse) (reversal). Claim: with the detected side, 0.8 ATR within 30 bars.
Tracks: XAUUSD × M1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: edge +0.02 R (q 0.000) doesn't pay: -0.62R after costs; with a 3.62-ATR stop -0.22R

## How it was tested

Together with [zscore_extreme_reversion](zscore_extreme_reversion.md), on the same events, each traded the other way against the other way's baseline: 107210 events, excess +0.018 R, 90% CI [+0.013, +0.023], p 0.0000, BH q 0.0000 (the same events and the same trial, so the inverse adds no test to the FDR total).

## Mini-backtest

The claim as a trade (1-ATR stop, target 0.8 ATR, closed at the horizon), after costs: 299453 trades, E -0.622R, 90% CI [-0.630, -0.614], PF 0.18, total -186335.1R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@M1 | 299453 | -186335.1 | 0.184 | 19129 | ok |

Costs 0.724 ATR a round trip, so the claim was traded once more with a 3.62-ATR stop (5 x the costs): 188998 trades, E -0.217R, 90% CI [-0.221, -0.213], PF 0.24: rejected.
