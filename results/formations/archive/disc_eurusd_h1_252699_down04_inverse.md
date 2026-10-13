# disc_eurusd_h1_252699_down04_inverse · REJECTED

A steady fall of 2.1 ATR over 12 bars, before a 2-ATR move down within 6 bars (EURUSD H1) (inverse) (continuation). Claim: against the detected side, 2.0 ATR within 6 bars.
Tracks: EURUSD × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: edge +0.02 R (q 0.091) doesn't pay: -0.08R after costs

## How it was tested

Together with [disc_eurusd_h1_252699_down04](disc_eurusd_h1_252699_down04.md), on the same events, each traded the other way against the other way's baseline: 2335 events, excess +0.021 R, 90% CI [-0.019, +0.061], p 0.3811, BH q 0.0908 (the same events and the same trial, so the inverse adds no test to the FDR total).

## Mini-backtest

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 3291 trades, E -0.082R, 90% CI [-0.116, -0.048], PF 0.86, total -269.0R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| EURUSD@H1 | 3291 | -269.0 | 0.857 | 4 | ok |
