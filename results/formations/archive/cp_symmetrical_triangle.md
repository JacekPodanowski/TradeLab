# cp_symmetrical_triangle · NEEDS_MORE_DATA

Symmetrical triangle breakout (chart-pattern catalogue, #49) (continuation). Claim: with the detected side, 1.0 ATR within 1d.
Tracks: XAUUSD, NAS100, EURUSD, GBPUSD, USDJPY, BTCUSD, XTIUSD, US500, GER40 × H1, H4. Tested 2026-10-09, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** needs_more_data: inconclusive: excess -0.03 R, q 1.000; as a trade -0.11R after costs on 136

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 132 | 120 | -0.028 | [-0.177, +0.122] | 0.7590 |
| high | 54 | 48 | -0.092 | [-0.342, +0.157] | 0.5376 |
| low | 55 | 53 | +0.097 | [-0.119, +0.312] | 0.4570 |
| mid | 23 | 21 | -0.174 | [-0.571, +0.223] | 0.4597 |
| long | 75 | 68 | -0.034 | [-0.244, +0.177] | 0.7909 |
| short | 57 | 55 | -0.020 | [-0.242, +0.202] | 0.8801 |
| 1st half | 66 | 64 | -0.029 | [-0.234, +0.176] | 0.8137 |
| 2nd half | 66 | 56 | -0.026 | [-0.250, +0.197] | 0.8435 |
| BTCUSD@H1 | 17 | 16 | -0.055 | [-0.467, +0.356] | 0.8164 |
| BTCUSD@H4 | 7 | 7 | -0.318 | [-1.005, +0.369] | 0.4026 |
| EURUSD@H1 | 6 | 6 | -0.330 | [-1.186, +0.526] | 0.4720 |
| EURUSD@H4 | 1 | 1 | +0.954 | - | - |
| GBPUSD@H1 | 14 | 14 | -0.171 | [-0.642, +0.300] | 0.5313 |
| GBPUSD@H4 | 2 | 2 | -0.020 | [-6.253, +6.213] | 0.9869 |
| GER40@H1 | 15 | 15 | +0.468 | [+0.046, +0.891] | 0.0712 |
| GER40@H4 | 1 | 1 | -0.985 | - | - |
| NAS100@H1 | 12 | 12 | -0.176 | [-0.713, +0.362] | 0.5685 |
| US500@H1 | 11 | 11 | -0.468 | [-0.997, +0.061] | 0.1396 |
| US500@H4 | 1 | 1 | -0.986 | - | - |
| USDJPY@H1 | 12 | 12 | -0.000 | [-0.538, +0.537] | 0.9988 |
| USDJPY@H4 | 1 | 1 | +0.255 | - | - |
| XAUUSD@H1 | 16 | 16 | +0.367 | [-0.049, +0.784] | 0.1432 |
| XAUUSD@H4 | 2 | 2 | -0.822 | [-1.475, -0.170] | 0.0796 |
| XTIUSD@H1 | 14 | 14 | +0.050 | [-0.423, +0.523] | 0.8549 |

Target before stop: 47% of events vs 48% baseline (excess -0.013, 90% CI [-0.089, +0.062]).
FDR: p 0.7590, BH q 1.0000 over 195 tests (every formation ever tested, the untested at p = 1).
Detected on 137 bars of 721882; 132 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 136 trades, E -0.109R, 90% CI [-0.254, +0.037], PF 0.80, total -14.8R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@H1 | 16 | +4.9 | 1.931 | 0 | ok |
| XAUUSD@H4 | 2 | -4.1 | - | 0 | ok |
| NAS100@H1 | 12 | -3.1 | 0.557 | 0 | ok |
| NAS100@H4 | 0 | +0.0 | - | 0 | ok |
| EURUSD@H1 | 6 | -2.5 | 0.42 | 0 | ok |
| EURUSD@H4 | 1 | +1.0 | - | 0 | ok |
| GBPUSD@H1 | 15 | -3.0 | 0.655 | 0 | ok |
| GBPUSD@H4 | 2 | -0.1 | 0.915 | 0 | ok |
| USDJPY@H1 | 12 | -1.0 | 0.845 | 0 | ok |
| USDJPY@H4 | 1 | +0.2 | - | 0 | ok |
| BTCUSD@H1 | 17 | -2.8 | 0.716 | 0 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| BTCUSD@H4 | 7 | -3.0 | 0.38 | 0 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| XTIUSD@H1 | 14 | -2.9 | 0.607 | 0 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |
| XTIUSD@H4 | 3 | +1.8 | 51.314 | 0 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |
| US500@H1 | 11 | -4.2 | 0.436 | 0 | ok |
| US500@H4 | 1 | -1.2 | - | 0 | ok |
| GER40@H1 | 15 | +6.4 | 2.57 | 0 | ok |
| GER40@H4 | 1 | -1.0 | - | 0 | ok |

_Run time 887 s._
