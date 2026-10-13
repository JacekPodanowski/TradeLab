# disc_usdjpy_h1_252699_up05 · REJECTED

A steady fall of 3.1 ATR over 12 bars, before a 2-ATR move up within 6 bars (USDJPY H1) (reversal). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: USDJPY × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.01 R, 90% CI top +0.06 < 0.1; as a trade -0.11R after costs on 1887

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 1293 | 1067 | +0.008 | [-0.046, +0.062] | 0.8143 |
| high | 462 | 387 | +0.007 | [-0.084, +0.098] | 0.8941 |
| low | 428 | 380 | +0.030 | [-0.066, +0.126] | 0.6058 |
| mid | 403 | 370 | -0.016 | [-0.113, +0.082] | 0.7916 |
| long | 1293 | 1067 | +0.008 | [-0.046, +0.062] | 0.8143 |
| 1st half | 646 | 530 | +0.007 | [-0.068, +0.082] | 0.8730 |
| 2nd half | 647 | 537 | +0.008 | [-0.070, +0.086] | 0.8636 |
| USDJPY@H1 | 1293 | 1067 | +0.008 | [-0.046, +0.062] | 0.8143 |

Target before stop: 18% of events vs 18% baseline (excess +0.003, 90% CI [-0.014, +0.020]).
FDR: p 0.8143, BH q 1.0000 over 329 tests (every formation ever tested, the untested at p = 1).
Detected on 3377 bars of 68978; 1293 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 1887 trades, E -0.114R, 90% CI [-0.159, -0.069], PF 0.81, total -214.9R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| USDJPY@H1 | 1887 | -214.9 | 0.807 | 0 | ok |

_Run time 6 s._
