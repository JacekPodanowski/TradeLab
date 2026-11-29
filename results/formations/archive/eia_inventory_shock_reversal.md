# eia_inventory_shock_reversal · NEEDS_MORE_DATA

EIA crude inventory shock reversal (reversal). Claim: against the detected side, 1.0 ATR within 5 bars.
Tracks: XTIUSD × M5. Tested 2026-11-08, period 2016-05 .. 2026-05 (the 6-month holdout untouched).

**Verdict:** needs_more_data: 78 events < 100

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 78 | 77 | +0.160 | [-0.027, +0.348] | 0.1582 |
| high | 30 | 30 | -0.062 | [-0.368, +0.244] | 0.7320 |
| low | 24 | 24 | +0.348 | [+0.010, +0.685] | 0.0906 |
| mid | 24 | 24 | +0.252 | [-0.095, +0.598] | 0.2256 |
| long | 44 | 44 | +0.158 | [-0.093, +0.409] | 0.2960 |
| short | 34 | 34 | +0.163 | [-0.124, +0.451] | 0.3435 |
| 1st half | 39 | 38 | +0.237 | [-0.033, +0.507] | 0.1478 |
| 2nd half | 39 | 39 | +0.084 | [-0.184, +0.352] | 0.6001 |
| XTIUSD@M5 | 78 | 77 | +0.160 | [-0.027, +0.348] | 0.1582 |

Target before stop: 56% of events vs 45% baseline (excess +0.115, 90% CI [+0.020, +0.210]).
FDR: p 0.1582, BH q - over 658 tests (every formation ever tested, the untested at p = 1).
Detected on 78 bars of 617646; 78 events after the no-overlap rule.

## Mini-backtest

Not run: too few events.

_Run time 4 s._
