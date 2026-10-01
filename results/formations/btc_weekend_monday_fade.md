# btc_weekend_monday_fade · REJECTED

BTCUSD weekend move, partly faded from Monday (reversal). Claim: with the detected side, 0.5 ATR within 1d.
Tracks: BTCUSD × H4. Tested 2026-10-01, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.26 ATR, 90% CI top -0.06 < 0.1

## Event study

Excess = the move to the horizon's close in the claimed direction, in ATR, minus the baseline's move (bars of the same track at the same local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only). Day-clustered errors.

| group | events | days | excess ATR | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 288 | 288 | -0.264 | [-0.467, -0.061] | 0.0325 |
| high | 96 | 96 | -0.168 | [-0.473, +0.138] | 0.3646 |
| low | 124 | 124 | -0.382 | [-0.726, -0.039] | 0.0677 |
| mid | 68 | 68 | -0.185 | [-0.598, +0.229] | 0.4589 |
| long | 128 | 128 | +0.097 | [-0.168, +0.362] | 0.5450 |
| short | 160 | 160 | -0.553 | [-0.847, -0.259] | 0.0022 |
| 1st half | 144 | 144 | -0.112 | [-0.394, +0.170] | 0.5108 |
| 2nd half | 144 | 144 | -0.416 | [-0.709, -0.123] | 0.0200 |
| BTCUSD@H4 | 288 | 288 | -0.264 | [-0.467, -0.061] | 0.0325 |

Reached 0.5 ATR: 70% of events vs 72% baseline (excess -0.016, 90% CI [-0.060, +0.029]).
FDR: p 0.0325, BH q 0.1323 over 53 tests (every formation ever tested, the untested at p = 1).
Detected on 288 bars of 15282; 288 events after the no-overlap rule.

## Mini-backtest

Not run: the event study shows no edge that passes FDR.

_Run time 8 s._
