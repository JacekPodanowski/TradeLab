# sge_am_auction_unwind_inverse · REJECTED

Gold gives back the Shanghai morning benchmark auction's buying (inverse) (flow). Claim: against the detected side, 0.5 ATR within 30m.
Tracks: XAUUSD × M5. Tested 2026-10-16, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: edge +0.06 R (q 0.002) doesn't pay: -0.22R after costs; with a 1.67-ATR stop -0.13R

## How it was tested

Together with [sge_am_auction_unwind](sge_am_auction_unwind.md), on the same events, each traded the other way against the other way's baseline: 2579 events, excess +0.057 R, 90% CI [+0.035, +0.078], p 0.0000, BH q 0.0016 (the same events and the same trial, so the inverse adds no test to the FDR total).

## Mini-backtest

The claim as a trade (1-ATR stop, target 0.5 ATR, closed at the horizon), after costs: 2578 trades, E -0.217R, 90% CI [-0.237, -0.198], PF 0.36, total -559.8R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@M5 | 2578 | -559.8 | 0.361 | 1 | ok |

Costs 0.334 ATR a round trip, so the claim was traded once more with a 1.67-ATR stop (5 x the costs): 2578 trades, E -0.129R, 90% CI [-0.143, -0.115], PF 0.39: rejected.
