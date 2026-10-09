# nas100_turn_of_month_wide · NEEDS_MORE_DATA

Index turn of the month (last trading day to the third of the next month) (timing). Claim: with the detected side, 0.5 ATR within 4d.
Tracks: NAS100, US500 × H1. Tested 2026-10-09, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** needs_more_data: inconclusive: excess +0.07 R, q 0.556; as a trade +0.03R after costs on 218

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 0.5 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 216 | 108 | +0.068 | [-0.023, +0.158] | 0.2193 |
| high | 76 | 44 | -0.037 | [-0.201, +0.127] | 0.7075 |
| low | 98 | 56 | +0.115 | [-0.004, +0.234] | 0.1108 |
| mid | 42 | 28 | +0.145 | [-0.063, +0.353] | 0.2448 |
| long | 216 | 108 | +0.068 | [-0.023, +0.158] | 0.2193 |
| 1st half | 108 | 54 | +0.136 | [+0.024, +0.248] | 0.0470 |
| 2nd half | 108 | 54 | -0.001 | [-0.145, +0.143] | 0.9917 |
| NAS100@H1 | 108 | 108 | +0.062 | [-0.036, +0.161] | 0.2970 |
| US500@H1 | 108 | 108 | +0.073 | [-0.027, +0.173] | 0.2308 |

Target before stop: 67% of events vs 59% baseline (excess +0.080, 90% CI [+0.013, +0.148]).
FDR: p 0.2193, BH q 0.5564 over 203 tests (every formation ever tested, the untested at p = 1).
Detected on 216 bars of 130421; 216 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 0.5 ATR, closed at the horizon), after costs: 218 trades, E +0.025R, 90% CI [-0.062, +0.113], PF 1.10, total +5.5R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| NAS100@H1 | 109 | +3.5 | 1.127 | 0 | ok |
| US500@H1 | 109 | +2.0 | 1.072 | 0 | ok |

_Run time 37 s._
