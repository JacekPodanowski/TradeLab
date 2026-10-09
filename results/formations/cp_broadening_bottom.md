# cp_broadening_bottom · NEEDS_MORE_DATA

Broadening bottom (megaphone) after a downtrend (chart-pattern catalogue, #14) (reversal). Claim: with the detected side, 1.0 ATR within 1d.
Tracks: XAUUSD, NAS100, EURUSD, GBPUSD, USDJPY, BTCUSD, XTIUSD, US500, GER40 × H1, H4. Tested 2026-10-09, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** needs_more_data: 21 events < 100

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 21 | 19 | +0.019 | [-0.425, +0.463] | 0.9418 |
| high | 10 | 8 | -0.422 | [-1.080, +0.236] | 0.2635 |
| low | 4 | 4 | -0.029 | [-1.377, +1.319] | 0.9625 |
| mid | 7 | 7 | +0.677 | [+0.114, +1.240] | 0.0583 |
| long | 21 | 19 | +0.019 | [-0.425, +0.463] | 0.9418 |
| 1st half | 10 | 8 | -0.238 | [-0.966, +0.491] | 0.5562 |
| 2nd half | 11 | 11 | +0.252 | [-0.304, +0.808] | 0.4307 |
| BTCUSD@H1 | 3 | 3 | +0.305 | [-1.684, +2.294] | 0.6984 |
| GBPUSD@H1 | 1 | 1 | +1.053 | - | - |
| GBPUSD@H4 | 1 | 1 | +0.949 | - | - |
| GER40@H1 | 1 | 1 | -0.997 | - | - |
| NAS100@H1 | 2 | 2 | -0.017 | [-6.423, +6.389] | 0.9892 |
| US500@H1 | 2 | 2 | -1.042 | [-1.049, -1.036] | 0.0007 |
| US500@H4 | 1 | 1 | +0.984 | - | - |
| USDJPY@H1 | 3 | 3 | -0.354 | [-2.352, +1.645] | 0.6569 |
| XAUUSD@H1 | 3 | 3 | -0.343 | [-2.199, +1.513] | 0.6434 |
| XAUUSD@H4 | 2 | 2 | +0.922 | [+0.768, +1.076] | 0.0168 |
| XTIUSD@H1 | 1 | 1 | +0.908 | - | - |
| XTIUSD@H4 | 1 | 1 | -1.048 | - | - |

Target before stop: 52% of events vs 49% baseline (excess +0.038, 90% CI [-0.192, +0.267]).
FDR: p 0.9418, BH q - over 190 tests (every formation ever tested, the untested at p = 1).
Detected on 21 bars of 721882; 21 events after the no-overlap rule.

## Mini-backtest

Not run: too few events.

_Run time 374 s._
