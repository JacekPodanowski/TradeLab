# disc_usdjpy_h1_252699_down01 · REJECTED

A tight range (0.3 ATR high to low) over 12 bars, before a 2-ATR move down within 6 bars (USDJPY H1) (breakout). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: USDJPY × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.02 R, 90% CI top +0.01 < 0.1; as a trade -0.16R after costs on 4606

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 3674 | 2194 | -0.018 | [-0.051, +0.015] | 0.3661 |
| high | 987 | 705 | -0.025 | [-0.085, +0.035] | 0.5010 |
| low | 1622 | 1057 | -0.006 | [-0.057, +0.045] | 0.8368 |
| mid | 1065 | 818 | -0.029 | [-0.090, +0.031] | 0.4228 |
| short | 3674 | 2194 | -0.018 | [-0.051, +0.015] | 0.3661 |
| 1st half | 1837 | 1080 | -0.006 | [-0.051, +0.039] | 0.8325 |
| 2nd half | 1837 | 1114 | -0.030 | [-0.077, +0.017] | 0.2952 |
| USDJPY@H1 | 3674 | 2194 | -0.018 | [-0.051, +0.015] | 0.3661 |

Target before stop: 18% of events vs 18% baseline (excess -0.003, 90% CI [-0.014, +0.007]).
FDR: p 0.3661, BH q 0.7849 over 329 tests (every formation ever tested, the untested at p = 1).
Detected on 12837 bars of 68978; 3674 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 4606 trades, E -0.163R, 90% CI [-0.193, -0.134], PF 0.73, total -752.8R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| USDJPY@H1 | 4606 | -752.8 | 0.734 | 4 | ok |

_Run time 8 s._
