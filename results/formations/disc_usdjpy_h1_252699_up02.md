# disc_usdjpy_h1_252699_up02 · REJECTED

A tight range (0.9 ATR high to low) over 12 bars, before a 2-ATR move up within 6 bars (USDJPY H1) (breakout). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: USDJPY × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.02 R, 90% CI top +0.06 < 0.1; as a trade -0.07R after costs on 4503

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 3632 | 2184 | +0.025 | [-0.008, +0.057] | 0.2077 |
| high | 980 | 705 | +0.019 | [-0.042, +0.079] | 0.6162 |
| low | 1607 | 1057 | -0.004 | [-0.053, +0.044] | 0.8800 |
| mid | 1045 | 808 | +0.075 | [+0.013, +0.137] | 0.0462 |
| long | 3632 | 2184 | +0.025 | [-0.008, +0.057] | 0.2077 |
| 1st half | 1816 | 1083 | +0.018 | [-0.028, +0.065] | 0.5175 |
| 2nd half | 1816 | 1101 | +0.031 | [-0.013, +0.075] | 0.2511 |
| USDJPY@H1 | 3632 | 2184 | +0.025 | [-0.008, +0.057] | 0.2077 |

Target before stop: 19% of events vs 18% baseline (excess +0.005, 90% CI [-0.006, +0.015]).
FDR: p 0.2077, BH q 0.5925 over 329 tests (every formation ever tested, the untested at p = 1).
Detected on 12842 bars of 68978; 3632 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 4503 trades, E -0.073R, 90% CI [-0.103, -0.043], PF 0.87, total -329.3R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| USDJPY@H1 | 4503 | -329.3 | 0.871 | 18 | ok |

_Run time 6 s._
