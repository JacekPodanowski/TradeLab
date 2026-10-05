# xtiusd_friday_afternoon_long · REJECTED

WTI rises into Friday's settlement (timing). Claim: with the detected side, 0.3 ATR within 3h.
Tracks: XTIUSD × M30. Tested 2026-10-05, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.02 ATR, 90% CI top +0.04 < 0.1

## Event study

Excess = the move to the horizon's close in the claimed direction, in ATR, minus the baseline's move (bars of the same track at the same local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only). Day-clustered errors.

| group | events | days | excess ATR | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 439 | 439 | +0.016 | [-0.008, +0.040] | 0.2733 |
| high | 146 | 146 | +0.048 | [+0.009, +0.086] | 0.0404 |
| low | 201 | 201 | +0.006 | [-0.032, +0.044] | 0.7940 |
| mid | 92 | 92 | -0.013 | [-0.065, +0.039] | 0.6876 |
| long | 439 | 439 | +0.016 | [-0.008, +0.040] | 0.2733 |
| 1st half | 219 | 219 | +0.047 | [+0.014, +0.079] | 0.0190 |
| 2nd half | 220 | 220 | -0.015 | [-0.049, +0.020] | 0.4916 |
| XTIUSD@M30 | 439 | 439 | +0.016 | [-0.008, +0.040] | 0.2733 |

Reached 0.3 ATR: 24% of events vs 26% baseline (excess -0.018, 90% CI [-0.052, +0.015]).
FDR: p 0.2733, BH q 0.6217 over 91 tests (every formation ever tested, the untested at p = 1).
Detected on 439 bars of 102331; 439 events after the no-overlap rule.

## Mini-backtest

Not run: the event study shows no edge that passes FDR.

_Run time 7 s._
