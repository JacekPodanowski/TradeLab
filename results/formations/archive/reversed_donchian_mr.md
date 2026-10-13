# reversed_donchian_mr · REJECTED

Reversed Donchian mean reversion (reversal). Claim: with the detected side, 1.0 ATR within 20 bars.
Tracks: NAS100, US500 × H1, H4. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.03 R, 90% CI top -0.01 < 0.1; as a trade -0.16R after costs on 10662

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 5626 | 2325 | -0.033 | [-0.060, -0.006] | 0.0422 |
| high | 1983 | 957 | -0.081 | [-0.127, -0.035] | 0.0040 |
| low | 2023 | 1037 | -0.045 | [-0.087, -0.002] | 0.0849 |
| mid | 1620 | 952 | +0.039 | [-0.007, +0.086] | 0.1667 |
| long | 2421 | 1265 | -0.035 | [-0.076, +0.006] | 0.1626 |
| short | 3205 | 1616 | -0.032 | [-0.067, +0.003] | 0.1357 |
| 1st half | 2813 | 1188 | -0.041 | [-0.079, -0.004] | 0.0678 |
| 2nd half | 2813 | 1137 | -0.025 | [-0.063, +0.014] | 0.2893 |
| NAS100@H1 | 2304 | 2019 | -0.032 | [-0.067, +0.003] | 0.1269 |
| NAS100@H4 | 517 | 515 | -0.072 | [-0.145, +0.000] | 0.1016 |
| US500@H1 | 2295 | 2016 | -0.017 | [-0.051, +0.018] | 0.4342 |
| US500@H4 | 510 | 504 | -0.071 | [-0.144, +0.002] | 0.1114 |

Target before stop: 48% of events vs 50% baseline (excess -0.016, 90% CI [-0.030, -0.003]).
FDR: p 0.0422, BH q 0.2260 over 300 tests (every formation ever tested, the untested at p = 1).
Detected on 11483 bars of 165317; 5626 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 10662 trades, E -0.164R, 90% CI [-0.185, -0.144], PF 0.71, total -1751.1R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| NAS100@H1 | 4138 | -556.2 | 0.757 | 10 | ok |
| NAS100@H4 | 1170 | -125.3 | 0.805 | 3 | ok |
| US500@H1 | 4213 | -897.7 | 0.634 | 13 | ok |
| US500@H4 | 1141 | -171.9 | 0.731 | 9 | ok |

_Run time 21 s._
