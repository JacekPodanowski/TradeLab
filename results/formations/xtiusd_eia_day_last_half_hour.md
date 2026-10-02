# xtiusd_eia_day_last_half_hour · NEEDS_MORE_DATA

XTIUSD on EIA Wednesdays, the 10:30-11:00 move continues into the afternoon (timing). Claim: with the detected side, 0.3 ATR within 3h.
Tracks: XTIUSD × M30. Tested 2026-10-02, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** needs_more_data: inconclusive: excess +0.13 ATR, q 0.784

## Event study

Excess = the move to the horizon's close in the claimed direction, in ATR, minus the baseline's move (bars of the same track at the same local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only). Day-clustered errors.

| group | events | days | excess ATR | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 299 | 299 | +0.131 | [-0.134, +0.395] | 0.4164 |
| high | 93 | 93 | +0.567 | [+0.097, +1.037] | 0.0481 |
| low | 114 | 114 | +0.044 | [-0.393, +0.482] | 0.8665 |
| mid | 92 | 92 | -0.204 | [-0.679, +0.272] | 0.4786 |
| long | 143 | 143 | +0.064 | [-0.313, +0.442] | 0.7779 |
| short | 156 | 156 | +0.191 | [-0.183, +0.566] | 0.3992 |
| 1st half | 149 | 149 | +0.091 | [-0.323, +0.505] | 0.7178 |
| 2nd half | 150 | 150 | +0.170 | [-0.165, +0.505] | 0.4012 |
| XTIUSD@M30 | 299 | 299 | +0.131 | [-0.134, +0.395] | 0.4164 |

Reached 0.3 ATR: 85% of events vs 88% baseline (excess -0.029, 90% CI [-0.063, +0.005]).
FDR: p 0.4164, BH q 0.7839 over 88 tests (every formation ever tested, the untested at p = 1).
Detected on 299 bars of 102331; 299 events after the no-overlap rule.

## Mini-backtest

Not run: the event study shows no edge that passes FDR.

_Run time 1 s._
