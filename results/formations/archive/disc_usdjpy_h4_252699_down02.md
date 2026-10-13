# disc_usdjpy_h4_252699_down02 · REJECTED

A steady fall of 1.5 ATR over 12 bars, before a 2-ATR move down within 6 bars (USDJPY H4) (continuation). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: USDJPY × H4. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.04 R, 90% CI top +0.10 < 0.1; as a trade -0.10R after costs on 1890

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 1144 | 1144 | +0.038 | [-0.021, +0.097] | 0.2936 |
| high | 348 | 348 | +0.055 | [-0.048, +0.157] | 0.3772 |
| low | 478 | 478 | +0.034 | [-0.061, +0.128] | 0.5570 |
| mid | 318 | 318 | +0.025 | [-0.089, +0.139] | 0.7148 |
| short | 1144 | 1144 | +0.038 | [-0.021, +0.097] | 0.2936 |
| 1st half | 572 | 572 | +0.067 | [-0.017, +0.152] | 0.1908 |
| 2nd half | 572 | 572 | +0.008 | [-0.075, +0.091] | 0.8701 |
| USDJPY@H4 | 1144 | 1144 | +0.038 | [-0.021, +0.097] | 0.2936 |

Target before stop: 21% of events vs 19% baseline (excess +0.015, 90% CI [-0.005, +0.034]).
FDR: p 0.2936, BH q 0.7730 over 373 tests (every formation ever tested, the untested at p = 1).
Detected on 5438 bars of 17259; 1144 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 1890 trades, E -0.101R, 90% CI [-0.146, -0.056], PF 0.83, total -190.5R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| USDJPY@H4 | 1890 | -190.5 | 0.829 | 3 | ok |

_Run time 5 s._
