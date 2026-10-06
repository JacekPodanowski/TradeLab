# pdh_pdl_break_continuation_inverse · REJECTED

A first close beyond yesterday's high or low runs on (stop cascade) (inverse) (continuation). Claim: against the detected side, 1.0 ATR within 4h.
Tracks: XAUUSD, NAS100, EURUSD, GBPUSD, USDJPY, XTIUSD, BTCUSD × M15. Tested 2026-10-06, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: edge +0.02 R (q 0.039) doesn't pay: -0.21R after costs

## How it was tested

Together with [pdh_pdl_break_continuation](pdh_pdl_break_continuation.md), on the same events and baseline with the claim reversed, so its event study is that one's, negated: 15641 events, excess +0.023 R, 90% CI [+0.010, +0.036], p 0.0042, BH q 0.0385 (the same trial: its p-value is two-sided, so the inverse adds no test to the FDR total).

## Mini-backtest

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 20520 trades, E -0.213R, 90% CI [-0.225, -0.202], PF 0.63, total -4377.8R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@M15 | 2783 | -561.4 | 0.644 | 1 | ok |
| NAS100@M15 | 3197 | -415.5 | 0.756 | 4 | ok |
| EURUSD@M15 | 3160 | -489.0 | 0.72 | 3 | ok |
| GBPUSD@M15 | 3161 | -527.9 | 0.699 | 7 | ok |
| USDJPY@M15 | 3097 | -771.2 | 0.589 | 2 | ok |
| XTIUSD@M15 | 2546 | -719.8 | 0.522 | 7 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |
| BTCUSD@M15 | 2576 | -893.1 | 0.452 | 158 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
