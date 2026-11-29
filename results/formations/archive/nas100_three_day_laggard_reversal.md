# nas100_three_day_laggard_reversal · REJECTED

NAS100 three-day underperformance vs US500 reversal (reversal). Claim: with the detected side, 1.0 ATR within 6 bars.
Tracks: NAS100 × H4. Tested 2026-11-11, period 2016-05 .. 2026-05 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.04 R, 90% CI top +0.06 < 0.1; as a trade -0.04R after costs on 449

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 303 | 303 | -0.036 | [-0.129, +0.056] | 0.5182 |
| high | 63 | 63 | -0.112 | [-0.319, +0.096] | 0.3730 |
| low | 150 | 150 | -0.091 | [-0.223, +0.041] | 0.2542 |
| mid | 90 | 90 | +0.107 | [-0.063, +0.278] | 0.2983 |
| long | 303 | 303 | -0.036 | [-0.129, +0.056] | 0.5182 |
| 1st half | 151 | 151 | -0.052 | [-0.185, +0.081] | 0.5192 |
| 2nd half | 152 | 152 | -0.021 | [-0.151, +0.110] | 0.7914 |
| NAS100@H4 | 303 | 303 | -0.036 | [-0.129, +0.056] | 0.5182 |

Target before stop: 48% of events vs 49% baseline (excess -0.001, 90% CI [-0.048, +0.046]).
FDR: p 0.5182, BH q 0.8842 over 679 tests (every formation ever tested, the untested at p = 1).
Detected on 403 bars of 17392; 303 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 449 trades, E -0.035R, 90% CI [-0.108, +0.037], PF 0.92, total -15.9R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| NAS100@H4 | 449 | -15.9 | 0.924 | 0 | ok |

_Run time 8 s._
