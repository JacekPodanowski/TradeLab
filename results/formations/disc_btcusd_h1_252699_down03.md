# disc_btcusd_h1_252699_down03 · REJECTED

A steady rise of 1.9 ATR over 12 bars, before a 2-ATR move down within 6 bars (BTCUSD H1) (reversal). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: BTCUSD × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.00 R, 90% CI top +0.04 < 0.1; as a trade -0.28R after costs on 3931

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 2646 | 1716 | +0.004 | [-0.035, +0.042] | 0.8811 |
| high | 966 | 668 | +0.053 | [-0.013, +0.119] | 0.1841 |
| low | 947 | 668 | +0.007 | [-0.059, +0.073] | 0.8658 |
| mid | 733 | 554 | -0.066 | [-0.135, +0.003] | 0.1176 |
| short | 2646 | 1716 | +0.004 | [-0.035, +0.042] | 0.8811 |
| 1st half | 1323 | 852 | +0.020 | [-0.036, +0.077] | 0.5550 |
| 2nd half | 1323 | 864 | -0.013 | [-0.067, +0.040] | 0.6837 |
| BTCUSD@H1 | 2646 | 1716 | +0.004 | [-0.035, +0.042] | 0.8811 |

Target before stop: 17% of events vs 18% baseline (excess -0.019, 90% CI [-0.031, -0.007]).
FDR: p 0.8811, BH q 1.0000 over 341 tests (every formation ever tested, the untested at p = 1).
Detected on 9113 bars of 59557; 2646 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 3931 trades, E -0.285R, 90% CI [-0.319, -0.251], PF 0.57, total -1119.7R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| BTCUSD@H1 | 3931 | -1119.7 | 0.573 | 254 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |

_Run time 9 s._
