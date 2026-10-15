# fear_index_mild_fear_control · NEEDS_MORE_DATA

Mild fear (CNN index 25 to 40) does not mark a buying chance in US stocks (timing). Claim: with the detected side, 2.0 ATR within 28d.
Tracks: US500, NAS100 × H4. Tested 2026-10-15, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** needs_more_data: 66 events < 100

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 66 | 33 | -0.426 | [-0.758, -0.095] | 0.0370 |
| high | 35 | 19 | -0.242 | [-0.765, +0.281] | 0.4324 |
| low | 18 | 11 | -0.440 | [-0.936, +0.057] | 0.1397 |
| mid | 13 | 10 | -0.903 | [-1.343, -0.462] | 0.0045 |
| long | 66 | 33 | -0.426 | [-0.758, -0.095] | 0.0370 |
| 1st half | 32 | 16 | -0.534 | [-1.010, -0.057] | 0.0683 |
| 2nd half | 34 | 17 | -0.325 | [-0.825, +0.176] | 0.2743 |
| NAS100@H4 | 33 | 33 | -0.571 | [-0.936, -0.206] | 0.0125 |
| US500@H4 | 33 | 33 | -0.281 | [-0.688, +0.125] | 0.2491 |

Target before stop: 24% of events vs 38% baseline (excess -0.139, 90% CI [-0.249, -0.028]).
FDR: p 0.0370, BH q - over 556 tests (every formation ever tested, the untested at p = 1).
Detected on 561 bars of 34177; 66 events after the no-overlap rule.

## Mini-backtest

Not run: too few events.

_Run time 8 s._
