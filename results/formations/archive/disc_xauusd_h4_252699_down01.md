# disc_xauusd_h4_252699_down01 · REJECTED

A tight range (1.1 ATR high to low) over 12 bars, before a 2-ATR move down within 6 bars (XAUUSD H4) (breakout). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: XAUUSD × H4. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.01 R, 90% CI top +0.07 < 0.1; as a trade -0.09R after costs on 1973

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 1199 | 1199 | +0.015 | [-0.043, +0.072] | 0.6728 |
| high | 360 | 360 | +0.007 | [-0.091, +0.105] | 0.9062 |
| low | 514 | 514 | -0.047 | [-0.137, +0.044] | 0.3953 |
| mid | 325 | 325 | +0.120 | [+0.008, +0.233] | 0.0790 |
| short | 1199 | 1199 | +0.015 | [-0.043, +0.072] | 0.6728 |
| 1st half | 599 | 599 | +0.055 | [-0.027, +0.137] | 0.2723 |
| 2nd half | 600 | 600 | -0.025 | [-0.105, +0.055] | 0.6004 |
| XAUUSD@H4 | 1199 | 1199 | +0.015 | [-0.043, +0.072] | 0.6728 |

Target before stop: 20% of events vs 19% baseline (excess +0.009, 90% CI [-0.010, +0.028]).
FDR: p 0.6728, BH q 0.9818 over 361 tests (every formation ever tested, the untested at p = 1).
Detected on 5860 bars of 17140; 1199 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 1973 trades, E -0.085R, 90% CI [-0.128, -0.042], PF 0.85, total -168.1R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@H4 | 1973 | -168.1 | 0.851 | 1 | ok |

_Run time 6 s._
