# herd_climax_reversal_wide · NEEDS_MORE_DATA

A one-day panic drop (climax) rebounds (widened) (reversal). Claim: with the detected side, 0.5 ATR within 5d.
Tracks: NAS100, US500, GER40, XAUUSD, XAGUSD, XTIUSD, EURUSD, GBPUSD, USDJPY, AUDUSD, USDCAD, BTCUSD, ETHUSD, EURJPY, GBPJPY, JP225, NZDUSD, SOLUSD, UK100, USDCHF, XMRUSD, XNGUSD, XRPUSD × H4. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** needs_more_data: 59 events < 100

**Claim warning:** random bars reach the 0.5-ATR target first 64% of the time (> 60%): a wider target makes it a real claim.

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 0.5 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 59 | 29 | +0.122 | [-0.033, +0.277] | 0.1921 |
| high | 47 | 24 | +0.081 | [-0.110, +0.272] | 0.4747 |
| low | 1 | 1 | +0.437 | - | - |
| mid | 11 | 8 | +0.267 | [-0.036, +0.571] | 0.1390 |
| long | 59 | 29 | +0.122 | [-0.033, +0.277] | 0.1921 |
| 1st half | 28 | 14 | +0.114 | [-0.156, +0.384] | 0.4680 |
| 2nd half | 31 | 15 | +0.129 | [-0.065, +0.322] | 0.2613 |
| AUDUSD@H4 | 1 | 1 | +0.457 | - | - |
| EURJPY@H4 | 2 | 2 | +0.410 | [+0.410, +0.410] | - |
| EURUSD@H4 | 1 | 1 | +0.497 | - | - |
| GBPJPY@H4 | 2 | 2 | +0.128 | [-1.668, +1.925] | 0.7300 |
| GBPUSD@H4 | 2 | 2 | -1.001 | [-1.001, -1.001] | 0.0000 |
| GER40@H4 | 5 | 5 | +0.477 | [+0.458, +0.497] | 0.0000 |
| JP225@H4 | 4 | 4 | +0.459 | [+0.452, +0.465] | 0.0000 |
| NAS100@H4 | 8 | 8 | +0.097 | [-0.366, +0.560] | 0.7037 |
| NZDUSD@H4 | 1 | 1 | +0.443 | - | - |
| UK100@H4 | 7 | 7 | +0.103 | [-0.320, +0.527] | 0.6522 |
| US500@H4 | 10 | 10 | +0.329 | [+0.054, +0.603] | 0.0556 |
| USDCHF@H4 | 2 | 2 | -1.086 | [-1.086, -1.086] | 0.0000 |
| USDJPY@H4 | 3 | 3 | -0.545 | [-2.021, +0.931] | 0.3936 |
| XAGUSD@H4 | 3 | 3 | +0.398 | [+0.398, +0.398] | 0.0000 |
| XAUUSD@H4 | 4 | 4 | -0.304 | [-1.350, +0.741] | 0.5425 |
| XNGUSD@H4 | 2 | 2 | +0.240 | [-1.466, +1.946] | 0.5371 |
| XTIUSD@H4 | 2 | 2 | +0.526 | [+0.526, +0.526] | 0.0000 |

Target before stop: 75% of events vs 64% baseline (excess +0.109, 90% CI [-0.002, +0.221]).
FDR: p 0.1921, BH q - over 501 tests (every formation ever tested, the untested at p = 1).
Detected on 60 bars of 353605; 59 events after the no-overlap rule.

## Mini-backtest

Not run: too few events.

_Run time 70 s._
