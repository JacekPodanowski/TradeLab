# xtiusd_eia_day_last_half_hour · REJECTED

XTIUSD on EIA Wednesdays, the 10:30-11:00 move continues into the afternoon (timing). Claim: with the detected side, 0.3 ATR within 3h.
Tracks: XTIUSD × M30. Tested 2026-10-06, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: moves the other way: excess -0.23 R (q 0.000); the inverse xtiusd_eia_day_last_half_hour_inverse: rejected

**Claim warning:** random bars reach the 0.3-ATR target first 63% of the time (> 60%): a wider target makes it a real claim.

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 0.3 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 299 | 299 | -0.227 | [-0.289, -0.165] | 0.0000 |
| high | 93 | 93 | -0.158 | [-0.270, -0.045] | 0.0220 |
| low | 114 | 114 | -0.254 | [-0.354, -0.154] | 0.0001 |
| mid | 92 | 92 | -0.264 | [-0.376, -0.152] | 0.0002 |
| long | 143 | 143 | -0.155 | [-0.245, -0.065] | 0.0050 |
| short | 156 | 156 | -0.293 | [-0.378, -0.208] | 0.0000 |
| 1st half | 149 | 149 | -0.255 | [-0.343, -0.168] | 0.0000 |
| 2nd half | 150 | 150 | -0.198 | [-0.286, -0.111] | 0.0003 |
| XTIUSD@M30 | 299 | 299 | -0.227 | [-0.289, -0.165] | 0.0000 |

Target before stop: 46% of events vs 63% baseline (excess -0.175, 90% CI [-0.222, -0.127]).
FDR: p 0.0000, BH q 0.0000 over 113 tests (every formation ever tested, the untested at p = 1).
Detected on 299 bars of 102331; 299 events after the no-overlap rule.

## Mini-backtest

Not run for this claim: the market moves the other way. The inverse was tested as a trade: [xtiusd_eia_day_last_half_hour_inverse](xtiusd_eia_day_last_half_hour_inverse.md) (rejected).

_Run time 14 s._
