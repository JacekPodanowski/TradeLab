# inside_bar_breakout_inverse · REJECTED

Inside-bar breakout (inverse) (breakout). Claim: against the detected side, 1.0 ATR within 10 bars.
Tracks: XAUUSD, NAS100, EURUSD, GBPUSD, USDJPY, BTCUSD × M15, H1. Tested 2026-10-01, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: edge +0.03 ATR (q 0.001) doesn't pay: -0.20R after costs

## How it was tested

Together with [inside_bar_breakout](inside_bar_breakout.md), on the same events and baseline with the claim reversed, so its event study is that one's, negated: 103477 events, excess +0.030 ATR, 90% CI [+0.018, +0.042], p 0.0001, BH q 0.0008 (the same trial: its p-value is two-sided, so the inverse adds no test to the FDR total).

## Mini-backtest

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 119099 trades, E -0.196R, 90% CI [-0.201, -0.191], PF 0.65, total -23373.3R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@M15 | 16169 | -3136.2 | 0.645 | 34 | ok |
| XAUUSD@H1 | 4198 | -507.6 | 0.77 | 8 | ok |
| NAS100@M15 | 15292 | -2340.9 | 0.708 | 40 | ok |
| NAS100@H1 | 3929 | -354.9 | 0.82 | 7 | ok |
| EURUSD@M15 | 15287 | -2643.4 | 0.683 | 26 | ok |
| EURUSD@H1 | 3948 | -145.3 | 0.924 | 9 | ok |
| GBPUSD@M15 | 15677 | -2534.8 | 0.699 | 37 | ok |
| GBPUSD@H1 | 3999 | -233.5 | 0.88 | 11 | ok |
| USDJPY@M15 | 16430 | -3917.6 | 0.592 | 49 | ok |
| USDJPY@H1 | 4301 | -553.3 | 0.763 | 12 | ok |
| BTCUSD@M15 | 15704 | -5898.0 | 0.406 | 1021 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| BTCUSD@H1 | 4165 | -1107.7 | 0.555 | 80 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
