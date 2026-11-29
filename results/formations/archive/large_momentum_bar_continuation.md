# large_momentum_bar_continuation · REJECTED

Large momentum bar continuation (continuation). Claim: with the detected side, 1.0 ATR within 5 bars.
Tracks: XAUUSD, NAS100, EURUSD, GBPUSD, BTCUSD × M15, H1. Tested 2026-11-10, period 2016-05 .. 2026-05 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.00 R, 90% CI top +0.01 < 0.1; as a trade -0.18R after costs on 165188

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 112830 | 2606 | +0.002 | [-0.003, +0.007] | 0.4113 |
| high | 40855 | 2474 | -0.002 | [-0.010, +0.006] | 0.6922 |
| low | 37689 | 2402 | +0.006 | [-0.002, +0.015] | 0.2340 |
| mid | 34286 | 2558 | +0.004 | [-0.005, +0.012] | 0.4820 |
| long | 56295 | 2603 | +0.013 | [+0.005, +0.021] | 0.0045 |
| short | 56535 | 2606 | -0.008 | [-0.016, -0.000] | 0.0929 |
| 1st half | 56415 | 1332 | +0.005 | [-0.002, +0.012] | 0.2457 |
| 2nd half | 56415 | 1275 | +0.000 | [-0.007, +0.007] | 0.9731 |
| BTCUSD@H1 | 4313 | 2087 | +0.053 | [+0.030, +0.077] | 0.0002 |
| BTCUSD@M15 | 15408 | 2302 | +0.040 | [+0.028, +0.053] | 0.0000 |
| EURUSD@H1 | 5366 | 2503 | +0.006 | [-0.016, +0.028] | 0.6527 |
| EURUSD@M15 | 18429 | 2597 | -0.028 | [-0.040, -0.017] | 0.0001 |
| GBPUSD@H1 | 5478 | 2513 | -0.008 | [-0.029, +0.013] | 0.5232 |
| GBPUSD@M15 | 18415 | 2594 | -0.030 | [-0.041, -0.018] | 0.0000 |
| NAS100@H1 | 5307 | 2513 | +0.028 | [+0.006, +0.050] | 0.0345 |
| NAS100@M15 | 17466 | 2583 | +0.019 | [+0.007, +0.031] | 0.0092 |
| XAUUSD@H1 | 4973 | 2436 | +0.019 | [-0.003, +0.041] | 0.1597 |
| XAUUSD@M15 | 17675 | 2587 | -0.003 | [-0.014, +0.009] | 0.6823 |

Target before stop: 46% of events vs 43% baseline (excess +0.025, 90% CI [+0.023, +0.028]).
FDR: p 0.4113, BH q 0.7930 over 673 tests (every formation ever tested, the untested at p = 1).
Detected on 170626 bars of 1643183; 112830 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 165188 trades, E -0.183R, 90% CI [-0.187, -0.178], PF 0.67, total -30164.1R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@M15 | 25556 | -4465.3 | 0.681 | 30 | ok |
| XAUUSD@H1 | 6917 | -444.7 | 0.867 | 4 | ok |
| NAS100@M15 | 27020 | -4966.6 | 0.659 | 326 | ok |
| NAS100@H1 | 8274 | -594.0 | 0.854 | 18 | ok |
| EURUSD@M15 | 27845 | -5920.4 | 0.636 | 56 | ok |
| EURUSD@H1 | 7742 | -617.4 | 0.842 | 9 | ok |
| GBPUSD@M15 | 27725 | -5470.8 | 0.655 | 80 | ok |
| GBPUSD@H1 | 8073 | -644.6 | 0.842 | 10 | ok |
| BTCUSD@M15 | 20295 | -6141.4 | 0.491 | 990 | 13 of 120 months without bars (2016-05 .. 2017-05); 1 thin months (2017-06) |
| BTCUSD@H1 | 5741 | -898.8 | 0.699 | 84 | 13 of 120 months without bars (2016-05 .. 2017-05); 1 thin months (2017-06) |

_Run time 109 s._
