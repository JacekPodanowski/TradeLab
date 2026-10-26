# island_reversal_bottom_wide · NEEDS_MORE_DATA

Island reversal bottom (one-bar island after a downtrend) (widened) (reversal). Claim: with the detected side, 1.0 ATR within 1d.
Tracks: NAS100, US500, GER40, AUDUSD, BTCUSD, ETHUSD, EURUSD, GBPUSD, SOLUSD, USDCAD, USDJPY, XAGUSD, XAUUSD, XMRUSD, XRPUSD, XTIUSD × M30, H1, H4. Tested 2026-10-10, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** needs_more_data: 38 events < 100

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 38 | 31 | +0.390 | [+0.122, +0.659] | 0.0195 |
| high | 17 | 15 | +0.689 | [+0.383, +0.995] | 0.0014 |
| low | 13 | 11 | +0.064 | [-0.535, +0.663] | 0.8510 |
| mid | 8 | 8 | +0.286 | [-0.409, +0.981] | 0.4615 |
| long | 38 | 31 | +0.390 | [+0.122, +0.659] | 0.0195 |
| 1st half | 19 | 14 | +0.517 | [+0.155, +0.880] | 0.0253 |
| 2nd half | 19 | 17 | +0.264 | [-0.159, +0.686] | 0.2924 |
| BTCUSD@H1 | 1 | 1 | +1.089 | - | - |
| BTCUSD@M30 | 1 | 1 | +0.962 | - | - |
| ETHUSD@M30 | 3 | 3 | +0.611 | [-0.588, +1.810] | 0.2750 |
| EURUSD@M30 | 1 | 1 | +0.959 | - | - |
| GER40@H1 | 2 | 2 | +0.956 | [+0.944, +0.968] | 0.0013 |
| GER40@M30 | 4 | 4 | -0.034 | [-1.403, +1.335] | 0.9569 |
| NAS100@H1 | 2 | 2 | +0.923 | [+0.757, +1.089] | 0.0181 |
| NAS100@M30 | 2 | 2 | +0.990 | [+0.990, +0.990] | 0.0000 |
| US500@M30 | 2 | 2 | -0.017 | [-6.331, +6.296] | 0.9889 |
| USDCAD@H1 | 2 | 2 | -0.045 | [-6.327, +6.237] | 0.9714 |
| USDJPY@M30 | 1 | 1 | -1.057 | - | - |
| XAGUSD@H1 | 6 | 6 | +0.048 | [-0.875, +0.971] | 0.9209 |
| XAGUSD@M30 | 8 | 8 | +0.281 | [-0.418, +0.980] | 0.4712 |
| XAUUSD@H1 | 1 | 1 | +1.054 | - | - |
| XAUUSD@H4 | 1 | 1 | +1.013 | - | - |
| XAUUSD@M30 | 1 | 1 | +0.969 | - | - |

Target before stop: 68% of events vs 50% baseline (excess +0.188, 90% CI [+0.052, +0.323]).
FDR: p 0.0195, BH q - over 208 tests (every formation ever tested, the untested at p = 1).
Detected on 42 bars of 3011532; 38 events after the no-overlap rule.

## Mini-backtest

Not run: too few events.

_Run time 487 s._
