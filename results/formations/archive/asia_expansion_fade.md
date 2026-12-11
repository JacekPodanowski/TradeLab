# asia_expansion_fade · REJECTED

Asia-session expansion-bar reversal (fade) (reversal). Claim: with the detected side, 1.0 ATR within 6 bars.
Tracks: NAS100 × M5. Tested 2026-11-03, period 2016-05 .. 2026-05 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.01 R, 90% CI top +0.02 < 0.1; as a trade -0.54R after costs on 12442

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 11207 | 2553 | +0.008 | [-0.007, +0.023] | 0.3679 |
| high | 3926 | 1211 | +0.009 | [-0.016, +0.034] | 0.5441 |
| low | 3985 | 1244 | +0.007 | [-0.018, +0.032] | 0.6448 |
| mid | 3296 | 1348 | +0.008 | [-0.020, +0.035] | 0.6379 |
| long | 5619 | 2364 | -0.020 | [-0.041, +0.001] | 0.1094 |
| short | 5588 | 2366 | +0.036 | [+0.016, +0.057] | 0.0041 |
| 1st half | 5603 | 1266 | +0.019 | [-0.002, +0.040] | 0.1290 |
| 2nd half | 5604 | 1288 | -0.003 | [-0.024, +0.017] | 0.8008 |
| NAS100@M5 | 11207 | 2553 | +0.008 | [-0.007, +0.023] | 0.3679 |

Target before stop: 46% of events vs 44% baseline (excess +0.019, 90% CI [+0.012, +0.027]).
FDR: p 0.3679, BH q 0.7587 over 631 tests (every formation ever tested, the untested at p = 1).
Detected on 15452 bars of 778021; 11207 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 12442 trades, E -0.537R, 90% CI [-0.548, -0.526], PF 0.19, total -6677.1R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| NAS100@M5 | 12442 | -6677.1 | 0.19 | 2786 | ok |

_Run time 17 s._
