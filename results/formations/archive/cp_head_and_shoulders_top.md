# cp_head_and_shoulders_top · REJECTED

Head-and-shoulders top (chart-pattern catalogue, #1) (reversal). Claim: with the detected side, 1.0 ATR within 2d.
Tracks: XAUUSD, NAS100, EURUSD, GBPUSD, USDJPY, BTCUSD, XTIUSD, US500, GER40 × H1, H4. Tested 2026-10-09, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.03 R, 90% CI top +0.05 < 0.1; as a trade -0.20R after costs on 435

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 408 | 359 | -0.035 | [-0.118, +0.049] | 0.4940 |
| high | 126 | 123 | -0.027 | [-0.177, +0.122] | 0.7638 |
| low | 147 | 130 | -0.023 | [-0.163, +0.117] | 0.7853 |
| mid | 135 | 128 | -0.054 | [-0.197, +0.090] | 0.5350 |
| short | 408 | 359 | -0.035 | [-0.118, +0.049] | 0.4940 |
| 1st half | 204 | 182 | -0.121 | [-0.242, -0.001] | 0.0970 |
| 2nd half | 204 | 177 | +0.052 | [-0.062, +0.166] | 0.4491 |
| BTCUSD@H1 | 28 | 28 | +0.224 | [-0.088, +0.537] | 0.2322 |
| BTCUSD@H4 | 15 | 15 | -0.440 | [-0.827, -0.054] | 0.0647 |
| EURUSD@H1 | 32 | 32 | -0.125 | [-0.429, +0.180] | 0.4923 |
| EURUSD@H4 | 8 | 8 | -0.390 | [-1.022, +0.242] | 0.2804 |
| GBPUSD@H1 | 35 | 35 | +0.209 | [-0.074, +0.492] | 0.2202 |
| GBPUSD@H4 | 4 | 4 | +0.510 | [-0.703, +1.724] | 0.3953 |
| GER40@H1 | 41 | 41 | -0.048 | [-0.314, +0.218] | 0.7640 |
| GER40@H4 | 12 | 12 | +0.022 | [-0.521, +0.566] | 0.9422 |
| NAS100@H1 | 40 | 40 | -0.111 | [-0.378, +0.155] | 0.4860 |
| NAS100@H4 | 12 | 12 | -0.302 | [-0.804, +0.200] | 0.3033 |
| US500@H1 | 33 | 33 | +0.246 | [-0.046, +0.538] | 0.1639 |
| US500@H4 | 7 | 7 | -0.122 | [-0.897, +0.654] | 0.7704 |
| USDJPY@H1 | 35 | 35 | -0.365 | [-0.634, -0.095] | 0.0286 |
| USDJPY@H4 | 15 | 15 | +0.226 | [-0.207, +0.659] | 0.3737 |
| XAUUSD@H1 | 41 | 41 | -0.112 | [-0.376, +0.152] | 0.4802 |
| XAUUSD@H4 | 11 | 11 | +0.154 | [-0.407, +0.715] | 0.6293 |
| XTIUSD@H1 | 32 | 32 | +0.003 | [-0.302, +0.308] | 0.9871 |
| XTIUSD@H4 | 7 | 7 | -0.192 | [-0.980, +0.596] | 0.6528 |

Target before stop: 47% of events vs 48% baseline (excess -0.010, 90% CI [-0.051, +0.032]).
FDR: p 0.4940, BH q 0.8936 over 193 tests (every formation ever tested, the untested at p = 1).
Detected on 426 bars of 721882; 408 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 435 trades, E -0.197R, 90% CI [-0.277, -0.116], PF 0.67, total -85.5R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@H1 | 41 | -10.8 | 0.588 | 0 | ok |
| XAUUSD@H4 | 14 | -0.7 | 0.902 | 0 | ok |
| NAS100@H1 | 42 | -11.9 | 0.553 | 0 | ok |
| NAS100@H4 | 14 | -7.0 | 0.306 | 0 | ok |
| EURUSD@H1 | 32 | -8.3 | 0.593 | 0 | ok |
| EURUSD@H4 | 8 | -2.2 | 0.568 | 0 | ok |
| GBPUSD@H1 | 35 | +5.5 | 1.384 | 0 | ok |
| GBPUSD@H4 | 6 | +1.9 | 1.924 | 0 | ok |
| USDJPY@H1 | 38 | -20.1 | 0.329 | 0 | ok |
| USDJPY@H4 | 15 | +0.5 | 1.072 | 0 | ok |
| BTCUSD@H1 | 28 | +0.1 | 1.009 | 0 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| BTCUSD@H4 | 15 | -8.8 | 0.295 | 0 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| XTIUSD@H1 | 36 | -6.5 | 0.692 | 0 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |
| XTIUSD@H4 | 8 | -4.2 | 0.318 | 0 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |
| US500@H1 | 35 | -2.9 | 0.846 | 0 | ok |
| US500@H4 | 10 | -4.3 | 0.401 | 0 | ok |
| GER40@H1 | 44 | -5.7 | 0.77 | 0 | ok |
| GER40@H4 | 14 | -0.2 | 0.965 | 0 | ok |

_Run time 782 s._
