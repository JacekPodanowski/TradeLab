# wvf_capitulation · REJECTED

Williams Vix Fix capitulation spike that has peaked (reversal). Claim: with the detected side, 1.0 ATR within 10 bars.
Tracks: NAS100, US500, XAUUSD, BTCUSD, EURUSD × H1, H4. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.00 R, 90% CI top +0.03 < 0.1; as a trade -0.16R after costs on 3276

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 2791 | 1584 | -0.001 | [-0.034, +0.031] | 0.9546 |
| high | 572 | 457 | -0.014 | [-0.086, +0.057] | 0.7381 |
| low | 1403 | 911 | +0.012 | [-0.034, +0.058] | 0.6650 |
| mid | 816 | 633 | -0.014 | [-0.072, +0.044] | 0.6827 |
| long | 2783 | 1582 | -0.000 | [-0.033, +0.032] | 0.9827 |
| short | 8 | 8 | -0.244 | [-0.940, +0.451] | 0.5271 |
| 1st half | 1395 | 782 | +0.017 | [-0.029, +0.064] | 0.5362 |
| 2nd half | 1396 | 802 | -0.020 | [-0.066, +0.026] | 0.4809 |
| BTCUSD@H1 | 8 | 8 | -0.111 | [-0.785, +0.562] | 0.7633 |
| BTCUSD@H4 | 4 | 4 | +0.530 | [-0.663, +1.722] | 0.3727 |
| EURUSD@H1 | 886 | 829 | +0.011 | [-0.044, +0.065] | 0.7469 |
| EURUSD@H4 | 66 | 66 | +0.007 | [-0.198, +0.212] | 0.9540 |
| NAS100@H1 | 559 | 530 | +0.026 | [-0.039, +0.092] | 0.5081 |
| NAS100@H4 | 67 | 67 | +0.018 | [-0.187, +0.224] | 0.8815 |
| US500@H1 | 698 | 658 | -0.041 | [-0.101, +0.018] | 0.2546 |
| US500@H4 | 89 | 89 | +0.040 | [-0.137, +0.218] | 0.7081 |
| XAUUSD@H1 | 399 | 385 | -0.019 | [-0.100, +0.062] | 0.6995 |
| XAUUSD@H4 | 15 | 15 | +0.168 | [-0.282, +0.619] | 0.5213 |

Target before stop: 47% of events vs 48% baseline (excess -0.005, 90% CI [-0.022, +0.011]).
FDR: p 0.9546, BH q 1.0000 over 525 tests (every formation ever tested, the untested at p = 1).
Detected on 3397 bars of 409043; 2791 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 3276 trades, E -0.156R, 90% CI [-0.184, -0.127], PF 0.69, total -510.0R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| NAS100@H1 | 643 | -92.1 | 0.69 | 2 | ok |
| NAS100@H4 | 78 | -9.5 | 0.754 | 0 | ok |
| US500@H1 | 817 | -219.3 | 0.481 | 2 | ok |
| US500@H4 | 109 | -21.5 | 0.614 | 1 | ok |
| XAUUSD@H1 | 460 | -61.7 | 0.746 | 0 | ok |
| XAUUSD@H4 | 20 | +2.3 | 1.276 | 0 | ok |
| BTCUSD@H1 | 7 | -6.5 | - | 1 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| BTCUSD@H4 | 4 | +0.9 | 1.815 | 0 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| EURUSD@H1 | 1054 | -100.6 | 0.817 | 4 | ok |
| EURUSD@H4 | 84 | -2.1 | 0.95 | 0 | ok |

_Run time 41 s._
