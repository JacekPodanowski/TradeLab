# structure_bos_with_daily_trend · REJECTED

An H1 break of structure in the daily trend's direction continues (continuation). Claim: with the detected side, 1.5 ATR within 20 bars.
Tracks: XAUUSD, NAS100, EURUSD, GBPUSD, USDJPY, BTCUSD, XTIUSD × H1. Tested 2026-10-06, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.01 R, 90% CI top +0.01 < 0.1; as a trade -0.13R after costs on 13938

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.5 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 9602 | 2570 | -0.007 | [-0.029, +0.015] | 0.6038 |
| high | 3148 | 1649 | -0.030 | [-0.067, +0.008] | 0.1980 |
| low | 3631 | 1779 | -0.001 | [-0.035, +0.034] | 0.9729 |
| mid | 2823 | 1739 | +0.010 | [-0.029, +0.050] | 0.6609 |
| long | 5488 | 2302 | +0.009 | [-0.020, +0.037] | 0.6235 |
| short | 4114 | 2073 | -0.027 | [-0.060, +0.005] | 0.1633 |
| 1st half | 4801 | 1340 | +0.011 | [-0.020, +0.042] | 0.5684 |
| 2nd half | 4801 | 1230 | -0.024 | [-0.055, +0.006] | 0.1873 |
| BTCUSD@H1 | 1239 | 1236 | +0.035 | [-0.025, +0.095] | 0.3415 |
| EURUSD@H1 | 1460 | 1458 | -0.080 | [-0.132, -0.029] | 0.0104 |
| GBPUSD@H1 | 1464 | 1463 | -0.063 | [-0.114, -0.011] | 0.0463 |
| NAS100@H1 | 1448 | 1447 | +0.037 | [-0.016, +0.090] | 0.2521 |
| USDJPY@H1 | 1406 | 1401 | +0.055 | [+0.001, +0.109] | 0.0961 |
| XAUUSD@H1 | 1372 | 1370 | -0.021 | [-0.075, +0.033] | 0.5268 |
| XTIUSD@H1 | 1213 | 1213 | -0.001 | [-0.059, +0.056] | 0.9684 |

Target before stop: 39% of events vs 39% baseline (excess -0.002, 90% CI [-0.010, +0.007]).
FDR: p 0.6038, BH q 0.8673 over 102 tests (every formation ever tested, the untested at p = 1).
Detected on 14816 bars of 430318; 9602 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.5 ATR, closed at the horizon), after costs: 13938 trades, E -0.129R, 90% CI [-0.147, -0.111], PF 0.80, total -1798.1R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@H1 | 2023 | -218.5 | 0.83 | 0 | ok |
| NAS100@H1 | 2065 | -110.0 | 0.911 | 3 | ok |
| EURUSD@H1 | 2128 | -326.6 | 0.771 | 3 | ok |
| GBPUSD@H1 | 2076 | -237.9 | 0.824 | 4 | ok |
| USDJPY@H1 | 2098 | -190.8 | 0.858 | 2 | ok |
| BTCUSD@H1 | 1799 | -362.2 | 0.695 | 28 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| XTIUSD@H1 | 1749 | -352.2 | 0.697 | 4 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |

_Run time 2954 s._
