# sge_pm_auction_unwind_inverse · REJECTED

Gold gives back the Shanghai afternoon benchmark auction's buying (inverse) (flow). Claim: against the detected side, 0.5 ATR within 30m.
Tracks: XAUUSD × M5. Tested 2026-10-16, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: edge +0.03 R (q 0.039) doesn't pay: -0.30R after costs; with a 1.91-ATR stop -0.18R

## How it was tested

Together with [sge_pm_auction_unwind](sge_pm_auction_unwind.md), on the same events, each traded the other way against the other way's baseline: 2580 events, excess +0.026 R, 90% CI [+0.003, +0.048], p 0.0632, BH q 0.0391 (the same events and the same trial, so the inverse adds no test to the FDR total).

## Mini-backtest

The claim as a trade (1-ATR stop, target 0.5 ATR, closed at the horizon), after costs: 2580 trades, E -0.299R, 90% CI [-0.319, -0.279], PF 0.26, total -771.6R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@M5 | 2580 | -771.6 | 0.258 | 0 | ok |

Costs 0.381 ATR a round trip, so the claim was traded once more with a 1.91-ATR stop (5 x the costs): 2580 trades, E -0.178R, 90% CI [-0.193, -0.162], PF 0.27: rejected.
