# cp_three_falling_peaks · REJECTED

Three falling peaks (chart-pattern catalogue, #22) (reversal). Claim: with the detected side, 1.0 ATR within 1d.
Tracks: XAUUSD, NAS100, EURUSD, GBPUSD, USDJPY, BTCUSD, XTIUSD, US500, GER40 × H1, H4. Tested 2026-10-09, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.04 R, 90% CI top +0.01 < 0.1; as a trade -0.17R after costs on 1240

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 979 | 736 | -0.040 | [-0.094, +0.013] | 0.2158 |
| high | 299 | 250 | +0.008 | [-0.086, +0.102] | 0.8899 |
| low | 396 | 332 | -0.075 | [-0.156, +0.006] | 0.1269 |
| mid | 284 | 255 | -0.042 | [-0.141, +0.056] | 0.4796 |
| short | 979 | 736 | -0.040 | [-0.094, +0.013] | 0.2158 |
| 1st half | 489 | 379 | -0.047 | [-0.125, +0.030] | 0.3114 |
| 2nd half | 490 | 357 | -0.033 | [-0.107, +0.041] | 0.4645 |
| BTCUSD@H1 | 64 | 64 | +0.260 | [+0.057, +0.462] | 0.0361 |
| BTCUSD@H4 | 21 | 21 | +0.043 | [-0.346, +0.432] | 0.8512 |
| EURUSD@H1 | 99 | 99 | -0.123 | [-0.288, +0.043] | 0.2206 |
| EURUSD@H4 | 25 | 25 | +0.062 | [-0.260, +0.385] | 0.7432 |
| GBPUSD@H1 | 113 | 113 | -0.076 | [-0.231, +0.079] | 0.4194 |
| GBPUSD@H4 | 32 | 32 | +0.090 | [-0.205, +0.385] | 0.6096 |
| GER40@H1 | 101 | 101 | -0.219 | [-0.381, -0.057] | 0.0269 |
| GER40@H4 | 14 | 14 | +0.086 | [-0.382, +0.554] | 0.7508 |
| NAS100@H1 | 75 | 75 | -0.058 | [-0.249, +0.134] | 0.6172 |
| NAS100@H4 | 14 | 14 | -0.033 | [-0.501, +0.435] | 0.9032 |
| US500@H1 | 74 | 74 | -0.174 | [-0.366, +0.019] | 0.1375 |
| US500@H4 | 17 | 17 | -0.169 | [-0.594, +0.257] | 0.4986 |
| USDJPY@H1 | 100 | 100 | -0.050 | [-0.216, +0.115] | 0.6130 |
| USDJPY@H4 | 26 | 26 | +0.167 | [-0.156, +0.489] | 0.3857 |
| XAUUSD@H1 | 96 | 96 | -0.025 | [-0.192, +0.142] | 0.8034 |
| XAUUSD@H4 | 23 | 23 | -0.013 | [-0.378, +0.353] | 0.9526 |
| XTIUSD@H1 | 72 | 72 | -0.097 | [-0.292, +0.098] | 0.4110 |
| XTIUSD@H4 | 13 | 13 | +0.859 | [+0.621, +1.096] | 0.0000 |

Target before stop: 46% of events vs 47% baseline (excess -0.007, 90% CI [-0.034, +0.020]).
FDR: p 0.2158, BH q 0.5834 over 199 tests (every formation ever tested, the untested at p = 1).
Detected on 1226 bars of 721882; 979 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 1240 trades, E -0.170R, 90% CI [-0.219, -0.121], PF 0.71, total -211.0R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@H1 | 108 | -20.0 | 0.689 | 0 | ok |
| XAUUSD@H4 | 33 | -5.2 | 0.723 | 0 | ok |
| NAS100@H1 | 92 | -21.7 | 0.622 | 0 | ok |
| NAS100@H4 | 21 | -3.5 | 0.681 | 0 | ok |
| EURUSD@H1 | 123 | -26.0 | 0.652 | 0 | ok |
| EURUSD@H4 | 36 | -0.9 | 0.945 | 1 | ok |
| GBPUSD@H1 | 141 | -27.2 | 0.675 | 1 | ok |
| GBPUSD@H4 | 49 | +2.8 | 1.129 | 0 | ok |
| USDJPY@H1 | 125 | -18.7 | 0.739 | 0 | ok |
| USDJPY@H4 | 39 | +2.5 | 1.14 | 0 | ok |
| BTCUSD@H1 | 75 | -8.3 | 0.802 | 2 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| BTCUSD@H4 | 25 | -1.8 | 0.862 | 0 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| XTIUSD@H1 | 93 | -23.8 | 0.6 | 0 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |
| XTIUSD@H4 | 22 | +10.2 | 2.993 | 0 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |
| US500@H1 | 88 | -38.1 | 0.401 | 0 | ok |
| US500@H4 | 24 | -2.7 | 0.796 | 0 | ok |
| GER40@H1 | 130 | -26.3 | 0.659 | 1 | ok |
| GER40@H4 | 16 | -2.1 | 0.747 | 0 | ok |

_Run time 611 s._
