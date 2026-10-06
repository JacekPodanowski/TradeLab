# asian_range_judas_swing · REJECTED

Asian-range false break at the London open ("Judas swing") (reversal). Claim: with the detected side, 1.0 ATR within 3h.
Tracks: EURUSD, GBPUSD, XAUUSD × M5, M15. Tested 2026-10-06, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.01 R, 90% CI top +0.01 < 0.1; as a trade -0.30R after costs on 14653

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 9447 | 2426 | -0.012 | [-0.031, +0.008] | 0.3246 |
| high | 3043 | 1290 | -0.037 | [-0.071, -0.003] | 0.0704 |
| low | 3392 | 1389 | +0.025 | [-0.007, +0.057] | 0.2024 |
| mid | 3012 | 1536 | -0.027 | [-0.059, +0.005] | 0.1589 |
| long | 4746 | 1648 | -0.007 | [-0.034, +0.021] | 0.6855 |
| short | 4701 | 1652 | -0.017 | [-0.044, +0.011] | 0.3173 |
| 1st half | 4719 | 1211 | -0.026 | [-0.054, +0.002] | 0.1273 |
| 2nd half | 4728 | 1215 | +0.002 | [-0.025, +0.030] | 0.8848 |
| EURUSD@M15 | 1541 | 1443 | +0.014 | [-0.029, +0.056] | 0.5952 |
| EURUSD@M5 | 1905 | 1749 | -0.017 | [-0.055, +0.020] | 0.4472 |
| GBPUSD@M15 | 1594 | 1476 | +0.001 | [-0.040, +0.042] | 0.9570 |
| GBPUSD@M5 | 1943 | 1767 | -0.006 | [-0.043, +0.032] | 0.8075 |
| XAUUSD@M15 | 1101 | 1080 | -0.019 | [-0.068, +0.031] | 0.5309 |
| XAUUSD@M5 | 1363 | 1331 | -0.051 | [-0.096, -0.006] | 0.0608 |

Target before stop: 48% of events vs 49% baseline (excess -0.006, 90% CI [-0.016, +0.004]).
FDR: p 0.3246, BH q 0.7128 over 101 tests (every formation ever tested, the untested at p = 1).
Detected on 16137 bars of 3084305; 9447 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 14653 trades, E -0.301R, 90% CI [-0.317, -0.285], PF 0.52, total -4406.4R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| EURUSD@M5 | 3357 | -1121.2 | 0.487 | 2 | ok |
| EURUSD@M15 | 2022 | -457.3 | 0.622 | 8 | ok |
| GBPUSD@M5 | 3442 | -1109.6 | 0.495 | 1 | ok |
| GBPUSD@M15 | 2080 | -401.9 | 0.665 | 3 | ok |
| XAUUSD@M5 | 2382 | -960.3 | 0.397 | 3 | ok |
| XAUUSD@M15 | 1370 | -356.1 | 0.565 | 0 | ok |

_Run time 660 s._
