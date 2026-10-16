# fear_index_sharp_drop_rebound · NEEDS_MORE_DATA

A sudden fall of the CNN Fear & Greed Index (8+ points in a day) is followed by a US stock rebound (timing). Claim: with the detected side, 2.0 ATR within 28d.
Tracks: US500, NAS100 × H4. Tested 2026-10-16, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** needs_more_data: 64 events < 100

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 64 | 32 | -0.266 | [-0.639, +0.106] | 0.2344 |
| high | 38 | 22 | -0.463 | [-0.932, +0.005] | 0.1035 |
| low | 15 | 8 | -0.128 | [-0.913, +0.657] | 0.7657 |
| mid | 11 | 8 | +0.226 | [-0.767, +1.219] | 0.6791 |
| long | 64 | 32 | -0.266 | [-0.639, +0.106] | 0.2344 |
| 1st half | 32 | 16 | -0.379 | [-0.849, +0.091] | 0.1776 |
| 2nd half | 32 | 16 | -0.154 | [-0.776, +0.468] | 0.6711 |
| NAS100@H4 | 32 | 32 | -0.129 | [-0.555, +0.297] | 0.6114 |
| US500@H4 | 32 | 32 | -0.404 | [-0.799, -0.009] | 0.0928 |

Target before stop: 30% of events vs 38% baseline (excess -0.084, 90% CI [-0.209, +0.042]).
FDR: p 0.2344, BH q - over 574 tests (every formation ever tested, the untested at p = 1).
Detected on 120 bars of 34177; 64 events after the no-overlap rule.

## Mini-backtest

Not run: too few events.

_Run time 6 s._
