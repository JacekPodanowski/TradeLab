# session_extreme_shallow_fade · REJECTED

Shallow session-extreme fade (reversal). Claim: with the detected side, 0.5 ATR within 20 bars.
Tracks: NAS100, US500 × M5, M15. Tested 2026-10-09, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.02 R, 90% CI top +0.04 < 0.1; as a trade -0.20R after costs on 8852

**Claim warning:** random bars reach the 0.5-ATR target first 66% of the time (> 60%): a wider target makes it a real claim.

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 0.5 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 7097 | 2234 | +0.023 | [+0.007, +0.040] | 0.0179 |
| high | 2481 | 1112 | +0.040 | [+0.013, +0.067] | 0.0157 |
| low | 2421 | 941 | +0.021 | [-0.007, +0.048] | 0.2140 |
| mid | 2195 | 1110 | +0.008 | [-0.021, +0.037] | 0.6417 |
| long | 3140 | 1428 | +0.030 | [+0.006, +0.054] | 0.0416 |
| short | 3957 | 1608 | +0.018 | [-0.003, +0.040] | 0.1665 |
| 1st half | 3548 | 1109 | +0.033 | [+0.010, +0.055] | 0.0181 |
| 2nd half | 3549 | 1126 | +0.014 | [-0.009, +0.038] | 0.3130 |
| NAS100@M15 | 1104 | 1008 | +0.007 | [-0.028, +0.043] | 0.7386 |
| NAS100@M5 | 2187 | 1716 | +0.011 | [-0.014, +0.036] | 0.4719 |
| US500@M15 | 1334 | 1210 | +0.044 | [+0.012, +0.076] | 0.0237 |
| US500@M5 | 2472 | 1891 | +0.031 | [+0.008, +0.054] | 0.0285 |

Target before stop: 68% of events vs 66% baseline (excess +0.015, 90% CI [+0.005, +0.026]).
FDR: p 0.0179, BH q 0.1325 over 207 tests (every formation ever tested, the untested at p = 1).
Detected on 9115 bars of 2062410; 7097 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 0.5 ATR, closed at the horizon), after costs: 8852 trades, E -0.202R, 90% CI [-0.218, -0.186], PF 0.52, total -1785.7R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| NAS100@M5 | 2843 | -464.3 | 0.601 | 7 | ok |
| NAS100@M15 | 1257 | -165.4 | 0.668 | 1 | ok |
| US500@M5 | 3209 | -847.3 | 0.411 | 28 | ok |
| US500@M15 | 1543 | -308.7 | 0.521 | 2 | ok |

_Run time 83 s._
