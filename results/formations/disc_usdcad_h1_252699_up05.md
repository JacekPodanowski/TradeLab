# disc_usdcad_h1_252699_up05 · REJECTED

A steady rise of 2.0 ATR over 12 bars, before a 2-ATR move up within 6 bars (USDCAD H1) (continuation). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: USDCAD × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.04 R, 90% CI top -0.00 < 0.1; as a trade -0.17R after costs on 3070

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 2479 | 1751 | -0.044 | [-0.083, -0.004] | 0.0708 |
| high | 670 | 535 | +0.026 | [-0.047, +0.100] | 0.5516 |
| low | 1059 | 823 | -0.053 | [-0.115, +0.009] | 0.1616 |
| mid | 750 | 628 | -0.093 | [-0.164, -0.022] | 0.0312 |
| long | 2479 | 1751 | -0.044 | [-0.083, -0.004] | 0.0708 |
| 1st half | 1239 | 884 | -0.025 | [-0.080, +0.031] | 0.4612 |
| 2nd half | 1240 | 867 | -0.062 | [-0.120, -0.005] | 0.0722 |
| USDCAD@H1 | 2479 | 1751 | -0.044 | [-0.083, -0.004] | 0.0708 |

Target before stop: 19% of events vs 19% baseline (excess -0.001, 90% CI [-0.013, +0.012]).
FDR: p 0.0708, BH q 0.3819 over 465 tests (every formation ever tested, the untested at p = 1).
Detected on 7790 bars of 68977; 2479 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 3070 trades, E -0.171R, 90% CI [-0.205, -0.136], PF 0.73, total -523.8R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| USDCAD@H1 | 3070 | -523.8 | 0.727 | 8 | ok |

_Run time 6 s._
