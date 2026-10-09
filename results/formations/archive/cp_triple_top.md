# cp_triple_top · REJECTED

Triple top (chart-pattern catalogue, #7) (reversal). Claim: with the detected side, 1.0 ATR within 2d.
Tracks: XAUUSD, NAS100, EURUSD, GBPUSD, USDJPY, BTCUSD, XTIUSD, US500, GER40 × H1, H4. Tested 2026-10-09, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.02 R, 90% CI top +0.08 < 0.1; as a trade -0.15R after costs on 348

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 302 | 261 | -0.021 | [-0.122, +0.080] | 0.7328 |
| high | 116 | 102 | +0.026 | [-0.135, +0.186] | 0.7923 |
| low | 88 | 86 | -0.068 | [-0.244, +0.109] | 0.5269 |
| mid | 98 | 94 | -0.034 | [-0.202, +0.134] | 0.7388 |
| short | 302 | 261 | -0.021 | [-0.122, +0.080] | 0.7328 |
| 1st half | 151 | 132 | -0.082 | [-0.223, +0.058] | 0.3341 |
| 2nd half | 151 | 129 | +0.041 | [-0.104, +0.185] | 0.6434 |
| BTCUSD@H1 | 23 | 23 | -0.062 | [-0.428, +0.303] | 0.7723 |
| BTCUSD@H4 | 5 | 5 | -0.071 | [-1.041, +0.900] | 0.8839 |
| EURUSD@H1 | 34 | 34 | +0.247 | [-0.039, +0.533] | 0.1537 |
| EURUSD@H4 | 5 | 5 | -0.208 | [-1.249, +0.833] | 0.6919 |
| GBPUSD@H1 | 26 | 26 | +0.018 | [-0.312, +0.348] | 0.9270 |
| GBPUSD@H4 | 8 | 8 | -0.207 | [-0.885, +0.470] | 0.5805 |
| GER40@H1 | 20 | 20 | +0.032 | [-0.369, +0.432] | 0.8930 |
| GER40@H4 | 4 | 4 | -0.503 | [-1.648, +0.642] | 0.3775 |
| NAS100@H1 | 35 | 35 | -0.160 | [-0.435, +0.116] | 0.3348 |
| NAS100@H4 | 10 | 10 | -0.192 | [-0.782, +0.398] | 0.5649 |
| US500@H1 | 45 | 45 | +0.118 | [-0.131, +0.368] | 0.4292 |
| US500@H4 | 9 | 9 | -0.315 | [-0.919, +0.289] | 0.3603 |
| USDJPY@H1 | 25 | 25 | -0.307 | [-0.633, +0.018] | 0.1193 |
| USDJPY@H4 | 7 | 7 | -0.240 | [-0.955, +0.475] | 0.5378 |
| XAUUSD@H1 | 23 | 23 | +0.407 | [+0.065, +0.749] | 0.0531 |
| XAUUSD@H4 | 5 | 5 | -0.487 | [-1.384, +0.410] | 0.3114 |
| XTIUSD@H1 | 11 | 11 | +0.082 | [-0.498, +0.663] | 0.8022 |
| XTIUSD@H4 | 7 | 7 | -0.392 | [-1.097, +0.314] | 0.3220 |

Target before stop: 47% of events vs 47% baseline (excess +0.000, 90% CI [-0.051, +0.051]).
FDR: p 0.7328, BH q 0.9710 over 201 tests (every formation ever tested, the untested at p = 1).
Detected on 337 bars of 721882; 302 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 348 trades, E -0.147R, 90% CI [-0.240, -0.054], PF 0.74, total -51.0R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@H1 | 26 | +6.0 | 1.646 | 0 | ok |
| XAUUSD@H4 | 5 | -3.1 | 0.235 | 0 | ok |
| NAS100@H1 | 39 | -13.9 | 0.465 | 0 | ok |
| NAS100@H4 | 17 | -5.4 | 0.485 | 0 | ok |
| EURUSD@H1 | 38 | +3.4 | 1.202 | 1 | ok |
| EURUSD@H4 | 7 | -2.0 | 0.513 | 0 | ok |
| GBPUSD@H1 | 28 | -1.5 | 0.895 | 0 | ok |
| GBPUSD@H4 | 9 | -0.3 | 0.925 | 0 | ok |
| USDJPY@H1 | 29 | -11.3 | 0.439 | 0 | ok |
| USDJPY@H4 | 10 | -1.1 | 0.798 | 0 | ok |
| BTCUSD@H1 | 27 | -4.4 | 0.722 | 1 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| BTCUSD@H4 | 6 | -1.8 | 0.523 | 0 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| XTIUSD@H1 | 13 | -5.9 | 0.38 | 0 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |
| XTIUSD@H4 | 10 | +0.2 | 1.048 | 0 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |
| US500@H1 | 47 | -4.0 | 0.843 | 1 | ok |
| US500@H4 | 11 | -3.3 | 0.541 | 0 | ok |
| GER40@H1 | 20 | -0.6 | 0.94 | 0 | ok |
| GER40@H4 | 6 | -2.1 | 0.48 | 0 | ok |

_Run time 316 s._
