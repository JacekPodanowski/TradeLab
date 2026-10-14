# crypto_extreme_greed_pullback_wide · NEEDS_MORE_DATA

Bitcoin and Ether fall in the month after the crypto fear index reads extreme greed (widened) (timing). Claim: with the detected side, 2.0 ATR within 28d.
Tracks: BTCUSD, ETHUSD, AUDUSD, EURJPY, EURUSD, GBPJPY, GBPUSD, GER40, JP225, NAS100, NZDUSD, SOLUSD, UK100, US500, USDCAD, USDCHF, USDJPY, XAGUSD, XAUUSD, XMRUSD, XNGUSD, XRPUSD, XTIUSD × H4. Tested 2026-10-14, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** needs_more_data: 70 events < 100

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 70 | 28 | +0.117 | [-0.288, +0.522] | 0.6259 |
| high | 31 | 17 | +0.140 | [-0.412, +0.692] | 0.6649 |
| low | 17 | 10 | +0.073 | [-0.677, +0.823] | 0.8615 |
| mid | 22 | 14 | +0.120 | [-0.495, +0.734] | 0.7359 |
| short | 70 | 28 | +0.117 | [-0.288, +0.522] | 0.6259 |
| 1st half | 34 | 18 | -0.500 | [-0.904, -0.096] | 0.0460 |
| 2nd half | 36 | 10 | +0.700 | [+0.104, +1.296] | 0.0599 |
| BTCUSD@H4 | 21 | 21 | +0.037 | [-0.528, +0.603] | 0.9107 |
| ETHUSD@H4 | 21 | 21 | +0.291 | [-0.296, +0.877] | 0.4026 |
| SOLUSD@H4 | 8 | 8 | +1.212 | [+0.249, +2.175] | 0.0486 |
| XMRUSD@H4 | 1 | 1 | -0.219 | - | - |
| XRPUSD@H4 | 19 | 19 | -0.429 | [-0.929, +0.070] | 0.1535 |

Target before stop: 37% of events vs 31% baseline (excess +0.063, 90% CI [-0.071, +0.196]).
FDR: p 0.6259, BH q - over 546 tests (every formation ever tested, the untested at p = 1).
Detected on 666 bars of 354306; 70 events after the no-overlap rule.

## Mini-backtest

Not run: too few events.

_Run time 56 s._
