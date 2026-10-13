# disc_xtiusd_h1_252699_up05 · REJECTED

A steady rise of 3.0 ATR over 12 bars, before a 2-ATR move up within 6 bars (XTIUSD H1) (continuation). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: XTIUSD × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.00 R, 90% CI top +0.06 < 0.1; as a trade -0.13R after costs on 1198

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 997 | 904 | -0.004 | [-0.068, +0.061] | 0.9253 |
| high | 302 | 274 | +0.050 | [-0.067, +0.166] | 0.4825 |
| low | 414 | 383 | -0.038 | [-0.141, +0.065] | 0.5448 |
| mid | 281 | 269 | -0.011 | [-0.129, +0.108] | 0.8809 |
| long | 997 | 904 | -0.004 | [-0.068, +0.061] | 0.9253 |
| 1st half | 498 | 448 | +0.044 | [-0.047, +0.135] | 0.4212 |
| 2nd half | 499 | 456 | -0.052 | [-0.144, +0.040] | 0.3550 |
| XTIUSD@H1 | 997 | 904 | -0.004 | [-0.068, +0.061] | 0.9253 |

Target before stop: 22% of events vs 22% baseline (excess +0.000, 90% CI [-0.021, +0.021]).
FDR: p 0.9253, BH q 1.0000 over 353 tests (every formation ever tested, the untested at p = 1).
Detected on 2308 bars of 51190; 997 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 1198 trades, E -0.130R, 90% CI [-0.185, -0.075], PF 0.78, total -155.6R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XTIUSD@H1 | 1198 | -155.6 | 0.779 | 0 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |

_Run time 4 s._
