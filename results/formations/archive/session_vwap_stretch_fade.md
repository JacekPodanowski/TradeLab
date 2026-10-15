# session_vwap_stretch_fade · REJECTED

Session-VWAP stretch fade (reversal). Claim: with the detected side, 1.0 ATR within 10 bars.
Tracks: XAUUSD × M15. Tested 2026-10-15, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.01 R, 90% CI top +0.01 < 0.1; as a trade -0.18R after costs on 9310

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 5041 | 2279 | -0.011 | [-0.034, +0.011] | 0.4049 |
| high | 1990 | 1104 | -0.001 | [-0.036, +0.034] | 0.9686 |
| low | 1566 | 977 | -0.014 | [-0.055, +0.027] | 0.5760 |
| mid | 1485 | 1058 | -0.023 | [-0.064, +0.018] | 0.3626 |
| long | 2314 | 1232 | +0.011 | [-0.023, +0.044] | 0.5920 |
| short | 2727 | 1419 | -0.030 | [-0.061, +0.000] | 0.1003 |
| 1st half | 2520 | 1150 | -0.021 | [-0.054, +0.013] | 0.3108 |
| 2nd half | 2521 | 1130 | -0.002 | [-0.032, +0.028] | 0.9079 |
| XAUUSD@M15 | 5041 | 2279 | -0.011 | [-0.034, +0.011] | 0.4049 |

Target before stop: 44% of events vs 45% baseline (excess -0.006, 90% CI [-0.018, +0.006]).
FDR: p 0.4049, BH q 0.8272 over 554 tests (every formation ever tested, the untested at p = 1).
Detected on 17559 bars of 261868; 5041 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 9310 trades, E -0.180R, 90% CI [-0.196, -0.164], PF 0.68, total -1674.3R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@M15 | 9310 | -1674.3 | 0.675 | 7 | ok |

_Run time 11 s._
