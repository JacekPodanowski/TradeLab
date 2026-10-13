# dual_keltner_counter_inverse · REJECTED

Dual Keltner channels two-step counter-trend (inverse) (reversal). Claim: against the detected side, 1.0 ATR within 10 bars.
Tracks: XAUUSD, NAS100, EURUSD × M15, H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: edge +0.02 R (q 0.035) doesn't pay: -0.15R after costs

## How it was tested

Together with [dual_keltner_counter](dual_keltner_counter.md), on the same events, each traded the other way against the other way's baseline: 20430 events, excess +0.022 R, 90% CI [+0.010, +0.033], p 0.0014, BH q 0.0354 (the same events and the same trial, so the inverse adds no test to the FDR total).

## Mini-backtest

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 23931 trades, E -0.151R, 90% CI [-0.161, -0.141], PF 0.72, total -3613.3R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@M15 | 6004 | -884.1 | 0.725 | 7 | ok |
| XAUUSD@H1 | 1450 | -156.3 | 0.793 | 1 | ok |
| NAS100@M15 | 6534 | -1215.7 | 0.659 | 53 | ok |
| NAS100@H1 | 1596 | -205.0 | 0.751 | 2 | ok |
| EURUSD@M15 | 6761 | -1050.5 | 0.719 | 7 | ok |
| EURUSD@H1 | 1586 | -101.7 | 0.871 | 4 | ok |
