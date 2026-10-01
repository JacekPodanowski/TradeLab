# btc_weekend_monday_fade · REJECTED

BTCUSD weekend move, partly faded from Monday (reversal). Claim: with the detected side, 0.5 ATR within 1d.
Tracks: BTCUSD × H4. Tested 2026-10-01, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.26 ATR, 95% CI top -0.02 < 0.1

## Event study

Excess = the move to the horizon's close in the claimed direction, in ATR, minus the baseline's move (bars of the same track at the same local hour and ATR tercile of that hour in the year). Day-clustered errors.

| group | events | days | excess ATR | 95% CI | p |
|---|---|---|---|---|---|
| **all** | 291 | 291 | -0.259 | [-0.501, -0.017] | 0.0360 |
| high | 100 | 100 | -0.110 | [-0.454, +0.234] | 0.5271 |
| low | 105 | 105 | -0.473 | [-0.967, +0.021] | 0.0605 |
| mid | 86 | 86 | -0.172 | [-0.572, +0.227] | 0.3943 |
| long | 131 | 131 | +0.084 | [-0.240, +0.408] | 0.6081 |
| short | 160 | 160 | -0.540 | [-0.889, -0.192] | 0.0026 |
| 1st half | 145 | 145 | -0.086 | [-0.424, +0.253] | 0.6186 |
| 2nd half | 146 | 146 | -0.432 | [-0.780, -0.084] | 0.0153 |
| BTCUSD@H4 | 291 | 291 | -0.259 | [-0.501, -0.017] | 0.0360 |

Reached 0.5 ATR: 70% of events vs 72% baseline (excess -0.013, 95% CI [-0.066, +0.039]).
FDR: p 0.0360, BH q 0.2880 over 40 tests (every formation ever tested, the untested at p = 1).
Detected on 291 bars of 15282; 291 events after the no-overlap rule.

## Mini-backtest

Not run: the event study shows no edge that passes FDR.

_Run time 13 s._
