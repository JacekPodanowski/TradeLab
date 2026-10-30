# usdcad_oil_break_catchup · NEEDS_MORE_DATA

USD/CAD catch-up after a WTI channel break (reversal). Claim: with the detected side, 1.0 ATR within 20 bars.
Tracks: USDCAD × H4. Tested 2026-10-30, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** needs_more_data: inconclusive: excess +0.07 R, q 0.744; as a trade -0.07R after costs on 337

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 156 | 156 | +0.075 | [-0.056, +0.206] | 0.3474 |
| high | 55 | 55 | +0.102 | [-0.123, +0.327] | 0.4509 |
| low | 57 | 57 | +0.165 | [-0.054, +0.384] | 0.2137 |
| mid | 44 | 44 | -0.076 | [-0.327, +0.174] | 0.6107 |
| long | 57 | 57 | -0.012 | [-0.232, +0.207] | 0.9253 |
| short | 99 | 99 | +0.125 | [-0.041, +0.290] | 0.2135 |
| 1st half | 78 | 78 | +0.163 | [-0.022, +0.347] | 0.1461 |
| 2nd half | 78 | 78 | -0.013 | [-0.202, +0.176] | 0.9080 |
| USDCAD@H4 | 156 | 156 | +0.075 | [-0.056, +0.206] | 0.3474 |

Target before stop: 53% of events vs 50% baseline (excess +0.037, 90% CI [-0.029, +0.103]).
FDR: p 0.3474, BH q 0.7440 over 622 tests (every formation ever tested, the untested at p = 1).
Detected on 319 bars of 17258; 156 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 337 trades, E -0.075R, 90% CI [-0.165, +0.016], PF 0.86, total -25.2R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| USDCAD@H4 | 337 | -25.2 | 0.86 | 0 | ok |

_Run time 7 s._
