# bos_continuation_inverse · REJECTED

Break of structure continuation (inverse) (continuation). Claim: against the detected side, 1.0 ATR within 10 bars.
Tracks: XAUUSD, NAS100, EURUSD, GBPUSD × M15, H1. Tested 2026-11-08, period 2016-05 .. 2026-05 (the 6-month holdout untouched).

**Verdict:** rejected: edge +0.02 R (q 0.010) doesn't pay: -0.17R after costs

## How it was tested

Together with [bos_continuation](bos_continuation.md), on the same events, each traded the other way against the other way's baseline: 52857 events, excess +0.016 R, 90% CI [+0.008, +0.024], p 0.0005, BH q 0.0098 (the same events and the same trial, so the inverse adds no test to the FDR total).

## Mini-backtest

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 56466 trades, E -0.172R, 90% CI [-0.179, -0.165], PF 0.69, total -9723.3R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@M15 | 11085 | -2074.8 | 0.669 | 21 | ok |
| XAUUSD@H1 | 2714 | -317.8 | 0.783 | 3 | ok |
| NAS100@M15 | 10813 | -2841.7 | 0.546 | 322 | ok |
| NAS100@H1 | 2840 | -348.0 | 0.769 | 7 | ok |
| EURUSD@M15 | 11600 | -1901.6 | 0.705 | 26 | ok |
| EURUSD@H1 | 2905 | -219.6 | 0.855 | 3 | ok |
| GBPUSD@M15 | 11575 | -1811.2 | 0.715 | 33 | ok |
| GBPUSD@H1 | 2934 | -208.6 | 0.862 | 4 | ok |
