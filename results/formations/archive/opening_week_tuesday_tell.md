# opening_week_tuesday_tell · NEEDS_MORE_DATA

Opening-week Tuesday-close directional tell (breakout). Claim: with the detected side, 1.0 ATR within 12 bars.
Tracks: NAS100, US500 × H4. Tested 2026-10-14, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** needs_more_data: inconclusive: excess +0.05 R, q 0.914; as a trade -0.05R after costs on 252

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 251 | 176 | +0.050 | [-0.075, +0.176] | 0.5077 |
| high | 88 | 60 | +0.090 | [-0.125, +0.305] | 0.4873 |
| low | 83 | 69 | -0.000 | [-0.204, +0.203] | 0.9981 |
| mid | 80 | 61 | +0.060 | [-0.162, +0.281] | 0.6542 |
| long | 130 | 90 | +0.045 | [-0.127, +0.218] | 0.6632 |
| short | 121 | 87 | +0.056 | [-0.129, +0.241] | 0.6171 |
| 1st half | 125 | 97 | -0.030 | [-0.202, +0.142] | 0.7724 |
| 2nd half | 126 | 79 | +0.130 | [-0.055, +0.316] | 0.2454 |
| NAS100@H4 | 125 | 125 | +0.004 | [-0.143, +0.152] | 0.9614 |
| US500@H4 | 126 | 126 | +0.096 | [-0.051, +0.243] | 0.2805 |

Target before stop: 52% of events vs 49% baseline (excess +0.024, 90% CI [-0.039, +0.087]).
FDR: p 0.5077, BH q 0.9138 over 540 tests (every formation ever tested, the untested at p = 1).
Detected on 251 bars of 34177; 251 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 252 trades, E -0.055R, 90% CI [-0.175, +0.066], PF 0.89, total -13.8R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| NAS100@H4 | 126 | -6.3 | 0.902 | 0 | ok |
| US500@H4 | 126 | -7.4 | 0.885 | 0 | ok |

_Run time 6 s._
