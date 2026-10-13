# disc_xtiusd_h1_252699_down02 · REJECTED

A tight range (1.2 ATR high to low) over 12 bars, before a 2-ATR move down within 6 bars (XTIUSD H1) (breakout). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: XTIUSD × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.04 R, 90% CI top +0.08 < 0.1; as a trade -0.14R after costs on 3456

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 2439 | 1705 | +0.037 | [-0.003, +0.077] | 0.1314 |
| high | 721 | 552 | +0.027 | [-0.047, +0.101] | 0.5470 |
| low | 1080 | 785 | +0.049 | [-0.013, +0.111] | 0.1921 |
| mid | 638 | 526 | +0.027 | [-0.051, +0.105] | 0.5655 |
| short | 2439 | 1705 | +0.037 | [-0.003, +0.077] | 0.1314 |
| 1st half | 1219 | 838 | +0.027 | [-0.029, +0.084] | 0.4215 |
| 2nd half | 1220 | 867 | +0.046 | [-0.011, +0.104] | 0.1866 |
| XTIUSD@H1 | 2439 | 1705 | +0.037 | [-0.003, +0.077] | 0.1314 |

Target before stop: 22% of events vs 21% baseline (excess +0.009, 90% CI [-0.004, +0.022]).
FDR: p 0.1314, BH q 0.4920 over 353 tests (every formation ever tested, the untested at p = 1).
Detected on 7625 bars of 51190; 2439 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 3456 trades, E -0.145R, 90% CI [-0.177, -0.112], PF 0.77, total -499.7R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XTIUSD@H1 | 3456 | -499.7 | 0.769 | 3 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |

_Run time 6 s._
