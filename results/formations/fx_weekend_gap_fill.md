# fx_weekend_gap_fill · NEEDS_MORE_DATA

FX and gold weekend gap fills early in the week (reversal). Claim: with the detected side, 1.0 ATR within 1d, in 60% of cases.
Tracks: EURUSD, GBPUSD, USDJPY, XAUUSD × M5. Tested 2026-10-01, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** needs_more_data: inconclusive: excess -0.05 ATR, q 0.973

## Event study

Excess = the move to the horizon's close in the claimed direction, in ATR, minus the baseline's move (bars of the same track at the same local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only). Day-clustered errors.

| group | events | days | excess ATR | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 321 | 205 | -0.054 | [-1.177, +1.069] | 0.9362 |
| high | 307 | 194 | -0.216 | [-1.357, +0.925] | 0.7549 |
| low | 1 | 1 | +2.310 | - | - |
| mid | 13 | 13 | +3.574 | [-3.800, +10.948] | 0.4046 |
| long | 212 | 158 | +0.374 | [-0.991, +1.739] | 0.6509 |
| short | 109 | 88 | -0.888 | [-2.568, +0.792] | 0.3819 |
| 1st half | 160 | 107 | -1.079 | [-2.589, +0.431] | 0.2382 |
| 2nd half | 161 | 98 | +0.964 | [-0.694, +2.622] | 0.3365 |
| EURUSD@M5 | 90 | 90 | +0.891 | [-0.999, +2.781] | 0.4353 |
| GBPUSD@M5 | 114 | 114 | -0.520 | [-2.310, +1.269] | 0.6306 |
| USDJPY@M5 | 117 | 117 | -0.328 | [-2.058, +1.402] | 0.7539 |

Reached 1.0 ATR: 96% of events vs 95% baseline (excess +0.006, 90% CI [-0.014, +0.025]); claimed 60%.
FDR: p 0.9362, BH q 0.9729 over 58 tests (every formation ever tested, the untested at p = 1).
Detected on 321 bars of 3043530; 321 events after the no-overlap rule.

## Mini-backtest

Not run: the event study shows no edge that passes FDR.

_Run time 48 s._
