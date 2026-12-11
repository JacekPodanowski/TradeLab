# volatility_spike_reversal · REJECTED

Volatility-spike reversal (reversal). Claim: with the detected side, 1.0 ATR within 6 bars.
Tracks: XAUUSD, XTIUSD × H4. Tested 2026-11-03, period 2016-05 .. 2026-05 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.04 R, 90% CI top +0.01 < 0.1; as a trade -0.11R after costs on 1542

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 1094 | 888 | -0.039 | [-0.088, +0.010] | 0.1865 |
| high | 414 | 353 | -0.009 | [-0.089, +0.071] | 0.8558 |
| low | 377 | 343 | -0.083 | [-0.164, -0.002] | 0.0917 |
| mid | 303 | 285 | -0.026 | [-0.118, +0.066] | 0.6410 |
| long | 588 | 537 | -0.055 | [-0.121, +0.012] | 0.1789 |
| short | 506 | 471 | -0.021 | [-0.094, +0.051] | 0.6273 |
| 1st half | 547 | 455 | -0.071 | [-0.139, -0.002] | 0.0899 |
| 2nd half | 547 | 433 | -0.008 | [-0.078, +0.062] | 0.8528 |
| XAUUSD@H4 | 550 | 513 | -0.031 | [-0.099, +0.037] | 0.4579 |
| XTIUSD@H4 | 544 | 521 | -0.048 | [-0.116, +0.020] | 0.2439 |

Target before stop: 44% of events vs 45% baseline (excess -0.014, 90% CI [-0.039, +0.011]).
FDR: p 0.1865, BH q 0.5719 over 638 tests (every formation ever tested, the untested at p = 1).
Detected on 1297 bars of 30691; 1094 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 1542 trades, E -0.114R, 90% CI [-0.153, -0.074], PF 0.78, total -175.0R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@H4 | 778 | -70.9 | 0.823 | 1 | ok |
| XTIUSD@H4 | 764 | -104.1 | 0.746 | 4 | 14 of 120 months without bars (2016-05 .. 2017-06); 1 thin months (2017-07) |

_Run time 10 s._
