# disc_btcusd_h4_252699_down02 · REJECTED

A steady rise of 1.9 ATR over 12 bars, before a 2-ATR move down within 6 bars (BTCUSD H4) (reversal). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: BTCUSD × H4. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.05 R, 90% CI top +0.02 < 0.1; as a trade -0.21R after costs on 1569

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 1028 | 1028 | -0.048 | [-0.113, +0.017] | 0.2215 |
| high | 367 | 367 | +0.016 | [-0.094, +0.127] | 0.8072 |
| low | 406 | 406 | -0.072 | [-0.175, +0.031] | 0.2471 |
| mid | 255 | 255 | -0.102 | [-0.231, +0.026] | 0.1891 |
| short | 1028 | 1028 | -0.048 | [-0.113, +0.017] | 0.2215 |
| 1st half | 514 | 514 | -0.164 | [-0.260, -0.069] | 0.0047 |
| 2nd half | 514 | 514 | +0.068 | [-0.019, +0.155] | 0.1986 |
| BTCUSD@H4 | 1028 | 1028 | -0.048 | [-0.113, +0.017] | 0.2215 |

Target before stop: 18% of events vs 19% baseline (excess -0.015, 90% CI [-0.034, +0.004]).
FDR: p 0.2215, BH q 0.6390 over 377 tests (every formation ever tested, the untested at p = 1).
Detected on 4360 bars of 15282; 1028 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 1569 trades, E -0.213R, 90% CI [-0.268, -0.159], PF 0.67, total -334.9R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| BTCUSD@H4 | 1569 | -334.9 | 0.674 | 1 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |

_Run time 6 s._
