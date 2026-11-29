# level_age_breakout_continuation · REJECTED

Old-level breakout continuation (72-bar extreme older than 24 bars) (continuation). Claim: with the detected side, 1.0 ATR within 24 bars.
Tracks: XAUUSD, EURUSD, GBPUSD, AUDUSD, USDJPY × H1. Tested 2026-11-13, period 2016-05 .. 2026-05 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.04 R, 90% CI top +0.08 < 0.1; as a trade -0.06R after costs on 2067

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 2067 | 1351 | +0.040 | [+0.001, +0.078] | 0.0894 |
| high | 805 | 603 | +0.003 | [-0.056, +0.063] | 0.9251 |
| low | 609 | 487 | +0.104 | [+0.035, +0.173] | 0.0134 |
| mid | 653 | 543 | +0.024 | [-0.041, +0.090] | 0.5442 |
| long | 1069 | 820 | +0.055 | [+0.002, +0.108] | 0.0883 |
| short | 998 | 785 | +0.023 | [-0.031, +0.077] | 0.4771 |
| 1st half | 1032 | 696 | +0.065 | [+0.011, +0.119] | 0.0473 |
| 2nd half | 1035 | 655 | +0.014 | [-0.040, +0.069] | 0.6699 |
| AUDUSD@H1 | 441 | 434 | +0.026 | [-0.052, +0.105] | 0.5823 |
| EURUSD@H1 | 402 | 396 | -0.007 | [-0.090, +0.076] | 0.8940 |
| GBPUSD@H1 | 433 | 431 | +0.039 | [-0.041, +0.118] | 0.4216 |
| USDJPY@H1 | 396 | 395 | +0.080 | [-0.003, +0.162] | 0.1120 |
| XAUUSD@H1 | 395 | 391 | +0.062 | [-0.020, +0.145] | 0.2143 |

Target before stop: 52% of events vs 50% baseline (excess +0.019, 90% CI [-0.001, +0.038]).
FDR: p 0.0894, BH q 0.3966 over 686 tests (every formation ever tested, the untested at p = 1).
Detected on 2067 bars of 341407; 2067 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 2067 trades, E -0.056R, 90% CI [-0.094, -0.018], PF 0.89, total -116.0R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@H1 | 396 | -13.0 | 0.935 | 0 | ok |
| EURUSD@H1 | 401 | -37.0 | 0.83 | 1 | ok |
| GBPUSD@H1 | 432 | -26.1 | 0.885 | 2 | ok |
| AUDUSD@H1 | 442 | -26.8 | 0.886 | 0 | ok |
| USDJPY@H1 | 396 | -13.1 | 0.935 | 1 | ok |

_Run time 53 s._
