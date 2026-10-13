# disc_audusd_h1_252699_down03 · REJECTED

A tight range (1.1 ATR high to low) over 12 bars, before a 2-ATR move down within 6 bars (AUDUSD H1) (breakout). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: AUDUSD × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.01 R, 90% CI top +0.03 < 0.1; as a trade -0.10R after costs on 3486

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 2771 | 1888 | -0.006 | [-0.044, +0.032] | 0.8067 |
| high | 709 | 562 | -0.044 | [-0.115, +0.027] | 0.3088 |
| low | 1262 | 929 | +0.021 | [-0.037, +0.078] | 0.5495 |
| mid | 800 | 684 | -0.013 | [-0.084, +0.057] | 0.7552 |
| short | 2771 | 1888 | -0.006 | [-0.044, +0.032] | 0.8067 |
| 1st half | 1385 | 945 | -0.001 | [-0.055, +0.053] | 0.9800 |
| 2nd half | 1386 | 943 | -0.010 | [-0.064, +0.043] | 0.7470 |
| AUDUSD@H1 | 2771 | 1888 | -0.006 | [-0.044, +0.032] | 0.8067 |

Target before stop: 19% of events vs 19% baseline (excess +0.002, 90% CI [-0.010, +0.015]).
FDR: p 0.8067, BH q 1.0000 over 448 tests (every formation ever tested, the untested at p = 1).
Detected on 8218 bars of 68978; 2771 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 3486 trades, E -0.101R, 90% CI [-0.135, -0.067], PF 0.83, total -352.6R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| AUDUSD@H1 | 3486 | -352.6 | 0.831 | 7 | ok |

_Run time 7 s._
