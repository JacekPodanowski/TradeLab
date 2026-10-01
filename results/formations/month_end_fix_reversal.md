# month_end_fix_reversal · NEEDS_MORE_DATA

London 4 pm fix on the month's last trading day, reversal of the pre-fix move (flow). Claim: with the detected side, 0.5 ATR within 1h.
Tracks: EURUSD, GBPUSD, USDJPY, XAUUSD × M5. Tested 2026-10-01, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** needs_more_data: inconclusive: excess -0.05 ATR, q 1.000

## Event study

Excess = the move to the horizon's close in the claimed direction, in ATR, minus the baseline's move (bars of the same track at the same local hour and ATR tercile of that hour in the year). Day-clustered errors.

| group | events | days | excess ATR | 95% CI | p |
|---|---|---|---|---|---|
| **all** | 352 | 118 | -0.051 | [-0.243, +0.140] | 0.5955 |
| high | 244 | 109 | -0.060 | [-0.282, +0.162] | 0.5939 |
| low | 20 | 14 | -0.124 | [-0.918, +0.670] | 0.7413 |
| mid | 88 | 60 | -0.012 | [-0.346, +0.322] | 0.9446 |
| long | 151 | 94 | -0.156 | [-0.446, +0.133] | 0.2868 |
| short | 201 | 100 | +0.027 | [-0.216, +0.270] | 0.8244 |
| 1st half | 176 | 59 | -0.089 | [-0.376, +0.198] | 0.5374 |
| 2nd half | 176 | 59 | -0.014 | [-0.276, +0.248] | 0.9160 |
| EURUSD@M5 | 92 | 92 | +0.016 | [-0.342, +0.374] | 0.9297 |
| GBPUSD@M5 | 102 | 102 | +0.096 | [-0.190, +0.382] | 0.5058 |
| USDJPY@M5 | 92 | 92 | -0.045 | [-0.346, +0.255] | 0.7661 |
| XAUUSD@M5 | 66 | 66 | -0.382 | [-0.820, +0.055] | 0.0856 |

Reached 0.5 ATR: 76% of events vs 75% baseline (excess +0.009, 95% CI [-0.044, +0.062]).
FDR: p 0.5955, BH q 1.0000 over 47 tests (every formation ever tested, the untested at p = 1).
Detected on 352 bars of 3043530; 352 events after the no-overlap rule.

## Mini-backtest

Not run: the event study shows no edge that passes FDR.

_Run time 7 s._
