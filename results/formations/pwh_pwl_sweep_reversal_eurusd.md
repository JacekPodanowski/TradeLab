# pwh_pwl_sweep_reversal_eurusd · NEEDS_MORE_DATA

Previous-week high/low sweep and reversal, EURUSD only (reversal). Claim: with the detected side, 1.5 ATR within 2d.
Tracks: EURUSD × H1. Tested 2026-10-06, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** needs_more_data: inconclusive: excess +0.07 R, q 0.394; as a trade -0.04R after costs on 1201

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.5 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 619 | 615 | +0.074 | [-0.006, +0.154] | 0.1297 |
| high | 230 | 228 | -0.023 | [-0.152, +0.107] | 0.7739 |
| low | 180 | 180 | +0.071 | [-0.080, +0.223] | 0.4360 |
| mid | 209 | 209 | +0.182 | [+0.043, +0.321] | 0.0315 |
| long | 330 | 330 | +0.024 | [-0.086, +0.133] | 0.7214 |
| short | 289 | 289 | +0.131 | [+0.013, +0.250] | 0.0692 |
| 1st half | 309 | 306 | +0.023 | [-0.090, +0.135] | 0.7402 |
| 2nd half | 310 | 309 | +0.125 | [+0.010, +0.239] | 0.0730 |
| EURUSD@H1 | 619 | 615 | +0.074 | [-0.006, +0.154] | 0.1297 |

Target before stop: 41% of events vs 37% baseline (excess +0.036, 90% CI [+0.003, +0.068]).
FDR: p 0.1297, BH q 0.3938 over 112 tests (every formation ever tested, the untested at p = 1).
Detected on 1449 bars of 65545; 619 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.5 ATR, closed at the horizon), after costs: 1201 trades, E -0.036R, 90% CI [-0.095, +0.023], PF 0.94, total -43.4R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| EURUSD@H1 | 1201 | -43.4 | 0.94 | 0 | ok |

_Run time 12 s._
