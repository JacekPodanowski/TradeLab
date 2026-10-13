# disc_gbpusd_h4_252699_down02 · REJECTED

A steady fall of 1.5 ATR over 12 bars, before a 2-ATR move down within 6 bars (GBPUSD H4) (continuation). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: GBPUSD × H4. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.01 R, 90% CI top +0.05 < 0.1; as a trade -0.05R after costs on 1765

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 1122 | 1122 | -0.006 | [-0.066, +0.053] | 0.8628 |
| high | 325 | 325 | -0.090 | [-0.196, +0.015] | 0.1599 |
| low | 456 | 456 | +0.052 | [-0.045, +0.148] | 0.3769 |
| mid | 341 | 341 | -0.003 | [-0.111, +0.104] | 0.9572 |
| short | 1122 | 1122 | -0.006 | [-0.066, +0.053] | 0.8628 |
| 1st half | 561 | 561 | +0.015 | [-0.069, +0.099] | 0.7691 |
| 2nd half | 561 | 561 | -0.027 | [-0.111, +0.057] | 0.5905 |
| GBPUSD@H4 | 1122 | 1122 | -0.006 | [-0.066, +0.053] | 0.8628 |

Target before stop: 19% of events vs 20% baseline (excess -0.003, 90% CI [-0.022, +0.016]).
FDR: p 0.8628, BH q - over 369 tests (every formation ever tested, the untested at p = 1).
Detected on 5188 bars of 17258; 1122 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 1765 trades, E -0.048R, 90% CI [-0.095, -0.001], PF 0.91, total -84.6R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| GBPUSD@H4 | 1765 | -84.6 | 0.914 | 3 | ok |

_Run time 6 s._
