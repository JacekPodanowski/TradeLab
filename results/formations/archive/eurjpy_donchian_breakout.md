# eurjpy_donchian_breakout · NEEDS_MORE_DATA

EURJPY H4 Donchian channel breakout (carry-cross trend) (breakout). Claim: with the detected side, 1.0 ATR within 20 bars.
Tracks: EURJPY × H4. Tested 2026-10-28, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** needs_more_data: inconclusive: excess +0.08 R, q 0.347; as a trade -0.02R after costs on 1381

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 500 | 500 | +0.082 | [+0.008, +0.155] | 0.0672 |
| high | 157 | 157 | -0.058 | [-0.190, +0.075] | 0.4748 |
| low | 203 | 203 | +0.130 | [+0.015, +0.244] | 0.0640 |
| mid | 140 | 140 | +0.169 | [+0.031, +0.308] | 0.0451 |
| long | 272 | 272 | +0.054 | [-0.046, +0.154] | 0.3694 |
| short | 228 | 228 | +0.115 | [+0.005, +0.224] | 0.0843 |
| 1st half | 250 | 250 | +0.143 | [+0.039, +0.247] | 0.0236 |
| 2nd half | 250 | 250 | +0.021 | [-0.084, +0.125] | 0.7441 |
| EURJPY@H4 | 500 | 500 | +0.082 | [+0.008, +0.155] | 0.0672 |

Target before stop: 54% of events vs 50% baseline (excess +0.041, 90% CI [+0.005, +0.078]).
FDR: p 0.0672, BH q 0.3467 over 616 tests (every formation ever tested, the untested at p = 1).
Detected on 1555 bars of 17259; 500 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 1381 trades, E -0.019R, 90% CI [-0.065, +0.027], PF 0.96, total -26.1R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| EURJPY@H4 | 1381 | -26.1 | 0.963 | 5 | ok |

_Run time 7 s._
