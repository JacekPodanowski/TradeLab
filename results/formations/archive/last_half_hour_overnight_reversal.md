# last_half_hour_overnight_reversal · REJECTED

Last half-hour reversal into the overnight (reversal). Claim: against the detected side, 1.0 ATR within 16 bars.
Tracks: NAS100, US500 × M30. Tested 2026-10-09, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.01 R, 90% CI top +0.02 < 0.1; as a trade -0.21R after costs on 4878

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 4876 | 2480 | -0.011 | [-0.041, +0.019] | 0.5317 |
| high | 1710 | 989 | -0.026 | [-0.075, +0.023] | 0.3783 |
| low | 1736 | 1017 | -0.005 | [-0.054, +0.044] | 0.8618 |
| mid | 1430 | 977 | -0.001 | [-0.054, +0.051] | 0.9639 |
| long | 2388 | 1353 | +0.005 | [-0.040, +0.050] | 0.8666 |
| short | 2488 | 1396 | -0.027 | [-0.068, +0.015] | 0.2909 |
| 1st half | 2438 | 1249 | -0.008 | [-0.049, +0.034] | 0.7633 |
| 2nd half | 2438 | 1231 | -0.015 | [-0.058, +0.028] | 0.5626 |
| NAS100@M30 | 2470 | 2470 | -0.007 | [-0.040, +0.026] | 0.7344 |
| US500@M30 | 2406 | 2406 | -0.016 | [-0.050, +0.018] | 0.4362 |

Target before stop: 45% of events vs 46% baseline (excess -0.011, 90% CI [-0.026, +0.003]).
FDR: p 0.5317, BH q 0.8732 over 202 tests (every formation ever tested, the untested at p = 1).
Detected on 4876 bars of 260050; 4876 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 4878 trades, E -0.214R, 90% CI [-0.243, -0.186], PF 0.63, total -1045.6R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| NAS100@M30 | 2471 | -443.3 | 0.677 | 0 | ok |
| US500@M30 | 2407 | -602.3 | 0.577 | 0 | ok |

_Run time 56 s._
