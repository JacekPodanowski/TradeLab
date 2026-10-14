# daily_abnormal_return_continuation · REJECTED

Oil continues the day after an abnormal open-to-close move (continuation). Claim: with the detected side, 1.0 ATR within 6 bars.
Tracks: XTIUSD × H1. Tested 2026-10-14, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.05 R, 90% CI top -0.01 < 0.1; as a trade -0.22R after costs on 808

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 803 | 803 | -0.051 | [-0.093, -0.009] | 0.0473 |
| high | 291 | 291 | +0.010 | [-0.063, +0.083] | 0.8154 |
| low | 306 | 306 | -0.115 | [-0.181, -0.049] | 0.0046 |
| mid | 206 | 206 | -0.041 | [-0.122, +0.039] | 0.3946 |
| long | 433 | 433 | -0.030 | [-0.088, +0.028] | 0.3895 |
| short | 370 | 370 | -0.075 | [-0.136, -0.013] | 0.0454 |
| 1st half | 401 | 401 | -0.014 | [-0.076, +0.048] | 0.7119 |
| 2nd half | 402 | 402 | -0.087 | [-0.143, -0.031] | 0.0110 |
| XTIUSD@H1 | 803 | 803 | -0.051 | [-0.093, -0.009] | 0.0473 |

Target before stop: 19% of events vs 25% baseline (excess -0.065, 90% CI [-0.088, -0.042]).
FDR: p 0.0473, BH q 0.3244 over 535 tests (every formation ever tested, the untested at p = 1).
Detected on 803 bars of 51190; 803 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 808 trades, E -0.216R, 90% CI [-0.256, -0.176], PF 0.48, total -174.2R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XTIUSD@H1 | 808 | -174.2 | 0.478 | 4 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |

_Run time 5 s._
