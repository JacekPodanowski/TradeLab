# pre_holiday_friday_up · NEEDS_MORE_DATA

Pre-holiday Friday drift (Monday holidays) (timing). Claim: with the detected side, 1.0 ATR within 24 bars.
Tracks: NAS100, US500 × M15, M30. Tested 2026-10-12, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** needs_more_data: inconclusive: excess +0.14 R, q 0.711; as a trade -0.06R after costs on 160

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 160 | 40 | +0.140 | [-0.087, +0.367] | 0.3055 |
| high | 61 | 20 | +0.326 | [-0.027, +0.679] | 0.1267 |
| low | 36 | 12 | -0.097 | [-0.583, +0.389] | 0.7268 |
| mid | 63 | 22 | +0.095 | [-0.239, +0.429] | 0.6296 |
| long | 160 | 40 | +0.140 | [-0.087, +0.367] | 0.3055 |
| 1st half | 80 | 20 | +0.301 | [-0.009, +0.611] | 0.1096 |
| 2nd half | 80 | 20 | -0.021 | [-0.365, +0.323] | 0.9165 |
| NAS100@M15 | 40 | 40 | +0.087 | [-0.181, +0.356] | 0.5866 |
| NAS100@M30 | 40 | 40 | -0.029 | [-0.299, +0.240] | 0.8551 |
| US500@M15 | 40 | 40 | +0.323 | [+0.070, +0.576] | 0.0380 |
| US500@M30 | 40 | 40 | +0.179 | [-0.087, +0.444] | 0.2635 |

Target before stop: 58% of events vs 51% baseline (excess +0.070, 90% CI [-0.044, +0.183]).
FDR: p 0.3055, BH q 0.7111 over 261 tests (every formation ever tested, the untested at p = 1).
Detected on 160 bars of 780266; 160 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 160 trades, E -0.061R, 90% CI [-0.262, +0.140], PF 0.86, total -9.8R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| NAS100@M15 | 40 | -5.5 | 0.72 | 0 | ok |
| NAS100@M30 | 40 | -3.9 | 0.801 | 0 | ok |
| US500@M15 | 40 | +1.3 | 1.094 | 0 | ok |
| US500@M30 | 40 | -1.7 | 0.898 | 0 | ok |

_Run time 19 s._
