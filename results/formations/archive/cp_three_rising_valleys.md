# cp_three_rising_valleys · REJECTED

Three rising valleys (chart-pattern catalogue, #23) (reversal). Claim: with the detected side, 1.0 ATR within 1d.
Tracks: XAUUSD, NAS100, EURUSD, GBPUSD, USDJPY, BTCUSD, XTIUSD, US500, GER40 × H1, H4. Tested 2026-10-09, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.04 R, 90% CI top +0.09 < 0.1; as a trade -0.08R after costs on 1484

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 1191 | 851 | +0.042 | [-0.007, +0.091] | 0.1604 |
| high | 436 | 329 | +0.066 | [-0.017, +0.149] | 0.1888 |
| low | 421 | 367 | +0.086 | [+0.006, +0.166] | 0.0786 |
| mid | 334 | 294 | -0.044 | [-0.133, +0.044] | 0.4097 |
| long | 1191 | 851 | +0.042 | [-0.007, +0.091] | 0.1604 |
| 1st half | 595 | 432 | +0.035 | [-0.035, +0.105] | 0.4062 |
| 2nd half | 596 | 419 | +0.049 | [-0.021, +0.118] | 0.2483 |
| BTCUSD@H1 | 94 | 94 | +0.121 | [-0.048, +0.290] | 0.2383 |
| BTCUSD@H4 | 31 | 31 | -0.077 | [-0.350, +0.195] | 0.6339 |
| EURUSD@H1 | 109 | 109 | +0.084 | [-0.072, +0.240] | 0.3738 |
| EURUSD@H4 | 23 | 23 | +0.376 | [+0.050, +0.701] | 0.0599 |
| GBPUSD@H1 | 101 | 101 | -0.022 | [-0.187, +0.143] | 0.8279 |
| GBPUSD@H4 | 29 | 29 | -0.192 | [-0.475, +0.092] | 0.2599 |
| GER40@H1 | 130 | 130 | -0.013 | [-0.155, +0.129] | 0.8792 |
| GER40@H4 | 37 | 37 | -0.058 | [-0.315, +0.199] | 0.7059 |
| NAS100@H1 | 109 | 109 | +0.118 | [-0.037, +0.273] | 0.2098 |
| NAS100@H4 | 28 | 28 | -0.202 | [-0.484, +0.079] | 0.2313 |
| US500@H1 | 105 | 105 | +0.143 | [-0.013, +0.299] | 0.1320 |
| US500@H4 | 25 | 25 | +0.146 | [-0.146, +0.439] | 0.4012 |
| USDJPY@H1 | 119 | 119 | +0.033 | [-0.116, +0.183] | 0.7128 |
| USDJPY@H4 | 33 | 33 | -0.069 | [-0.349, +0.211] | 0.6787 |
| XAUUSD@H1 | 86 | 86 | +0.094 | [-0.084, +0.273] | 0.3815 |
| XAUUSD@H4 | 22 | 22 | -0.044 | [-0.411, +0.324] | 0.8398 |
| XTIUSD@H1 | 77 | 77 | +0.026 | [-0.164, +0.217] | 0.8184 |
| XTIUSD@H4 | 33 | 33 | -0.055 | [-0.336, +0.225] | 0.7400 |

Target before stop: 49% of events vs 48% baseline (excess +0.016, 90% CI [-0.009, +0.041]).
FDR: p 0.1604, BH q 0.4881 over 201 tests (every formation ever tested, the untested at p = 1).
Detected on 1521 bars of 721882; 1191 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 1484 trades, E -0.085R, 90% CI [-0.129, -0.041], PF 0.83, total -125.8R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@H1 | 104 | -4.7 | 0.909 | 0 | ok |
| XAUUSD@H4 | 33 | -3.2 | 0.818 | 0 | ok |
| NAS100@H1 | 128 | -15.9 | 0.779 | 0 | ok |
| NAS100@H4 | 36 | +1.4 | 1.099 | 0 | ok |
| EURUSD@H1 | 134 | -9.6 | 0.863 | 1 | ok |
| EURUSD@H4 | 35 | +8.4 | 1.738 | 0 | ok |
| GBPUSD@H1 | 127 | -20.4 | 0.718 | 0 | ok |
| GBPUSD@H4 | 44 | -0.3 | 0.985 | 0 | ok |
| USDJPY@H1 | 150 | -17.7 | 0.781 | 0 | ok |
| USDJPY@H4 | 50 | -1.0 | 0.957 | 0 | ok |
| BTCUSD@H1 | 118 | -26.6 | 0.586 | 2 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| BTCUSD@H4 | 35 | -7.9 | 0.601 | 0 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| XTIUSD@H1 | 96 | -8.0 | 0.83 | 0 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |
| XTIUSD@H4 | 40 | -4.5 | 0.768 | 1 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |
| US500@H1 | 124 | -2.2 | 0.958 | 0 | ok |
| US500@H4 | 33 | +2.7 | 1.252 | 0 | ok |
| GER40@H1 | 151 | -12.6 | 0.834 | 0 | ok |
| GER40@H4 | 46 | -3.6 | 0.831 | 0 | ok |

_Run time 271 s._
