# td_sequential_setup · REJECTED

TD Sequential Setup 9-count exhaustion (reversal). Claim: with the detected side, 1.0 ATR within 10 bars.
Tracks: XAUUSD, NAS100, EURUSD, BTCUSD × H1, H4. Tested 2026-10-11, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.00 R, 90% CI top +0.01 < 0.1; as a trade -0.13R after costs on 7541

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 7276 | 2468 | -0.005 | [-0.025, +0.015] | 0.6845 |
| high | 2566 | 1402 | -0.043 | [-0.075, -0.011] | 0.0252 |
| low | 2664 | 1524 | +0.023 | [-0.009, +0.056] | 0.2360 |
| mid | 2046 | 1376 | +0.006 | [-0.030, +0.042] | 0.7714 |
| long | 3197 | 1745 | +0.000 | [-0.031, +0.031] | 0.9922 |
| short | 4079 | 2017 | -0.009 | [-0.035, +0.017] | 0.5746 |
| 1st half | 3638 | 1262 | -0.016 | [-0.043, +0.012] | 0.3527 |
| 2nd half | 3638 | 1207 | +0.006 | [-0.022, +0.034] | 0.7265 |
| BTCUSD@H1 | 1245 | 1114 | -0.046 | [-0.095, +0.002] | 0.1163 |
| BTCUSD@H4 | 368 | 368 | -0.017 | [-0.108, +0.074] | 0.7594 |
| EURUSD@H1 | 1554 | 1381 | +0.035 | [-0.005, +0.075] | 0.1448 |
| EURUSD@H4 | 327 | 327 | -0.061 | [-0.152, +0.030] | 0.2683 |
| NAS100@H1 | 1566 | 1359 | -0.053 | [-0.092, -0.013] | 0.0278 |
| NAS100@H4 | 350 | 350 | +0.122 | [+0.034, +0.209] | 0.0223 |
| XAUUSD@H1 | 1509 | 1335 | +0.013 | [-0.029, +0.055] | 0.6120 |
| XAUUSD@H4 | 357 | 357 | +0.040 | [-0.047, +0.126] | 0.4468 |

Target before stop: 46% of events vs 46% baseline (excess -0.001, 90% CI [-0.011, +0.009]).
FDR: p 0.6845, BH q 0.9127 over 223 tests (every formation ever tested, the untested at p = 1).
Detected on 7316 bars of 326408; 7276 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 7541 trades, E -0.128R, 90% CI [-0.147, -0.109], PF 0.76, total -964.6R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@H1 | 1532 | -129.5 | 0.838 | 3 | ok |
| XAUUSD@H4 | 427 | -1.4 | 0.993 | 2 | ok |
| NAS100@H1 | 1588 | -283.1 | 0.671 | 6 | ok |
| NAS100@H4 | 418 | +2.4 | 1.012 | 2 | ok |
| EURUSD@H1 | 1555 | -101.3 | 0.869 | 3 | ok |
| EURUSD@H4 | 398 | -49.5 | 0.774 | 0 | ok |
| BTCUSD@H1 | 1253 | -330.6 | 0.565 | 12 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| BTCUSD@H4 | 370 | -71.5 | 0.673 | 0 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |

_Run time 30 s._
