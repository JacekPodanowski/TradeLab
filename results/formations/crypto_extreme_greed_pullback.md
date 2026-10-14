# crypto_extreme_greed_pullback · NEEDS_MORE_DATA

Bitcoin and Ether fall in the month after the crypto fear index reads extreme greed (timing). Claim: with the detected side, 2.0 ATR within 28d.
Tracks: BTCUSD, ETHUSD × H4. Tested 2026-10-14, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** needs_more_data: 42 events < 100

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 42 | 21 | +0.164 | [-0.343, +0.671] | 0.5832 |
| high | 20 | 13 | +0.228 | [-0.477, +0.932] | 0.5750 |
| low | 10 | 7 | +0.209 | [-0.874, +1.292] | 0.7208 |
| mid | 12 | 9 | +0.020 | [-0.882, +0.922] | 0.9680 |
| short | 42 | 21 | +0.164 | [-0.343, +0.671] | 0.5832 |
| 1st half | 20 | 10 | -0.262 | [-0.880, +0.356] | 0.4576 |
| 2nd half | 22 | 11 | +0.551 | [-0.271, +1.373] | 0.2523 |
| BTCUSD@H4 | 21 | 21 | +0.037 | [-0.528, +0.603] | 0.9107 |
| ETHUSD@H4 | 21 | 21 | +0.291 | [-0.296, +0.877] | 0.4026 |

Target before stop: 38% of events vs 30% baseline (excess +0.077, 90% CI [-0.090, +0.245]).
FDR: p 0.5832, BH q - over 544 tests (every formation ever tested, the untested at p = 1).
Detected on 416 bars of 30160; 42 events after the no-overlap rule.

## Mini-backtest

Not run: too few events.

_Run time 8 s._
