# gold_pm_auction_move · NEEDS_MORE_DATA

Gold LBMA PM auction (15:00 London), the first move continues (flow). Claim: with the detected side, 0.5 ATR within 1h.
Tracks: XAUUSD × M5. Tested 2026-10-01, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** needs_more_data: inconclusive: excess +0.03 ATR, q 0.874

## Event study

Excess = the move to the horizon's close in the claimed direction, in ATR, minus the baseline's move (bars of the same track at the same local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only). Day-clustered errors.

| group | events | days | excess ATR | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 1072 | 1072 | +0.029 | [-0.079, +0.137] | 0.6592 |
| high | 423 | 423 | +0.042 | [-0.134, +0.217] | 0.6959 |
| low | 297 | 297 | +0.000 | [-0.189, +0.190] | 0.9967 |
| mid | 352 | 352 | +0.038 | [-0.160, +0.236] | 0.7524 |
| long | 540 | 540 | +0.081 | [-0.079, +0.242] | 0.4027 |
| short | 532 | 532 | -0.024 | [-0.170, +0.122] | 0.7852 |
| 1st half | 536 | 536 | -0.035 | [-0.184, +0.114] | 0.6997 |
| 2nd half | 536 | 536 | +0.093 | [-0.065, +0.251] | 0.3316 |
| XAUUSD@M5 | 1072 | 1072 | +0.029 | [-0.079, +0.137] | 0.6592 |

Reached 0.5 ATR: 81% of events vs 78% baseline (excess +0.032, 90% CI [+0.013, +0.052]).
FDR: p 0.6592, BH q 0.8741 over 59 tests (every formation ever tested, the untested at p = 1).
Detected on 1072 bars of 752130; 1072 events after the no-overlap rule.

## Mini-backtest

Not run: the event study shows no edge that passes FDR.

_Run time 3 s._
