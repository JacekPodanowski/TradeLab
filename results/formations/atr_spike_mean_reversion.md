# atr_spike_mean_reversion · NEEDS_MORE_DATA

Volatility spike, partial fade of the shock (reversal). Claim: with the detected side, 0.5 ATR within 2d.
Tracks: XAUUSD, NAS100, EURUSD, GBPUSD, BTCUSD × H4. Tested 2026-10-01, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** needs_more_data: inconclusive: excess -0.13 ATR, q 1.000

## Event study

Excess = the move to the horizon's close in the claimed direction, in ATR, minus the baseline's move (bars of the same track at the same local hour and ATR tercile of that hour in the year). Day-clustered errors.

| group | events | days | excess ATR | 95% CI | p |
|---|---|---|---|---|---|
| **all** | 168 | 145 | -0.133 | [-0.539, +0.274] | 0.5198 |
| high | 108 | 88 | +0.048 | [-0.463, +0.560] | 0.8515 |
| low | 20 | 19 | -1.180 | [-2.914, +0.554] | 0.1700 |
| mid | 40 | 40 | -0.098 | [-0.709, +0.514] | 0.7488 |
| long | 95 | 88 | +0.044 | [-0.453, +0.541] | 0.8611 |
| short | 73 | 67 | -0.362 | [-1.022, +0.298] | 0.2771 |
| 1st half | 84 | 74 | -0.010 | [-0.630, +0.611] | 0.9757 |
| 2nd half | 84 | 71 | -0.256 | [-0.791, +0.279] | 0.3436 |
| BTCUSD@H4 | 65 | 63 | -0.458 | [-1.048, +0.132] | 0.1258 |
| EURUSD@H4 | 21 | 21 | +0.395 | [-1.005, +1.796] | 0.5625 |
| GBPUSD@H4 | 19 | 19 | -0.737 | [-2.013, +0.540] | 0.2409 |
| NAS100@H4 | 33 | 32 | +0.009 | [-0.784, +0.802] | 0.9819 |
| XAUUSD@H4 | 30 | 30 | +0.429 | [-0.426, +1.285] | 0.3130 |

Reached 0.5 ATR: 77% of events vs 75% baseline (excess +0.014, 95% CI [-0.048, +0.076]).
FDR: p 0.5198, BH q 1.0000 over 37 tests (every formation ever tested, the untested at p = 1).
Detected on 181 bars of 79930; 168 events after the no-overlap rule.

## Mini-backtest

Not run: the event study shows no edge that passes FDR.

_Run time 104 s._
