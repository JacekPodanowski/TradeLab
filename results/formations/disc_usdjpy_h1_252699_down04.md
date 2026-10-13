# disc_usdjpy_h1_252699_down04 · REJECTED

A steady rise of 2.7 ATR over 12 bars, before a 2-ATR move down within 6 bars (USDJPY H1) (reversal). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: USDJPY × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.01 R, 90% CI top +0.06 < 0.1; as a trade -0.14R after costs on 2632

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 1862 | 1444 | +0.011 | [-0.033, +0.056] | 0.6722 |
| high | 579 | 495 | +0.051 | [-0.028, +0.129] | 0.2895 |
| low | 748 | 601 | -0.014 | [-0.085, +0.057] | 0.7509 |
| mid | 535 | 464 | +0.004 | [-0.079, +0.087] | 0.9365 |
| short | 1862 | 1444 | +0.011 | [-0.033, +0.056] | 0.6722 |
| 1st half | 931 | 722 | +0.029 | [-0.035, +0.092] | 0.4591 |
| 2nd half | 931 | 722 | -0.006 | [-0.068, +0.056] | 0.8750 |
| USDJPY@H1 | 1862 | 1444 | +0.011 | [-0.033, +0.056] | 0.6722 |

Target before stop: 17% of events vs 18% baseline (excess -0.012, 90% CI [-0.026, +0.003]).
FDR: p 0.6722, BH q 0.9820 over 329 tests (every formation ever tested, the untested at p = 1).
Detected on 5387 bars of 68978; 1862 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 2632 trades, E -0.138R, 90% CI [-0.176, -0.099], PF 0.77, total -362.2R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| USDJPY@H1 | 2632 | -362.2 | 0.767 | 3 | ok |

_Run time 5 s._
