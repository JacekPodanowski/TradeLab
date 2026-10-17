# vol_control_relever · NEEDS_MORE_DATA

Index volatility falls back after a spike in a rising year (the vol-control funds re-lever) (continuation). Claim: with the detected side, 1.0 ATR within 8d.
Tracks: NAS100, US500, GER40, UK100, JP225 × H4. Tested 2026-10-17, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** needs_more_data: 55 events < 100

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 55 | 44 | +0.055 | [-0.185, +0.295] | 0.7018 |
| high | 51 | 41 | -0.014 | [-0.263, +0.235] | 0.9249 |
| mid | 4 | 3 | +0.935 | [+0.863, +1.007] | 0.0007 |
| long | 55 | 44 | +0.055 | [-0.185, +0.295] | 0.7018 |
| 1st half | 26 | 23 | -0.007 | [-0.350, +0.335] | 0.9711 |
| 2nd half | 29 | 21 | +0.111 | [-0.244, +0.465] | 0.5955 |
| GER40@H4 | 6 | 6 | +0.106 | [-0.698, +0.910] | 0.8010 |
| JP225@H4 | 9 | 9 | +0.158 | [-0.448, +0.765] | 0.6403 |
| NAS100@H4 | 16 | 16 | -0.101 | [-0.523, +0.321] | 0.6813 |
| UK100@H4 | 9 | 9 | -0.039 | [-0.596, +0.519] | 0.9006 |
| US500@H4 | 15 | 15 | +0.195 | [-0.237, +0.627] | 0.4403 |

Target before stop: 47% of events vs 48% baseline (excess -0.004, 90% CI [-0.131, +0.124]).
FDR: p 0.7018, BH q - over 585 tests (every formation ever tested, the untested at p = 1).
Detected on 59 bars of 90128; 55 events after the no-overlap rule.

## Mini-backtest

Not run: too few events.

_Run time 7 s._
