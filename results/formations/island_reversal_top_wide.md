# island_reversal_top_wide · NEEDS_MORE_DATA

Island reversal top (one-bar island after an uptrend) (widened) (reversal). Claim: with the detected side, 1.0 ATR within 1d.
Tracks: NAS100, US500, GER40, AUDUSD, BTCUSD, ETHUSD, EURUSD, GBPUSD, SOLUSD, USDCAD, USDJPY, XAGUSD, XAUUSD, XMRUSD, XRPUSD, XTIUSD × M30, H1, H4. Tested 2026-10-09, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** needs_more_data: 21 events < 100

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 21 | 21 | +0.085 | [-0.297, +0.467] | 0.7053 |
| high | 6 | 6 | +0.360 | [-0.477, +1.196] | 0.4257 |
| low | 10 | 10 | +0.243 | [-0.352, +0.837] | 0.4732 |
| mid | 5 | 5 | -0.561 | [-1.409, +0.288] | 0.2316 |
| short | 21 | 21 | +0.085 | [-0.297, +0.467] | 0.7053 |
| 1st half | 10 | 10 | +0.042 | [-0.562, +0.646] | 0.9012 |
| 2nd half | 11 | 11 | +0.124 | [-0.444, +0.691] | 0.7006 |
| GER40@H1 | 5 | 5 | +0.237 | [-0.779, +1.254] | 0.6447 |
| GER40@M30 | 7 | 7 | -0.093 | [-0.884, +0.699] | 0.8278 |
| NAS100@M30 | 2 | 2 | +0.044 | [-6.054, +6.142] | 0.9709 |
| SOLUSD@M30 | 1 | 1 | +0.969 | - | - |
| US500@H1 | 1 | 1 | -0.935 | - | - |
| US500@M30 | 4 | 4 | +0.536 | [-0.642, +1.713] | 0.3628 |
| XTIUSD@H1 | 1 | 1 | -1.021 | - | - |

Target before stop: 52% of events vs 48% baseline (excess +0.042, 90% CI [-0.149, +0.232]).
FDR: p 0.7053, BH q - over 166 tests (every formation ever tested, the untested at p = 1).
Detected on 21 bars of 2990032; 21 events after the no-overlap rule.

## Mini-backtest

Not run: too few events.

_Run time 276 s._
