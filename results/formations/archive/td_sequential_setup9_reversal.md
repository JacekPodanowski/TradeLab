# td_sequential_setup9_reversal · REJECTED

TD Sequential 9-count setup exhaustion reversal (reversal). Claim: with the detected side, 1.0 ATR within 13 bars.
Tracks: NAS100, US500, GER40, XAUUSD, XTIUSD, EURUSD, USDJPY × M15, H1, H4. Tested 2026-10-16, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: edge +0.02 R (q 0.008) doesn't pay: -0.20R after costs

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 51827 | 2594 | +0.018 | [+0.010, +0.026] | 0.0003 |
| high | 18139 | 2301 | +0.016 | [+0.002, +0.030] | 0.0541 |
| low | 18388 | 2298 | +0.027 | [+0.014, +0.041] | 0.0006 |
| mid | 15300 | 2463 | +0.008 | [-0.006, +0.023] | 0.3299 |
| long | 23536 | 2591 | +0.024 | [+0.011, +0.036] | 0.0015 |
| short | 28291 | 2591 | +0.013 | [+0.002, +0.024] | 0.0466 |
| 1st half | 25913 | 1355 | +0.018 | [+0.006, +0.029] | 0.0135 |
| 2nd half | 25914 | 1240 | +0.018 | [+0.007, +0.030] | 0.0077 |
| EURUSD@H1 | 1523 | 1371 | +0.040 | [-0.002, +0.081] | 0.1146 |
| EURUSD@H4 | 316 | 316 | -0.053 | [-0.146, +0.039] | 0.3425 |
| EURUSD@M15 | 5908 | 2492 | +0.040 | [+0.019, +0.061] | 0.0015 |
| GER40@H1 | 1447 | 1303 | -0.007 | [-0.051, +0.037] | 0.7965 |
| GER40@H4 | 338 | 338 | +0.001 | [-0.090, +0.093] | 0.9791 |
| GER40@M15 | 5609 | 2431 | +0.025 | [+0.004, +0.047] | 0.0539 |
| NAS100@H1 | 1518 | 1337 | -0.051 | [-0.092, -0.010] | 0.0406 |
| NAS100@H4 | 336 | 336 | +0.127 | [+0.037, +0.217] | 0.0210 |
| NAS100@M15 | 5889 | 2463 | -0.002 | [-0.023, +0.019] | 0.8824 |
| US500@H1 | 1458 | 1285 | -0.008 | [-0.051, +0.034] | 0.7428 |
| US500@H4 | 336 | 336 | +0.004 | [-0.086, +0.095] | 0.9394 |
| US500@M15 | 5569 | 2434 | +0.018 | [-0.003, +0.039] | 0.1611 |
| USDJPY@H1 | 1509 | 1374 | -0.041 | [-0.084, +0.002] | 0.1137 |
| USDJPY@H4 | 351 | 351 | -0.001 | [-0.090, +0.087] | 0.9780 |
| USDJPY@M15 | 6022 | 2481 | +0.036 | [+0.015, +0.057] | 0.0050 |
| XAUUSD@H1 | 1468 | 1322 | +0.021 | [-0.022, +0.064] | 0.4277 |
| XAUUSD@H4 | 345 | 345 | +0.034 | [-0.054, +0.122] | 0.5247 |
| XAUUSD@M15 | 5671 | 2443 | +0.027 | [+0.005, +0.048] | 0.0414 |
| XTIUSD@H1 | 1189 | 1093 | -0.003 | [-0.051, +0.045] | 0.9081 |
| XTIUSD@H4 | 275 | 275 | +0.042 | [-0.056, +0.141] | 0.4779 |
| XTIUSD@M15 | 4750 | 2108 | +0.026 | [+0.002, +0.050] | 0.0733 |

Target before stop: 48% of events vs 47% baseline (excess +0.008, 90% CI [+0.004, +0.013]).
FDR: p 0.0003, BH q 0.0080 over 565 tests (every formation ever tested, the untested at p = 1).
Detected on 53678 bars of 2358009; 51827 events after the no-overlap rule.

## Mini-backtest

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 53556 trades, E -0.199R, 90% CI [-0.207, -0.191], PF 0.65, total -10680.1R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| NAS100@M15 | 5930 | -1402.2 | 0.583 | 173 | ok |
| NAS100@H1 | 1586 | -282.9 | 0.681 | 6 | ok |
| NAS100@H4 | 418 | +1.1 | 1.006 | 2 | ok |
| US500@M15 | 5460 | -1991.9 | 0.415 | 284 | ok |
| US500@H1 | 1505 | -367.2 | 0.578 | 13 | ok |
| US500@H4 | 405 | -61.3 | 0.725 | 2 | ok |
| GER40@M15 | 5770 | -1060.6 | 0.665 | 43 | ok |
| GER40@H1 | 1497 | -191.8 | 0.765 | 8 | ok |
| GER40@H4 | 406 | -14.0 | 0.932 | 7 | ok |
| XAUUSD@M15 | 5856 | -960.2 | 0.702 | 16 | ok |
| XAUUSD@H1 | 1531 | -129.1 | 0.84 | 3 | ok |
| XAUUSD@H4 | 427 | +0.1 | 1.001 | 2 | ok |
| XTIUSD@M15 | 4913 | -1282.8 | 0.559 | 10 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |
| XTIUSD@H1 | 1252 | -196.3 | 0.717 | 3 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |
| XTIUSD@H4 | 332 | -12.6 | 0.925 | 4 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |
| EURUSD@M15 | 6094 | -995.8 | 0.705 | 13 | ok |
| EURUSD@H1 | 1555 | -101.6 | 0.872 | 3 | ok |
| EURUSD@H4 | 398 | -48.9 | 0.779 | 0 | ok |
| USDJPY@M15 | 6219 | -1293.1 | 0.644 | 20 | ok |
| USDJPY@H1 | 1567 | -256.4 | 0.715 | 2 | ok |
| USDJPY@H4 | 435 | -32.6 | 0.86 | 0 | ok |

_Run time 134 s._
