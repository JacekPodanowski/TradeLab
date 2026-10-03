# vwap_reclaim_continuation · REJECTED

Intraday VWAP reclaim (loss) and continuation (continuation). Claim: with the detected side, 0.5 ATR within 1h.
Tracks: NAS100 × M5, M15. Tested 2026-10-01, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.02 ATR, 90% CI top +0.04 < 0.1

## Event study

Excess = the move to the horizon's close in the claimed direction, in ATR, minus the baseline's move (bars of the same track at the same local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only). Day-clustered errors.

| group | events | days | excess ATR | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 15903 | 2418 | +0.016 | [-0.009, +0.040] | 0.2971 |
| high | 5523 | 1163 | +0.022 | [-0.015, +0.060] | 0.3280 |
| low | 5535 | 1161 | +0.023 | [-0.024, +0.070] | 0.4265 |
| mid | 4845 | 1274 | -0.000 | [-0.047, +0.046] | 0.9969 |
| long | 8012 | 2325 | -0.022 | [-0.072, +0.027] | 0.4540 |
| short | 7891 | 2295 | +0.054 | [-0.002, +0.110] | 0.1094 |
| 1st half | 7951 | 1217 | +0.018 | [-0.016, +0.053] | 0.3751 |
| 2nd half | 7952 | 1202 | +0.013 | [-0.023, +0.049] | 0.5529 |
| NAS100@M15 | 7205 | 2336 | +0.016 | [-0.013, +0.044] | 0.3728 |
| NAS100@M5 | 8698 | 2361 | +0.016 | [-0.012, +0.044] | 0.3577 |

Reached 0.5 ATR: 77% of events vs 76% baseline (excess +0.008, 90% CI [+0.003, +0.014]).
FDR: p 0.2971, BH q 0.6603 over 80 tests (every formation ever tested, the untested at p = 1).
Detected on 22886 bars of 993471; 15903 events after the no-overlap rule.

## Mini-backtest

Not run: the event study shows no edge that passes FDR.

_Run time 11 s._
