# williams_vix_fix_reversal_inverse · REJECTED

Williams Vix Fix volatility-spike reversal (inverse) (reversal). Claim: against the detected side, 1.0 ATR within 10 bars.
Tracks: XAUUSD, NAS100, US500, BTCUSD × M15, H1. Tested 2026-11-06, period 2016-05 .. 2026-05 (the 6-month holdout untouched).

**Verdict:** rejected: edge +0.02 R (q 0.009) doesn't pay: -0.24R after costs

## How it was tested

Together with [williams_vix_fix_reversal](williams_vix_fix_reversal.md), on the same events, each traded the other way against the other way's baseline: 36913 events, excess +0.020 R, 90% CI [+0.010, +0.029], p 0.0010, BH q 0.0092 (the same events and the same trial, so the inverse adds no test to the FDR total).

## Mini-backtest

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 64697 trades, E -0.242R, 90% CI [-0.251, -0.233], PF 0.59, total -15639.8R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@M15 | 12738 | -2397.1 | 0.672 | 14 | ok |
| XAUUSD@H1 | 3224 | -212.8 | 0.87 | 2 | ok |
| NAS100@M15 | 13539 | -2951.2 | 0.614 | 248 | ok |
| NAS100@H1 | 3832 | -314.1 | 0.837 | 9 | ok |
| US500@M15 | 13251 | -4948.8 | 0.413 | 751 | ok |
| US500@H1 | 3831 | -666.8 | 0.679 | 17 | ok |
| BTCUSD@M15 | 11365 | -3748.8 | 0.483 | 639 | 13 of 120 months without bars (2016-05 .. 2017-05); 1 thin months (2017-06) |
| BTCUSD@H1 | 2917 | -400.2 | 0.745 | 52 | 13 of 120 months without bars (2016-05 .. 2017-05); 1 thin months (2017-06) |
