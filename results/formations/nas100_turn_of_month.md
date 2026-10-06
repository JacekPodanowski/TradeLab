# nas100_turn_of_month · NEEDS_MORE_DATA

NAS100 turn of the month (last trading day to the third of the next month) (timing). Claim: with the detected side, 0.5 ATR within 4d.
Tracks: NAS100 × H1. Tested 2026-10-06, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** needs_more_data: inconclusive: excess +0.06 R, q 0.654; as a trade +0.04R after costs on 109

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 0.5 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 108 | 108 | +0.062 | [-0.036, +0.161] | 0.2970 |
| high | 42 | 42 | -0.040 | [-0.219, +0.139] | 0.7102 |
| low | 44 | 44 | +0.127 | [-0.011, +0.266] | 0.1295 |
| mid | 22 | 22 | +0.127 | [-0.096, +0.351] | 0.3384 |
| long | 108 | 108 | +0.062 | [-0.036, +0.161] | 0.2970 |
| 1st half | 54 | 54 | +0.130 | [+0.003, +0.256] | 0.0928 |
| 2nd half | 54 | 54 | -0.005 | [-0.158, +0.148] | 0.9572 |
| NAS100@H1 | 108 | 108 | +0.062 | [-0.036, +0.161] | 0.2970 |

Target before stop: 65% of events vs 59% baseline (excess +0.060, 90% CI [-0.016, +0.137]).
FDR: p 0.2970, BH q 0.6537 over 121 tests (every formation ever tested, the untested at p = 1).
Detected on 108 bars of 65277; 108 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 0.5 ATR, closed at the horizon), after costs: 109 trades, E +0.039R, 90% CI [-0.058, +0.136], PF 1.16, total +4.3R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| NAS100@H1 | 109 | +4.3 | 1.157 | 0 | ok |

_Run time 12 s._
