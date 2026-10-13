# disc_usdjpy_h4_252699_up02 · REJECTED

A steady fall of 1.8 ATR over 12 bars, before a 2-ATR move up within 6 bars (USDJPY H4) (reversal). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: USDJPY × H4. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.03 R, 90% CI top +0.03 < 0.1; as a trade -0.05R after costs on 1551

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 882 | 882 | -0.032 | [-0.099, +0.035] | 0.4263 |
| high | 270 | 270 | -0.063 | [-0.175, +0.050] | 0.3587 |
| low | 364 | 364 | +0.050 | [-0.060, +0.160] | 0.4531 |
| mid | 248 | 248 | -0.120 | [-0.245, +0.005] | 0.1136 |
| long | 882 | 882 | -0.032 | [-0.099, +0.035] | 0.4263 |
| 1st half | 441 | 441 | -0.034 | [-0.130, +0.061] | 0.5535 |
| 2nd half | 441 | 441 | -0.030 | [-0.124, +0.064] | 0.5953 |
| USDJPY@H4 | 882 | 882 | -0.032 | [-0.099, +0.035] | 0.4263 |

Target before stop: 19% of events vs 18% baseline (excess +0.005, 90% CI [-0.016, +0.027]).
FDR: p 0.4263, BH q 0.8550 over 373 tests (every formation ever tested, the untested at p = 1).
Detected on 3700 bars of 17259; 882 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 1551 trades, E -0.051R, 90% CI [-0.103, +0.001], PF 0.91, total -78.9R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| USDJPY@H4 | 1551 | -78.9 | 0.91 | 1 | ok |

_Run time 5 s._
