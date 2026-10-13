# disc_btcusd_h1_252699_down04 · REJECTED

A steady fall of 2.7 ATR over 12 bars, before a 2-ATR move down within 6 bars (BTCUSD H1) (continuation). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: BTCUSD × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.00 R, 90% CI top +0.05 < 0.1; as a trade -0.25R after costs on 2095

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 1634 | 1259 | +0.005 | [-0.044, +0.054] | 0.8690 |
| high | 633 | 505 | -0.059 | [-0.132, +0.015] | 0.1910 |
| low | 563 | 461 | +0.079 | [-0.007, +0.164] | 0.1320 |
| mid | 438 | 375 | +0.002 | [-0.093, +0.097] | 0.9718 |
| short | 1634 | 1259 | +0.005 | [-0.044, +0.054] | 0.8690 |
| 1st half | 817 | 640 | +0.006 | [-0.064, +0.076] | 0.8820 |
| 2nd half | 817 | 620 | +0.003 | [-0.065, +0.072] | 0.9331 |
| BTCUSD@H1 | 1634 | 1259 | +0.005 | [-0.044, +0.054] | 0.8690 |

Target before stop: 22% of events vs 18% baseline (excess +0.032, 90% CI [+0.015, +0.048]).
FDR: p 0.8690, BH q 1.0000 over 341 tests (every formation ever tested, the untested at p = 1).
Detected on 5027 bars of 59557; 1634 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 2095 trades, E -0.250R, 90% CI [-0.294, -0.206], PF 0.63, total -523.6R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| BTCUSD@H1 | 2095 | -523.6 | 0.626 | 67 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |

_Run time 8 s._
