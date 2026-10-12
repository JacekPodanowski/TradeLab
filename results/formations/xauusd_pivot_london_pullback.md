# xauusd_pivot_london_pullback · REJECTED

Gold London-open classic-pivot pullback (reversal). Claim: with the detected side, 1.0 ATR within 24 bars.
Tracks: XAUUSD × M15. Tested 2026-10-12, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.01 R, 90% CI top +0.07 < 0.1; as a trade -0.16R after costs on 1569

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 950 | 923 | +0.013 | [-0.041, +0.066] | 0.6982 |
| high | 320 | 311 | -0.013 | [-0.104, +0.079] | 0.8205 |
| low | 324 | 320 | -0.016 | [-0.108, +0.075] | 0.7686 |
| mid | 306 | 302 | +0.069 | [-0.025, +0.163] | 0.2238 |
| long | 463 | 447 | +0.008 | [-0.068, +0.084] | 0.8633 |
| short | 487 | 476 | +0.017 | [-0.058, +0.092] | 0.7094 |
| 1st half | 475 | 468 | -0.042 | [-0.117, +0.034] | 0.3624 |
| 2nd half | 475 | 455 | +0.067 | [-0.009, +0.142] | 0.1467 |
| XAUUSD@M15 | 950 | 923 | +0.013 | [-0.041, +0.066] | 0.6982 |

Target before stop: 50% of events vs 50% baseline (excess +0.007, 90% CI [-0.020, +0.034]).
FDR: p 0.6982, BH q 0.9498 over 253 tests (every formation ever tested, the untested at p = 1).
Detected on 1667 bars of 261868; 950 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 1569 trades, E -0.156R, 90% CI [-0.197, -0.116], PF 0.72, total -244.9R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@M15 | 1569 | -244.9 | 0.723 | 0 | ok |

_Run time 11 s._
