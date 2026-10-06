# month_end_fix_reversal · NEEDS_MORE_DATA

London 4 pm fix on the month's last trading day, reversal of the pre-fix move (flow). Claim: with the detected side, 0.5 ATR within 1h.
Tracks: EURUSD, GBPUSD, USDJPY, XAUUSD × M5. Tested 2026-10-01, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** needs_more_data: inconclusive: excess -0.05 ATR, q 0.857

## Event study

Excess = the move to the horizon's close in the claimed direction, in ATR, minus the baseline's move (bars of the same track at the same local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only). Day-clustered errors.

| group | events | days | excess ATR | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 352 | 118 | -0.053 | [-0.214, +0.107] | 0.5807 |
| high | 253 | 106 | -0.016 | [-0.204, +0.172] | 0.8881 |
| low | 21 | 17 | -0.351 | [-1.012, +0.311] | 0.3682 |
| mid | 78 | 52 | -0.095 | [-0.428, +0.237] | 0.6334 |
| long | 151 | 94 | -0.165 | [-0.407, +0.077] | 0.2603 |
| short | 201 | 100 | +0.030 | [-0.173, +0.233] | 0.8053 |
| 1st half | 176 | 59 | -0.089 | [-0.328, +0.150] | 0.5371 |
| 2nd half | 176 | 59 | -0.018 | [-0.237, +0.201] | 0.8902 |
| EURUSD@M5 | 92 | 92 | +0.016 | [-0.284, +0.315] | 0.9312 |
| GBPUSD@M5 | 102 | 102 | +0.091 | [-0.148, +0.330] | 0.5270 |
| USDJPY@M5 | 92 | 92 | -0.050 | [-0.301, +0.201] | 0.7416 |
| XAUUSD@M5 | 66 | 66 | -0.379 | [-0.746, -0.012] | 0.0898 |

Reached 0.5 ATR: 76% of events vs 75% baseline (excess +0.010, 90% CI [-0.035, +0.055]).
FDR: p 0.5807, BH q 0.8568 over 64 tests (every formation ever tested, the untested at p = 1).
Detected on 352 bars of 3043530; 352 events after the no-overlap rule.

## Mini-backtest

Not run: the event study shows no edge that passes FDR.

_Run time 10 s._
