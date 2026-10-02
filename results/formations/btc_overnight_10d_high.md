# btc_overnight_10d_high · NEEDS_MORE_DATA

BTCUSD on a 10-day high, held over the US night (Mon, Tue, Fri closes) (timing). Claim: with the detected side, 0.3 ATR within 17h.
Tracks: BTCUSD × H1. Tested 2026-10-02, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** needs_more_data: inconclusive: excess +0.08 ATR, q 0.287

## Event study

Excess = the move to the horizon's close in the claimed direction, in ATR, minus the baseline's move (bars of the same track at the same local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only). Day-clustered errors.

| group | events | days | excess ATR | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 266 | 266 | +0.081 | [+0.001, +0.161] | 0.0968 |
| high | 106 | 106 | +0.097 | [-0.012, +0.206] | 0.1412 |
| low | 118 | 118 | +0.125 | [-0.020, +0.270] | 0.1551 |
| mid | 42 | 42 | -0.084 | [-0.220, +0.051] | 0.3012 |
| long | 266 | 266 | +0.081 | [+0.001, +0.161] | 0.0968 |
| 1st half | 133 | 133 | +0.175 | [+0.037, +0.312] | 0.0375 |
| 2nd half | 133 | 133 | -0.013 | [-0.094, +0.068] | 0.7898 |
| BTCUSD@H1 | 266 | 266 | +0.081 | [+0.001, +0.161] | 0.0968 |

Reached 0.3 ATR: 43% of events vs 42% baseline (excess +0.006, 90% CI [-0.044, +0.056]).
FDR: p 0.0968, BH q 0.2872 over 86 tests (every formation ever tested, the untested at p = 1).
Detected on 266 bars of 59557; 266 events after the no-overlap rule.

## Mini-backtest

Not run: the event study shows no edge that passes FDR.

_Run time 1 s._
