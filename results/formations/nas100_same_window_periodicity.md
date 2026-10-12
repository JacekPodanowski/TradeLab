# nas100_same_window_periodicity · REJECTED

Same intraday window continues next day (intraday periodicity) (continuation). Claim: with the detected side, 1.0 ATR within 48 bars.
Tracks: NAS100 × M30. Tested 2026-10-12, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.01 R, 90% CI top +0.05 < 0.1; as a trade -0.20R after costs on 3423

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 2168 | 1808 | +0.014 | [-0.020, +0.048] | 0.5023 |
| high | 769 | 644 | +0.039 | [-0.017, +0.095] | 0.2557 |
| low | 754 | 650 | +0.022 | [-0.038, +0.081] | 0.5481 |
| mid | 645 | 539 | -0.025 | [-0.089, +0.040] | 0.5329 |
| long | 1107 | 1107 | +0.039 | [-0.012, +0.091] | 0.2059 |
| short | 1061 | 1061 | -0.013 | [-0.066, +0.041] | 0.7014 |
| 1st half | 1084 | 913 | +0.051 | [+0.002, +0.101] | 0.0869 |
| 2nd half | 1084 | 896 | -0.023 | [-0.071, +0.024] | 0.4190 |
| NAS100@M30 | 2168 | 1808 | +0.014 | [-0.020, +0.048] | 0.5023 |

Target before stop: 51% of events vs 50% baseline (excess +0.009, 90% CI [-0.008, +0.025]).
FDR: p 0.5023, BH q 0.8559 over 259 tests (every formation ever tested, the untested at p = 1).
Detected on 4941 bars of 130772; 2168 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 3423 trades, E -0.202R, 90% CI [-0.231, -0.174], PF 0.66, total -692.6R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| NAS100@M30 | 3423 | -692.6 | 0.659 | 0 | ok |

_Run time 7 s._
