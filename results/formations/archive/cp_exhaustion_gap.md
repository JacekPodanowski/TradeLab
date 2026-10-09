# cp_exhaustion_gap · REJECTED

Exhaustion gap far from the trend (chart-pattern catalogue, #66) (reversal). Claim: with the detected side, 1.0 ATR within 1d.
Tracks: XAUUSD, NAS100, EURUSD, GBPUSD, USDJPY, BTCUSD, XTIUSD, US500, GER40 × H1, H4. Tested 2026-10-09, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.03 R, 90% CI top +0.08 < 0.1; as a trade -0.13R after costs on 374

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 347 | 215 | -0.033 | [-0.143, +0.078] | 0.6282 |
| high | 187 | 119 | +0.065 | [-0.084, +0.215] | 0.4699 |
| low | 71 | 54 | +0.041 | [-0.199, +0.281] | 0.7744 |
| mid | 89 | 67 | -0.297 | [-0.492, -0.103] | 0.0131 |
| long | 128 | 82 | -0.103 | [-0.307, +0.101] | 0.4037 |
| short | 219 | 142 | +0.009 | [-0.116, +0.134] | 0.9092 |
| 1st half | 171 | 105 | +0.022 | [-0.129, +0.173] | 0.8056 |
| 2nd half | 176 | 111 | -0.086 | [-0.244, +0.073] | 0.3705 |
| BTCUSD@H1 | 7 | 7 | -0.124 | [-0.919, +0.671] | 0.7721 |
| BTCUSD@H4 | 61 | 61 | -0.359 | [-0.551, -0.166] | 0.0029 |
| EURUSD@H1 | 5 | 5 | +0.201 | [-0.840, +1.242] | 0.7022 |
| EURUSD@H4 | 5 | 5 | -0.082 | [-1.070, +0.907] | 0.8689 |
| GBPUSD@H1 | 7 | 7 | +0.150 | [-0.625, +0.924] | 0.7200 |
| GBPUSD@H4 | 4 | 4 | +0.009 | [-1.359, +1.377] | 0.9887 |
| GER40@H1 | 57 | 57 | -0.054 | [-0.278, +0.171] | 0.6900 |
| GER40@H4 | 18 | 18 | -0.127 | [-0.542, +0.289] | 0.6033 |
| NAS100@H1 | 39 | 39 | -0.050 | [-0.341, +0.240] | 0.7723 |
| NAS100@H4 | 18 | 18 | -0.386 | [-0.749, -0.024] | 0.0813 |
| US500@H1 | 34 | 34 | -0.054 | [-0.370, +0.261] | 0.7729 |
| US500@H4 | 19 | 19 | +0.097 | [-0.292, +0.486] | 0.6711 |
| USDJPY@H1 | 2 | 2 | -1.018 | [-1.143, -0.892] | 0.0124 |
| USDJPY@H4 | 8 | 8 | +0.407 | [-0.213, +1.026] | 0.2534 |
| XAUUSD@H1 | 18 | 18 | +0.218 | [-0.197, +0.633] | 0.3740 |
| XAUUSD@H4 | 11 | 11 | +0.236 | [-0.295, +0.767] | 0.4400 |
| XTIUSD@H1 | 19 | 19 | +0.371 | [-0.010, +0.752] | 0.1082 |
| XTIUSD@H4 | 15 | 15 | +0.617 | [+0.244, +0.991] | 0.0113 |

Target before stop: 47% of events vs 47% baseline (excess -0.003, 90% CI [-0.058, +0.051]).
FDR: p 0.6282, BH q 0.9267 over 190 tests (every formation ever tested, the untested at p = 1).
Detected on 349 bars of 721882; 347 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 374 trades, E -0.131R, 90% CI [-0.251, -0.012], PF 0.76, total -49.1R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@H1 | 18 | +3.6 | 1.502 | 0 | ok |
| XAUUSD@H4 | 12 | +1.0 | 1.19 | 0 | ok |
| NAS100@H1 | 40 | -10.0 | 0.597 | 0 | ok |
| NAS100@H4 | 20 | -9.7 | 0.31 | 0 | ok |
| EURUSD@H1 | 5 | +0.5 | 1.226 | 0 | ok |
| EURUSD@H4 | 7 | -0.6 | 0.836 | 0 | ok |
| GBPUSD@H1 | 7 | +2.4 | 2.098 | 0 | ok |
| GBPUSD@H4 | 5 | -1.1 | 0.645 | 0 | ok |
| USDJPY@H1 | 2 | -2.2 | - | 0 | ok |
| USDJPY@H4 | 9 | +1.9 | 1.621 | 0 | ok |
| BTCUSD@H1 | 7 | -2.4 | 0.467 | 0 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| BTCUSD@H4 | 62 | -26.4 | 0.363 | 0 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| XTIUSD@H1 | 19 | +3.7 | 1.502 | 0 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |
| XTIUSD@H4 | 19 | +7.1 | 2.298 | 0 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |
| US500@H1 | 37 | -9.4 | 0.579 | 0 | ok |
| US500@H4 | 22 | +0.4 | 1.042 | 0 | ok |
| GER40@H1 | 59 | -7.0 | 0.786 | 1 | ok |
| GER40@H4 | 24 | -0.8 | 0.931 | 0 | ok |

_Run time 753 s._
