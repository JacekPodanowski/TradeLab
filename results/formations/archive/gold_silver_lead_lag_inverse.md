# gold_silver_lead_lag_inverse · REJECTED

Gold leads silver (short-horizon cross-metal spillover) (inverse) (flow). Claim: against the detected side, 1.0 ATR within 6 bars.
Tracks: XAGUSD × M1, M5, M15. Tested 2026-11-11, period 2016-05 .. 2026-05 (the 6-month holdout untouched).

**Verdict:** rejected: edge +0.01 R (q 0.016) doesn't pay: -0.57R after costs; with a 3.25-ATR stop -0.26R

## How it was tested

Together with [gold_silver_lead_lag](gold_silver_lead_lag.md), on the same events, each traded the other way against the other way's baseline: 72262 events, excess +0.011 R, 90% CI [+0.005, +0.017], p 0.0028, BH q 0.0157 (the same events and the same trial, so the inverse adds no test to the FDR total).

## Mini-backtest

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 86355 trades, E -0.570R, 90% CI [-0.586, -0.555], PF 0.22, total -49250.1R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAGUSD@M1 | 24093 | -14509.0 | 0.2 | 4303 | ok |
| XAGUSD@M5 | 32762 | -19194.5 | 0.212 | 2885 | ok |
| XAGUSD@M15 | 29500 | -15546.5 | 0.255 | 1260 | ok |

Costs 0.65 ATR a round trip, so the claim was traded once more with a 3.25-ATR stop (5 x the costs): 73588 trades, E -0.265R, 90% CI [-0.272, -0.257], PF 0.2: rejected.
