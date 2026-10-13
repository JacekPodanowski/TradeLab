# disc_usdcad_h4_252699_up01 · REJECTED

A steady rise of 1.4 ATR over 12 bars, before a 2-ATR move up within 6 bars (USDCAD H4) (continuation). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: USDCAD × H4. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.02 R, 90% CI top +0.07 < 0.1; as a trade -0.05R after costs on 1870

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 1147 | 1147 | +0.015 | [-0.044, +0.074] | 0.6746 |
| high | 322 | 322 | +0.018 | [-0.091, +0.128] | 0.7852 |
| low | 500 | 500 | +0.033 | [-0.059, +0.124] | 0.5576 |
| mid | 325 | 325 | -0.015 | [-0.124, +0.094] | 0.8210 |
| long | 1147 | 1147 | +0.015 | [-0.044, +0.074] | 0.6746 |
| 1st half | 573 | 573 | -0.008 | [-0.092, +0.075] | 0.8704 |
| 2nd half | 574 | 574 | +0.038 | [-0.045, +0.122] | 0.4496 |
| USDCAD@H4 | 1147 | 1147 | +0.015 | [-0.044, +0.074] | 0.6746 |

Target before stop: 21% of events vs 20% baseline (excess +0.005, 90% CI [-0.014, +0.025]).
FDR: p 0.6746, BH q 0.9897 over 469 tests (every formation ever tested, the untested at p = 1).
Detected on 5525 bars of 17258; 1147 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 1870 trades, E -0.046R, 90% CI [-0.092, -0.000], PF 0.92, total -85.9R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| USDCAD@H4 | 1870 | -85.9 | 0.92 | 7 | ok |

_Run time 6 s._
