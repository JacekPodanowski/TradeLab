# ib_retest_continuation · REJECTED

Initial Balance retest continuation (shallow extension) (continuation). Claim: with the detected side, 0.5 ATR within 12 bars.
Tracks: NAS100, US500 × M5, M15. Tested 2026-10-30, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.00 R, 90% CI top +0.01 < 0.1; as a trade -0.21R after costs on 12892

**Claim warning:** random bars reach the 0.5-ATR target first 66% of the time (> 60%): a wider target makes it a real claim.

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 0.5 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 9141 | 2325 | -0.003 | [-0.018, +0.011] | 0.6882 |
| high | 3164 | 1121 | +0.019 | [-0.005, +0.044] | 0.1887 |
| low | 3252 | 1104 | -0.008 | [-0.031, +0.015] | 0.5751 |
| mid | 2725 | 1179 | -0.025 | [-0.050, +0.000] | 0.1027 |
| long | 5221 | 1642 | -0.004 | [-0.023, +0.014] | 0.7064 |
| short | 3920 | 1419 | -0.002 | [-0.024, +0.019] | 0.8552 |
| 1st half | 4569 | 1147 | -0.004 | [-0.024, +0.015] | 0.7122 |
| 2nd half | 4572 | 1179 | -0.003 | [-0.023, +0.018] | 0.8389 |
| NAS100@M15 | 1238 | 1098 | -0.029 | [-0.062, +0.005] | 0.1562 |
| NAS100@M5 | 2958 | 1833 | -0.003 | [-0.025, +0.018] | 0.8021 |
| US500@M15 | 1409 | 1199 | +0.008 | [-0.023, +0.039] | 0.6796 |
| US500@M5 | 3536 | 2002 | +0.001 | [-0.019, +0.020] | 0.9557 |

Target before stop: 66% of events vs 66% baseline (excess -0.003, 90% CI [-0.012, +0.007]).
FDR: p 0.6882, BH q 0.9712 over 628 tests (every formation ever tested, the untested at p = 1).
Detected on 13273 bars of 2062410; 9141 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 0.5 ATR, closed at the horizon), after costs: 12892 trades, E -0.215R, 90% CI [-0.228, -0.202], PF 0.48, total -2768.5R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| NAS100@M5 | 4246 | -693.0 | 0.579 | 10 | ok |
| NAS100@M15 | 1675 | -179.5 | 0.705 | 1 | ok |
| US500@M5 | 5094 | -1522.7 | 0.337 | 49 | ok |
| US500@M15 | 1877 | -373.3 | 0.5 | 5 | ok |

_Run time 39 s._
