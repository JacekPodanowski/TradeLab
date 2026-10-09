# pwh_pwl_sweep_reversal_eurusd · NEEDS_MORE_DATA

Previous-week high/low sweep and reversal, EURUSD only (reversal). Claim: with the detected side, 1.5 ATR within 2d.
Tracks: EURUSD × H1. Tested 2026-10-06, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** needs_more_data: inconclusive: excess +0.07 R, q 0.403; as a trade -0.04R after costs on 1201

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.5 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 619 | 615 | +0.071 | [-0.009, +0.152] | 0.1439 |
| high | 230 | 228 | -0.016 | [-0.146, +0.114] | 0.8396 |
| low | 180 | 180 | +0.053 | [-0.098, +0.205] | 0.5613 |
| mid | 209 | 209 | +0.183 | [+0.044, +0.322] | 0.0308 |
| long | 330 | 330 | +0.028 | [-0.082, +0.138] | 0.6736 |
| short | 289 | 289 | +0.121 | [+0.002, +0.239] | 0.0943 |
| 1st half | 309 | 306 | +0.019 | [-0.093, +0.132] | 0.7763 |
| 2nd half | 310 | 309 | +0.123 | [+0.008, +0.238] | 0.0775 |
| EURUSD@H1 | 619 | 615 | +0.071 | [-0.009, +0.152] | 0.1439 |

Target before stop: 41% of events vs 38% baseline (excess +0.035, 90% CI [+0.002, +0.067]).
FDR: p 0.1439, BH q 0.4031 over 122 tests (every formation ever tested, the untested at p = 1).
Detected on 1449 bars of 66361; 619 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.5 ATR, closed at the horizon), after costs: 1201 trades, E -0.036R, 90% CI [-0.095, +0.023], PF 0.94, total -43.4R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| EURUSD@H1 | 1201 | -43.4 | 0.94 | 0 | ok |

_Run time 16 s._
