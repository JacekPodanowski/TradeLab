# prev_bar_high_break_extension_inverse · REJECTED

Previous-bar high/low break extension (inverse) (continuation). Claim: against the detected side, 0.5 ATR within 4 bars.
Tracks: NAS100, US500, XAUUSD, BTCUSD × M15, H1, H4. Tested 2026-11-03, period 2016-05 .. 2026-05 (the 6-month holdout untouched).

**Verdict:** rejected: edge +0.01 R (q 0.000) doesn't pay: -0.24R after costs

## How it was tested

Together with [prev_bar_high_break_extension](prev_bar_high_break_extension.md), on the same events, each traded the other way against the other way's baseline: 264743 events, excess +0.010 R, 90% CI [+0.007, +0.012], p 0.0000, BH q 0.0001 (the same events and the same trial, so the inverse adds no test to the FDR total).

## Mini-backtest

The claim as a trade (1-ATR stop, target 0.5 ATR, closed at the horizon), after costs: 325778 trades, E -0.243R, 90% CI [-0.247, -0.239], PF 0.43, total -79104.2R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| NAS100@M15 | 62657 | -14927.5 | 0.434 | 1962 | ok |
| NAS100@H1 | 15776 | -2207.1 | 0.621 | 49 | ok |
| NAS100@H4 | 4399 | -281.5 | 0.814 | 14 | ok |
| US500@M15 | 60061 | -22487.6 | 0.251 | 4295 | ok |
| US500@H1 | 15765 | -3501.2 | 0.46 | 108 | ok |
| US500@H4 | 4373 | -499.3 | 0.686 | 22 | ok |
| XAUUSD@M15 | 65324 | -11017.7 | 0.557 | 163 | ok |
| XAUUSD@H1 | 16222 | -1488.4 | 0.738 | 37 | ok |
| XAUUSD@H4 | 4359 | -240.0 | 0.839 | 7 | ok |
| BTCUSD@M15 | 58160 | -19053.1 | 0.33 | 3418 | 13 of 120 months without bars (2016-05 .. 2017-05); 1 thin months (2017-06) |
| BTCUSD@H1 | 14805 | -2823.1 | 0.53 | 300 | 13 of 120 months without bars (2016-05 .. 2017-05); 1 thin months (2017-06) |
| BTCUSD@H4 | 3877 | -577.7 | 0.623 | 3 | 13 of 120 months without bars (2016-05 .. 2017-05); 1 thin months (2017-06) |
