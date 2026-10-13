# disc_usdjpy_h1_252699_down02 · REJECTED

A tight range (1.4 ATR high to low) over 12 bars, before a 2-ATR move down within 6 bars (USDJPY H1) (breakout). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: USDJPY × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.03 R, 90% CI top +0.01 < 0.1; as a trade -0.16R after costs on 4201

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 3144 | 1992 | -0.025 | [-0.060, +0.009] | 0.2234 |
| high | 867 | 644 | -0.005 | [-0.068, +0.058] | 0.8976 |
| low | 1348 | 938 | -0.031 | [-0.086, +0.024] | 0.3573 |
| mid | 929 | 734 | -0.037 | [-0.098, +0.024] | 0.3217 |
| short | 3144 | 1992 | -0.025 | [-0.060, +0.009] | 0.2234 |
| 1st half | 1572 | 1010 | -0.048 | [-0.096, +0.000] | 0.1002 |
| 2nd half | 1572 | 983 | -0.003 | [-0.052, +0.046] | 0.9215 |
| USDJPY@H1 | 3144 | 1992 | -0.025 | [-0.060, +0.009] | 0.2234 |

Target before stop: 17% of events vs 18% baseline (excess -0.012, 90% CI [-0.023, -0.001]).
FDR: p 0.2234, BH q 0.6178 over 329 tests (every formation ever tested, the untested at p = 1).
Detected on 10473 bars of 68978; 3144 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 4201 trades, E -0.164R, 90% CI [-0.194, -0.134], PF 0.73, total -688.7R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| USDJPY@H1 | 4201 | -688.7 | 0.731 | 7 | ok |

_Run time 8 s._
