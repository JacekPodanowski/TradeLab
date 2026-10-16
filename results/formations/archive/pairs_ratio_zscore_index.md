# pairs_ratio_zscore_index · REJECTED

Cross-index ratio z-score reversion (NAS100 vs US500) (reversal). Claim: with the detected side, 1.0 ATR within 12 bars.
Tracks: NAS100 × H1. Tested 2026-10-16, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.04 R, 90% CI top +0.01 < 0.1; as a trade -0.14R after costs on 1374

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 1049 | 1014 | -0.035 | [-0.086, +0.015] | 0.2463 |
| high | 383 | 373 | -0.027 | [-0.110, +0.055] | 0.5867 |
| low | 351 | 343 | -0.043 | [-0.129, +0.044] | 0.4150 |
| mid | 315 | 310 | -0.037 | [-0.130, +0.056] | 0.5113 |
| long | 499 | 492 | -0.035 | [-0.110, +0.039] | 0.4304 |
| short | 550 | 543 | -0.035 | [-0.104, +0.034] | 0.3988 |
| 1st half | 524 | 508 | -0.099 | [-0.170, -0.028] | 0.0219 |
| 2nd half | 525 | 506 | +0.028 | [-0.043, +0.099] | 0.5100 |
| NAS100@H1 | 1049 | 1014 | -0.035 | [-0.086, +0.015] | 0.2463 |

Target before stop: 46% of events vs 48% baseline (excess -0.015, 90% CI [-0.040, +0.010]).
FDR: p 0.2463, BH q 0.6631 over 568 tests (every formation ever tested, the untested at p = 1).
Detected on 1451 bars of 65590; 1049 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 1374 trades, E -0.139R, 90% CI [-0.182, -0.095], PF 0.75, total -190.5R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| NAS100@H1 | 1374 | -190.5 | 0.745 | 5 | ok |

_Run time 8 s._
