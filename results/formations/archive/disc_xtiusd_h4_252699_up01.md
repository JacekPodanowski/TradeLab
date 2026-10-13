# disc_xtiusd_h4_252699_up01 · REJECTED

A steady fall of 1.5 ATR over 12 bars, before a 2-ATR move up within 6 bars (XTIUSD H4) (reversal). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: XTIUSD × H4. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.00 R, 90% CI top +0.07 < 0.1; as a trade -0.06R after costs on 1487

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 822 | 822 | -0.004 | [-0.077, +0.069] | 0.9285 |
| high | 281 | 281 | +0.016 | [-0.105, +0.137] | 0.8241 |
| low | 333 | 333 | -0.006 | [-0.125, +0.113] | 0.9353 |
| mid | 208 | 208 | -0.028 | [-0.169, +0.112] | 0.7394 |
| long | 822 | 822 | -0.004 | [-0.077, +0.069] | 0.9285 |
| 1st half | 411 | 411 | +0.004 | [-0.099, +0.106] | 0.9506 |
| 2nd half | 411 | 411 | -0.012 | [-0.115, +0.091] | 0.8511 |
| XTIUSD@H4 | 822 | 822 | -0.004 | [-0.077, +0.069] | 0.9285 |

Target before stop: 22% of events vs 20% baseline (excess +0.014, 90% CI [-0.010, +0.037]).
FDR: p 0.9285, BH q 1.0000 over 382 tests (every formation ever tested, the untested at p = 1).
Detected on 3472 bars of 13430; 822 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 1487 trades, E -0.062R, 90% CI [-0.114, -0.010], PF 0.89, total -92.1R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XTIUSD@H4 | 1487 | -92.1 | 0.892 | 3 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |

_Run time 4 s._
