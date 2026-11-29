# gold_silver_lead_lag · REJECTED

Gold leads silver (short-horizon cross-metal spillover) (flow). Claim: with the detected side, 1.0 ATR within 6 bars.
Tracks: XAGUSD × M1, M5, M15. Tested 2026-11-11, period 2016-05 .. 2026-05 (the 6-month holdout untouched).

**Verdict:** rejected: moves the other way: excess -0.01 R (q 0.016); the inverse gold_silver_lead_lag_inverse: rejected

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 72262 | 2583 | -0.012 | [-0.018, -0.006] | 0.0008 |
| high | 45162 | 2238 | -0.014 | [-0.022, -0.007] | 0.0015 |
| low | 10517 | 1714 | -0.018 | [-0.034, -0.002] | 0.0651 |
| mid | 16583 | 2252 | -0.002 | [-0.015, +0.010] | 0.7578 |
| long | 36268 | 2551 | -0.001 | [-0.010, +0.008] | 0.8649 |
| short | 35994 | 2548 | -0.023 | [-0.033, -0.014] | 0.0000 |
| 1st half | 36131 | 1521 | -0.012 | [-0.021, -0.003] | 0.0215 |
| 2nd half | 36131 | 1063 | -0.012 | [-0.020, -0.004] | 0.0145 |
| XAGUSD@M1 | 22875 | 2242 | -0.012 | [-0.023, -0.002] | 0.0578 |
| XAGUSD@M15 | 22038 | 2576 | -0.023 | [-0.032, -0.013] | 0.0001 |
| XAGUSD@M5 | 27349 | 2543 | -0.003 | [-0.012, +0.006] | 0.5402 |

Target before stop: 44% of events vs 43% baseline (excess +0.005, 90% CI [+0.002, +0.008]).
FDR: p 0.0008, BH q 0.0157 over 682 tests (every formation ever tested, the untested at p = 1).
Detected on 116527 bars of 4780144; 72262 events after the no-overlap rule.

## Mini-backtest

Not run for this claim: the market moves the other way. The inverse was tested as a trade: [gold_silver_lead_lag_inverse](gold_silver_lead_lag_inverse.md) (rejected).

_Run time 210 s._
