# btc_overnight_10d_high · NEEDS_MORE_DATA

BTCUSD on a 10-day high, held over the US night (Mon, Tue, Fri closes) (timing). Claim: with the detected side, 0.3 ATR within 17h.
Tracks: BTCUSD × H1. Tested 2026-10-02, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** needs_more_data: 51 events < 100

## Event study

Excess = the move to the horizon's close in the claimed direction, in ATR, minus the baseline's move (bars of the same track at the same local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only). Day-clustered errors.

| group | events | days | excess ATR | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 51 | 51 | +0.054 | [-0.107, +0.216] | 0.5754 |
| high | 21 | 21 | +0.237 | [-0.106, +0.579] | 0.2481 |
| low | 23 | 23 | -0.076 | [-0.244, +0.091] | 0.4434 |
| mid | 7 | 7 | -0.063 | [-0.386, +0.260] | 0.7193 |
| long | 51 | 51 | +0.054 | [-0.107, +0.216] | 0.5754 |
| 1st half | 25 | 25 | -0.011 | [-0.135, +0.112] | 0.8760 |
| 2nd half | 26 | 26 | +0.118 | [-0.185, +0.420] | 0.5125 |
| BTCUSD@H1 | 51 | 51 | +0.054 | [-0.107, +0.216] | 0.5754 |

Reached 0.3 ATR: 51% of events vs 42% baseline (excess +0.087, 90% CI [-0.032, +0.206]).
FDR: p 0.5754, BH q - over 84 tests (every formation ever tested, the untested at p = 1).
Detected on 51 bars of 59557; 51 events after the no-overlap rule.

## Mini-backtest

Not run: the event study shows no edge that passes FDR.

_Run time 7 s._
