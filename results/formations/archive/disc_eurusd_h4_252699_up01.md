# disc_eurusd_h4_252699_up01 · REJECTED

A steady fall of 1.7 ATR over 12 bars, before a 2-ATR move up within 6 bars (EURUSD H4) (reversal). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: EURUSD × H4. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.02 R, 90% CI top +0.04 < 0.1; as a trade -0.08R after costs on 1779

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 1015 | 1015 | -0.023 | [-0.086, +0.039] | 0.5355 |
| high | 281 | 281 | +0.007 | [-0.106, +0.121] | 0.9146 |
| low | 426 | 426 | -0.037 | [-0.136, +0.061] | 0.5306 |
| mid | 308 | 308 | -0.032 | [-0.148, +0.083] | 0.6445 |
| long | 1015 | 1015 | -0.023 | [-0.086, +0.039] | 0.5355 |
| 1st half | 507 | 507 | -0.009 | [-0.099, +0.080] | 0.8617 |
| 2nd half | 508 | 508 | -0.037 | [-0.125, +0.050] | 0.4785 |
| EURUSD@H4 | 1015 | 1015 | -0.023 | [-0.086, +0.039] | 0.5355 |

Target before stop: 19% of events vs 20% baseline (excess -0.014, 90% CI [-0.034, +0.006]).
FDR: p 0.5355, BH q - over 365 tests (every formation ever tested, the untested at p = 1).
Detected on 4418 bars of 17259; 1015 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 1779 trades, E -0.078R, 90% CI [-0.126, -0.030], PF 0.87, total -139.4R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| EURUSD@H4 | 1779 | -139.4 | 0.865 | 2 | ok |

_Run time 6 s._
