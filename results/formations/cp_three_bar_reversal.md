# cp_three_bar_reversal · REJECTED

Three-bar reversal up (chart-pattern catalogue, #87) (reversal). Claim: with the detected side, 1.0 ATR within 1d.
Tracks: XAUUSD, NAS100, EURUSD, GBPUSD, USDJPY, BTCUSD, XTIUSD, US500, GER40 × H1, H4. Tested 2026-10-09, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.00 R, 90% CI top +0.01 < 0.1; as a trade -0.10R after costs on 20051

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 13597 | 2581 | -0.001 | [-0.016, +0.015] | 0.9432 |
| high | 4536 | 1748 | +0.005 | [-0.021, +0.031] | 0.7375 |
| low | 5093 | 1872 | -0.009 | [-0.034, +0.016] | 0.5540 |
| mid | 3968 | 1874 | +0.003 | [-0.024, +0.030] | 0.8550 |
| long | 13597 | 2581 | -0.001 | [-0.016, +0.015] | 0.9432 |
| 1st half | 6796 | 1362 | +0.002 | [-0.020, +0.024] | 0.8605 |
| 2nd half | 6801 | 1220 | -0.004 | [-0.026, +0.019] | 0.7846 |
| BTCUSD@H1 | 999 | 999 | +0.024 | [-0.028, +0.075] | 0.4527 |
| BTCUSD@H4 | 360 | 360 | +0.034 | [-0.045, +0.114] | 0.4787 |
| EURUSD@H1 | 1169 | 1169 | -0.069 | [-0.117, -0.021] | 0.0179 |
| EURUSD@H4 | 418 | 418 | +0.045 | [-0.031, +0.121] | 0.3316 |
| GBPUSD@H1 | 1183 | 1183 | -0.014 | [-0.062, +0.033] | 0.6204 |
| GBPUSD@H4 | 414 | 414 | +0.019 | [-0.057, +0.095] | 0.6812 |
| GER40@H1 | 1141 | 1141 | -0.032 | [-0.081, +0.016] | 0.2693 |
| GER40@H4 | 361 | 361 | +0.087 | [+0.006, +0.168] | 0.0783 |
| NAS100@H1 | 1196 | 1196 | -0.004 | [-0.052, +0.043] | 0.8810 |
| NAS100@H4 | 439 | 439 | -0.021 | [-0.097, +0.054] | 0.6442 |
| US500@H1 | 1146 | 1146 | -0.026 | [-0.075, +0.022] | 0.3648 |
| US500@H4 | 410 | 410 | -0.007 | [-0.083, +0.070] | 0.8884 |
| USDJPY@H1 | 1144 | 1144 | +0.014 | [-0.034, +0.063] | 0.6257 |
| USDJPY@H4 | 385 | 385 | -0.011 | [-0.089, +0.067] | 0.8219 |
| XAUUSD@H1 | 1145 | 1145 | +0.028 | [-0.020, +0.077] | 0.3323 |
| XAUUSD@H4 | 375 | 375 | +0.012 | [-0.067, +0.091] | 0.8076 |
| XTIUSD@H1 | 963 | 963 | +0.004 | [-0.049, +0.056] | 0.9105 |
| XTIUSD@H4 | 349 | 349 | +0.075 | [-0.008, +0.158] | 0.1387 |

Target before stop: 48% of events vs 48% baseline (excess -0.000, 90% CI [-0.008, +0.008]).
FDR: p 0.9432, BH q - over 199 tests (every formation ever tested, the untested at p = 1).
Detected on 20064 bars of 721882; 13597 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 20051 trades, E -0.103R, 90% CI [-0.116, -0.090], PF 0.80, total -2072.8R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@H1 | 1764 | -156.0 | 0.83 | 2 | ok |
| XAUUSD@H4 | 503 | -22.1 | 0.906 | 0 | ok |
| NAS100@H1 | 1846 | -150.2 | 0.834 | 4 | ok |
| NAS100@H4 | 593 | -41.9 | 0.851 | 1 | ok |
| EURUSD@H1 | 1817 | -255.5 | 0.749 | 2 | ok |
| EURUSD@H4 | 528 | -2.2 | 0.991 | 2 | ok |
| GBPUSD@H1 | 1843 | -181.1 | 0.817 | 6 | ok |
| GBPUSD@H4 | 543 | +2.5 | 1.01 | 0 | ok |
| USDJPY@H1 | 1793 | -158.5 | 0.834 | 4 | ok |
| USDJPY@H4 | 498 | -9.0 | 0.96 | 1 | ok |
| BTCUSD@H1 | 1517 | -295.6 | 0.642 | 11 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| BTCUSD@H4 | 389 | -44.5 | 0.766 | 0 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| XTIUSD@H1 | 1442 | -194.3 | 0.747 | 2 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |
| XTIUSD@H4 | 462 | -5.4 | 0.973 | 0 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |
| US500@H1 | 1718 | -330.1 | 0.634 | 4 | ok |
| US500@H4 | 576 | -77.9 | 0.714 | 2 | ok |
| GER40@H1 | 1731 | -156.1 | 0.823 | 12 | ok |
| GER40@H4 | 488 | +5.0 | 1.024 | 1 | ok |

_Run time 609 s._
