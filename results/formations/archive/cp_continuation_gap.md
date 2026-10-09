# cp_continuation_gap · REJECTED

Continuation gap in a trend (chart-pattern catalogue, #65) (continuation). Claim: with the detected side, 1.0 ATR within 1d.
Tracks: XAUUSD, NAS100, EURUSD, GBPUSD, USDJPY, BTCUSD, XTIUSD, US500, GER40 × H1, H4. Tested 2026-10-09, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.01 R, 90% CI top +0.10 < 0.1; as a trade -0.13R after costs on 634

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 583 | 329 | +0.010 | [-0.077, +0.097] | 0.8522 |
| high | 293 | 169 | -0.100 | [-0.218, +0.019] | 0.1654 |
| low | 144 | 107 | +0.097 | [-0.060, +0.255] | 0.3082 |
| mid | 146 | 111 | +0.143 | [-0.016, +0.303] | 0.1385 |
| long | 357 | 225 | -0.008 | [-0.109, +0.094] | 0.9009 |
| short | 226 | 142 | +0.038 | [-0.115, +0.190] | 0.6836 |
| 1st half | 290 | 161 | -0.003 | [-0.129, +0.123] | 0.9688 |
| 2nd half | 293 | 168 | +0.023 | [-0.099, +0.145] | 0.7602 |
| BTCUSD@H1 | 11 | 11 | -0.185 | [-0.729, +0.360] | 0.5524 |
| BTCUSD@H4 | 100 | 100 | +0.180 | [+0.026, +0.335] | 0.0556 |
| EURUSD@H1 | 10 | 10 | -0.006 | [-0.619, +0.607] | 0.9856 |
| EURUSD@H4 | 7 | 7 | +0.034 | [-0.720, +0.789] | 0.9323 |
| GBPUSD@H1 | 9 | 9 | -0.344 | [-0.951, +0.263] | 0.3229 |
| GBPUSD@H4 | 5 | 5 | -0.445 | [-1.279, +0.390] | 0.3193 |
| GER40@H1 | 107 | 106 | +0.100 | [-0.062, +0.263] | 0.3078 |
| GER40@H4 | 38 | 38 | +0.021 | [-0.254, +0.296] | 0.8974 |
| NAS100@H1 | 56 | 56 | +0.025 | [-0.200, +0.250] | 0.8530 |
| NAS100@H4 | 28 | 28 | +0.311 | [+0.014, +0.608] | 0.0855 |
| US500@H1 | 61 | 61 | -0.024 | [-0.244, +0.195] | 0.8528 |
| US500@H4 | 33 | 33 | -0.010 | [-0.289, +0.268] | 0.9500 |
| USDJPY@H1 | 8 | 8 | +0.271 | [-0.419, +0.962] | 0.4812 |
| USDJPY@H4 | 12 | 12 | -0.394 | [-0.850, +0.061] | 0.1479 |
| XAUUSD@H1 | 27 | 27 | -0.094 | [-0.428, +0.239] | 0.6326 |
| XAUUSD@H4 | 16 | 16 | -0.208 | [-0.607, +0.192] | 0.3765 |
| XTIUSD@H1 | 34 | 34 | -0.240 | [-0.560, +0.080] | 0.2133 |
| XTIUSD@H4 | 21 | 21 | -0.397 | [-0.743, -0.050] | 0.0622 |

Target before stop: 48% of events vs 47% baseline (excess +0.015, 90% CI [-0.029, +0.059]).
FDR: p 0.8522, BH q 1.0000 over 190 tests (every formation ever tested, the untested at p = 1).
Detected on 587 bars of 721882; 583 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 634 trades, E -0.131R, 90% CI [-0.214, -0.048], PF 0.75, total -83.0R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@H1 | 27 | -4.2 | 0.721 | 0 | ok |
| XAUUSD@H4 | 17 | -2.4 | 0.716 | 0 | ok |
| NAS100@H1 | 59 | -7.4 | 0.758 | 0 | ok |
| NAS100@H4 | 36 | +4.3 | 1.325 | 0 | ok |
| EURUSD@H1 | 10 | -1.1 | 0.793 | 0 | ok |
| EURUSD@H4 | 11 | -1.4 | 0.742 | 0 | ok |
| GBPUSD@H1 | 9 | -3.7 | 0.422 | 0 | ok |
| GBPUSD@H4 | 7 | -0.3 | 0.907 | 0 | ok |
| USDJPY@H1 | 8 | -0.7 | 0.846 | 0 | ok |
| USDJPY@H4 | 14 | -5.3 | 0.42 | 0 | ok |
| BTCUSD@H1 | 11 | -5.1 | 0.345 | 1 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| BTCUSD@H4 | 101 | -3.7 | 0.919 | 1 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| XTIUSD@H1 | 34 | -14.7 | 0.414 | 0 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |
| XTIUSD@H4 | 25 | -9.5 | 0.447 | 0 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |
| US500@H1 | 64 | -17.8 | 0.519 | 0 | ok |
| US500@H4 | 39 | -5.7 | 0.699 | 0 | ok |
| GER40@H1 | 112 | +4.6 | 1.092 | 2 | ok |
| GER40@H4 | 50 | -9.0 | 0.684 | 0 | ok |

_Run time 797 s._
