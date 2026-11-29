# pivot_pullback · REJECTED

Daily-pivot pullback (London-open bias) (reversal). Claim: with the detected side, 1.0 ATR within 20 bars.
Tracks: XAUUSD × M15. Tested 2026-11-09, period 2016-05 .. 2026-05 (the 6-month holdout untouched).

**Verdict:** rejected: doesn't pay: excess +0.04 R (q 0.729), but as a trade -0.11R after costs, 90% CI top -0.05 < 0 on 717

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 590 | 571 | +0.041 | [-0.027, +0.108] | 0.3220 |
| high | 168 | 165 | +0.011 | [-0.116, +0.138] | 0.8850 |
| low | 237 | 232 | +0.109 | [+0.003, +0.215] | 0.0920 |
| mid | 185 | 183 | -0.020 | [-0.144, +0.103] | 0.7869 |
| long | 283 | 274 | +0.068 | [-0.031, +0.166] | 0.2571 |
| short | 307 | 297 | +0.016 | [-0.077, +0.108] | 0.7829 |
| 1st half | 295 | 284 | +0.078 | [-0.017, +0.172] | 0.1752 |
| 2nd half | 295 | 287 | +0.004 | [-0.093, +0.101] | 0.9503 |
| XAUUSD@M15 | 590 | 571 | +0.041 | [-0.027, +0.108] | 0.3220 |

Target before stop: 52% of events vs 50% baseline (excess +0.022, 90% CI [-0.012, +0.056]).
FDR: p 0.3220, BH q 0.7285 over 671 tests (every formation ever tested, the untested at p = 1).
Detected on 776 bars of 261780; 590 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 717 trades, E -0.113R, 90% CI [-0.171, -0.054], PF 0.79, total -80.7R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@M15 | 717 | -80.7 | 0.79 | 1 | ok |

_Run time 12 s._
