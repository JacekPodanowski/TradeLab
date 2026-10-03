# nr7_breakout_inverse · REJECTED

NR7 narrow-range bar breakout (Crabel) (inverse) (breakout). Claim: against the detected side, 1.0 ATR within 10 bars.
Tracks: XAUUSD, NAS100, EURUSD, GBPUSD, USDJPY, BTCUSD, XTIUSD × M15, H1. Tested 2026-10-01, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: edge +0.02 ATR (q 0.001) doesn't pay: -0.21R after costs

## How it was tested

Together with [nr7_breakout](nr7_breakout.md), on the same events and baseline with the claim reversed, so its event study is that one's, negated: 138965 events, excess +0.023 ATR, 90% CI [+0.013, +0.033], p 0.0001, BH q 0.0010 (the same trial: its p-value is two-sided, so the inverse adds no test to the FDR total).

## Mini-backtest

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 149368 trades, E -0.207R, 90% CI [-0.212, -0.202], PF 0.62, total -30920.1R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@M15 | 17222 | -3303.7 | 0.644 | 42 | ok |
| XAUUSD@H1 | 3859 | -485.6 | 0.761 | 10 | ok |
| NAS100@M15 | 17181 | -2715.6 | 0.697 | 63 | ok |
| NAS100@H1 | 3661 | -385.2 | 0.787 | 11 | ok |
| EURUSD@M15 | 18487 | -3073.9 | 0.689 | 35 | ok |
| EURUSD@H1 | 3746 | -167.6 | 0.904 | 14 | ok |
| GBPUSD@M15 | 18537 | -2901.4 | 0.704 | 61 | ok |
| GBPUSD@H1 | 3858 | -169.6 | 0.904 | 19 | ok |
| USDJPY@M15 | 18995 | -4472.3 | 0.591 | 59 | ok |
| USDJPY@H1 | 4418 | -491.2 | 0.789 | 20 | ok |
| BTCUSD@M15 | 16456 | -5956.5 | 0.421 | 1093 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| BTCUSD@H1 | 4064 | -985.7 | 0.579 | 74 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| XTIUSD@M15 | 15801 | -5233.8 | 0.447 | 46 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |
| XTIUSD@H1 | 3083 | -578.0 | 0.645 | 20 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |
