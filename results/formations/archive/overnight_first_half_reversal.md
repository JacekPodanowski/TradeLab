# overnight_first_half_reversal · REJECTED

Overnight-gap reversal into the first half-hour (US indices) (reversal). Claim: with the detected side, 1.0 ATR within 6 bars.
Tracks: US500, NAS100 × M5. Tested 2026-10-15, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.01 R, 90% CI top +0.02 < 0.1; as a trade -0.34R after costs on 9894

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 5337 | 2577 | -0.008 | [-0.035, +0.018] | 0.6012 |
| high | 1254 | 720 | +0.011 | [-0.043, +0.065] | 0.7354 |
| low | 2399 | 1310 | -0.003 | [-0.042, +0.035] | 0.8853 |
| mid | 1684 | 1071 | -0.030 | [-0.076, +0.016] | 0.2792 |
| long | 2386 | 1331 | +0.023 | [-0.017, +0.063] | 0.3426 |
| short | 2951 | 1607 | -0.034 | [-0.070, +0.002] | 0.1229 |
| 1st half | 2668 | 1293 | -0.037 | [-0.075, +0.001] | 0.1071 |
| 2nd half | 2669 | 1284 | +0.020 | [-0.017, +0.057] | 0.3759 |
| NAS100@M5 | 2675 | 2577 | -0.043 | [-0.075, -0.011] | 0.0283 |
| US500@M5 | 2662 | 2577 | +0.026 | [-0.006, +0.058] | 0.1802 |

Target before stop: 49% of events vs 49% baseline (excess -0.001, 90% CI [-0.015, +0.012]).
FDR: p 0.6012, BH q - over 555 tests (every formation ever tested, the untested at p = 1).
Detected on 10282 bars of 1543595; 5337 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 9894 trades, E -0.338R, 90% CI [-0.358, -0.319], PF 0.47, total -3349.0R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| US500@M5 | 4812 | -1939.5 | 0.394 | 229 | ok |
| NAS100@M5 | 5082 | -1409.5 | 0.548 | 33 | ok |

_Run time 26 s._
