# disc_usdjpy_h4_252699_down01 · REJECTED

A steady rise of 2.0 ATR over 12 bars, before a 2-ATR move down within 6 bars (USDJPY H4) (reversal). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: USDJPY × H4. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.05 R, 90% CI top +0.01 < 0.1; as a trade -0.16R after costs on 1731

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 994 | 994 | -0.051 | [-0.111, +0.010] | 0.1681 |
| high | 247 | 247 | -0.076 | [-0.188, +0.036] | 0.2645 |
| low | 458 | 458 | -0.081 | [-0.172, +0.011] | 0.1456 |
| mid | 289 | 289 | +0.018 | [-0.098, +0.134] | 0.7984 |
| short | 994 | 994 | -0.051 | [-0.111, +0.010] | 0.1681 |
| 1st half | 497 | 497 | -0.014 | [-0.101, +0.074] | 0.7987 |
| 2nd half | 497 | 497 | -0.088 | [-0.172, -0.004] | 0.0851 |
| USDJPY@H4 | 994 | 994 | -0.051 | [-0.111, +0.010] | 0.1681 |

Target before stop: 17% of events vs 19% baseline (excess -0.026, 90% CI [-0.045, -0.007]).
FDR: p 0.1681, BH q 0.5625 over 373 tests (every formation ever tested, the untested at p = 1).
Detected on 4471 bars of 17259; 994 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 1731 trades, E -0.157R, 90% CI [-0.204, -0.111], PF 0.74, total -272.0R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| USDJPY@H4 | 1731 | -272.0 | 0.738 | 4 | ok |

_Run time 5 s._
