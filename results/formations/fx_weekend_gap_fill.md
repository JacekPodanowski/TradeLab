# fx_weekend_gap_fill · NEEDS_MORE_DATA

FX and gold weekend gap fills early in the week (reversal). Claim: with the detected side, 1.0 ATR within 1d, in 60% of cases.
Tracks: EURUSD, GBPUSD, USDJPY, XAUUSD × M5. Tested 2026-10-01, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** needs_more_data: inconclusive: excess -0.05 ATR, q 1.000

## Event study

Excess = the move to the horizon's close in the claimed direction, in ATR, minus the baseline's move (bars of the same track at the same local hour and ATR tercile of that hour in the year). Day-clustered errors.

| group | events | days | excess ATR | 95% CI | p |
|---|---|---|---|---|---|
| **all** | 321 | 205 | -0.052 | [-1.394, +1.290] | 0.9394 |
| high | 295 | 189 | -0.270 | [-1.611, +1.071] | 0.6917 |
| low | 3 | 3 | +6.649 | [-22.012, +35.309] | 0.4234 |
| mid | 23 | 22 | +1.872 | [-5.412, +9.155] | 0.5987 |
| long | 212 | 158 | +0.419 | [-1.214, +2.052] | 0.6130 |
| short | 109 | 88 | -0.968 | [-2.973, +1.037] | 0.3400 |
| 1st half | 160 | 107 | -1.089 | [-2.900, +0.722] | 0.2359 |
| 2nd half | 161 | 98 | +0.979 | [-1.001, +2.959] | 0.3289 |
| EURUSD@M5 | 90 | 90 | +0.940 | [-1.326, +3.205] | 0.4120 |
| GBPUSD@M5 | 114 | 114 | -0.673 | [-2.818, +1.471] | 0.5351 |
| USDJPY@M5 | 117 | 117 | -0.209 | [-2.278, +1.860] | 0.8418 |

Reached 1.0 ATR: 96% of events vs 95% baseline (excess +0.005, 95% CI [-0.018, +0.029]); claimed 60%.
FDR: p 0.9394, BH q 1.0000 over 45 tests (every formation ever tested, the untested at p = 1).
Detected on 321 bars of 3043530; 321 events after the no-overlap rule.

## Mini-backtest

Not run: the event study shows no edge that passes FDR.

_Run time 36 s._
