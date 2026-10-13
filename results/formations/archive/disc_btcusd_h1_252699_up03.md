# disc_btcusd_h1_252699_up03 · REJECTED

A steady fall of 1.8 ATR over 12 bars, before a 2-ATR move up within 6 bars (BTCUSD H1) (reversal). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: BTCUSD × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.01 R, 90% CI top +0.03 < 0.1; as a trade -0.22R after costs on 3280

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 2314 | 1614 | -0.007 | [-0.046, +0.033] | 0.7794 |
| high | 838 | 609 | -0.013 | [-0.077, +0.051] | 0.7374 |
| low | 885 | 664 | -0.028 | [-0.094, +0.037] | 0.4771 |
| mid | 591 | 470 | +0.034 | [-0.043, +0.112] | 0.4638 |
| long | 2314 | 1614 | -0.007 | [-0.046, +0.033] | 0.7794 |
| 1st half | 1157 | 816 | -0.003 | [-0.057, +0.052] | 0.9389 |
| 2nd half | 1157 | 798 | -0.011 | [-0.068, +0.046] | 0.7535 |
| BTCUSD@H1 | 2314 | 1614 | -0.007 | [-0.046, +0.033] | 0.7794 |

Target before stop: 14% of events vs 16% baseline (excess -0.021, 90% CI [-0.033, -0.009]).
FDR: p 0.7794, BH q - over 341 tests (every formation ever tested, the untested at p = 1).
Detected on 7265 bars of 59557; 2314 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 3280 trades, E -0.224R, 90% CI [-0.254, -0.193], PF 0.62, total -733.3R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| BTCUSD@H1 | 3280 | -733.3 | 0.615 | 9 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |

_Run time 6 s._
