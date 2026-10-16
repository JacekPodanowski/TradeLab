# sge_pm_auction_unwind · REJECTED

Gold gives back the Shanghai afternoon benchmark auction's buying (flow). Claim: with the detected side, 0.5 ATR within 30m.
Tracks: XAUUSD × M5. Tested 2026-10-16, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: moves the other way: excess -0.04 R (q 0.039); the inverse sge_pm_auction_unwind_inverse: rejected

**Claim warning:** random bars reach the 0.5-ATR target first 66% of the time (> 60%): a wider target makes it a real claim.

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 0.5 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 2580 | 2580 | -0.044 | [-0.067, -0.020] | 0.0021 |
| high | 794 | 794 | +0.002 | [-0.039, +0.043] | 0.9331 |
| low | 1051 | 1051 | -0.063 | [-0.100, -0.026] | 0.0051 |
| mid | 735 | 735 | -0.065 | [-0.110, -0.021] | 0.0152 |
| short | 2580 | 2580 | -0.044 | [-0.067, -0.020] | 0.0021 |
| 1st half | 1290 | 1290 | -0.044 | [-0.077, -0.011] | 0.0294 |
| 2nd half | 1290 | 1290 | -0.043 | [-0.077, -0.010] | 0.0305 |
| XAUUSD@M5 | 2580 | 2580 | -0.044 | [-0.067, -0.020] | 0.0021 |

Target before stop: 63% of events vs 66% baseline (excess -0.030, 90% CI [-0.046, -0.015]).
FDR: p 0.0021, BH q 0.0391 over 578 tests (every formation ever tested, the untested at p = 1).
Detected on 2580 bars of 785400; 2580 events after the no-overlap rule.

## Mini-backtest

Not run for this claim: the market moves the other way. The inverse was tested as a trade: [sge_pm_auction_unwind_inverse](sge_pm_auction_unwind_inverse.md) (rejected).

_Run time 14 s._
