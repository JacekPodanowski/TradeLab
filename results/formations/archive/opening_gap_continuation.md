# opening_gap_continuation · REJECTED

Large opening gap continues (gap-and-go) (continuation). Claim: with the detected side, 1.5 ATR within 24 bars.
Tracks: NAS100, US500, GER40 × M5, M15. Tested 2026-10-10, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.03 R, 90% CI top +0.03 < 0.1; as a trade -0.17R after costs on 3024

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.5 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 2709 | 1086 | -0.025 | [-0.079, +0.029] | 0.4456 |
| high | 1247 | 542 | -0.079 | [-0.158, -0.000] | 0.0990 |
| low | 665 | 352 | -0.047 | [-0.143, +0.049] | 0.4192 |
| mid | 797 | 454 | +0.078 | [-0.013, +0.168] | 0.1568 |
| long | 1460 | 593 | -0.030 | [-0.102, +0.041] | 0.4868 |
| short | 1249 | 498 | -0.019 | [-0.101, +0.063] | 0.7043 |
| 1st half | 1354 | 592 | -0.073 | [-0.143, -0.003] | 0.0869 |
| 2nd half | 1355 | 494 | +0.023 | [-0.060, +0.105] | 0.6500 |
| GER40@M15 | 488 | 488 | -0.029 | [-0.120, +0.061] | 0.5936 |
| GER40@M5 | 701 | 701 | -0.082 | [-0.157, -0.007] | 0.0739 |
| NAS100@M15 | 348 | 348 | -0.028 | [-0.136, +0.080] | 0.6705 |
| NAS100@M5 | 527 | 527 | +0.039 | [-0.050, +0.127] | 0.4702 |
| US500@M15 | 244 | 244 | -0.043 | [-0.172, +0.085] | 0.5793 |
| US500@M5 | 401 | 401 | +0.009 | [-0.092, +0.110] | 0.8860 |

Target before stop: 39% of events vs 40% baseline (excess -0.010, 90% CI [-0.032, +0.012]).
FDR: p 0.4456, BH q 0.8125 over 217 tests (every formation ever tested, the untested at p = 1).
Detected on 3192 bars of 3073803; 2709 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.5 ATR, closed at the horizon), after costs: 3024 trades, E -0.167R, 90% CI [-0.215, -0.118], PF 0.74, total -504.6R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| NAS100@M5 | 683 | -91.9 | 0.785 | 0 | ok |
| NAS100@M15 | 348 | -48.0 | 0.786 | 0 | ok |
| US500@M5 | 489 | -120.0 | 0.632 | 0 | ok |
| US500@M15 | 244 | -43.4 | 0.731 | 0 | ok |
| GER40@M5 | 772 | -154.0 | 0.697 | 0 | ok |
| GER40@M15 | 488 | -47.3 | 0.844 | 0 | ok |

_Run time 48 s._
