# sge_am_auction_unwind · REJECTED

Gold gives back the Shanghai morning benchmark auction's buying (flow). Claim: with the detected side, 0.5 ATR within 30m.
Tracks: XAUUSD × M5. Tested 2026-10-16, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: moves the other way: excess -0.06 R (q 0.002); the inverse sge_am_auction_unwind_inverse: rejected

**Claim warning:** random bars reach the 0.5-ATR target first 63% of the time (> 60%): a wider target makes it a real claim.

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 0.5 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 2579 | 2579 | -0.059 | [-0.082, -0.036] | 0.0000 |
| high | 958 | 958 | -0.070 | [-0.107, -0.032] | 0.0026 |
| low | 848 | 848 | -0.061 | [-0.101, -0.020] | 0.0141 |
| mid | 773 | 773 | -0.044 | [-0.086, -0.002] | 0.0863 |
| short | 2579 | 2579 | -0.059 | [-0.082, -0.036] | 0.0000 |
| 1st half | 1289 | 1289 | -0.066 | [-0.099, -0.034] | 0.0008 |
| 2nd half | 1290 | 1290 | -0.052 | [-0.085, -0.019] | 0.0095 |
| XAUUSD@M5 | 2579 | 2579 | -0.059 | [-0.082, -0.036] | 0.0000 |

Target before stop: 59% of events vs 63% baseline (excess -0.040, 90% CI [-0.056, -0.024]).
FDR: p 0.0000, BH q 0.0016 over 578 tests (every formation ever tested, the untested at p = 1).
Detected on 2579 bars of 785400; 2579 events after the no-overlap rule.

## Mini-backtest

Not run for this claim: the market moves the other way. The inverse was tested as a trade: [sge_am_auction_unwind_inverse](sge_am_auction_unwind_inverse.md) (rejected).

_Run time 16 s._
