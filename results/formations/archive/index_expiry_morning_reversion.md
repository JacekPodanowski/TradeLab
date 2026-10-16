# index_expiry_morning_reversion · NEEDS_MORE_DATA

3rd-Friday morning reversion after the index option SOQ (timing). Claim: with the detected side, 1.0 ATR within 10 bars.
Tracks: NAS100, US500 × M15. Tested 2026-10-16, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** needs_more_data: inconclusive: excess +0.15 R, q 0.313; as a trade -0.12R after costs on 234

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 234 | 117 | +0.152 | [+0.022, +0.282] | 0.0549 |
| high | 97 | 57 | -0.117 | [-0.307, +0.074] | 0.3099 |
| low | 59 | 36 | +0.396 | [+0.155, +0.637] | 0.0088 |
| mid | 78 | 54 | +0.302 | [+0.096, +0.508] | 0.0176 |
| short | 234 | 117 | +0.152 | [+0.022, +0.282] | 0.0549 |
| 1st half | 116 | 58 | +0.162 | [-0.024, +0.348] | 0.1511 |
| 2nd half | 118 | 59 | +0.142 | [-0.044, +0.329] | 0.2065 |
| NAS100@M15 | 117 | 117 | +0.095 | [-0.058, +0.249] | 0.3049 |
| US500@M15 | 117 | 117 | +0.209 | [+0.057, +0.361] | 0.0246 |

Target before stop: 56% of events vs 49% baseline (excess +0.076, 90% CI [+0.011, +0.141]).
FDR: p 0.0549, BH q 0.3127 over 571 tests (every formation ever tested, the untested at p = 1).
Detected on 234 bars of 518815; 234 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 234 trades, E -0.123R, 90% CI [-0.251, +0.005], PF 0.78, total -28.8R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| NAS100@M15 | 117 | -6.0 | 0.898 | 0 | ok |
| US500@M15 | 117 | -22.8 | 0.671 | 0 | ok |

_Run time 13 s._
