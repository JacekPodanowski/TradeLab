# cp_breakaway_gap · NEEDS_MORE_DATA

Breakaway gap out of a tight range (chart-pattern catalogue, #63) (breakout). Claim: with the detected side, 1.0 ATR within 1d.
Tracks: XAUUSD, NAS100, EURUSD, GBPUSD, USDJPY, BTCUSD, XTIUSD, US500, GER40 × H1, H4. Tested 2026-10-09, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** needs_more_data: 54 events < 100

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 54 | 47 | +0.138 | [-0.113, +0.389] | 0.3622 |
| high | 23 | 20 | +0.013 | [-0.399, +0.426] | 0.9565 |
| low | 17 | 14 | +0.039 | [-0.448, +0.526] | 0.8896 |
| mid | 14 | 14 | +0.462 | [+0.053, +0.872] | 0.0667 |
| long | 32 | 28 | +0.283 | [-0.036, +0.602] | 0.1425 |
| short | 22 | 19 | -0.074 | [-0.506, +0.359] | 0.7710 |
| 1st half | 27 | 24 | -0.053 | [-0.410, +0.303] | 0.8002 |
| 2nd half | 27 | 23 | +0.329 | [-0.018, +0.676] | 0.1182 |
| BTCUSD@H1 | 1 | 1 | +0.944 | - | - |
| BTCUSD@H4 | 13 | 13 | -0.098 | [-0.539, +0.343] | 0.6998 |
| EURUSD@H1 | 2 | 2 | +0.996 | [+0.991, +1.001] | 0.0005 |
| EURUSD@H4 | 2 | 2 | -0.060 | [-6.522, +6.401] | 0.9625 |
| GBPUSD@H1 | 1 | 1 | -0.937 | - | - |
| GBPUSD@H4 | 2 | 2 | -1.013 | [-1.100, -0.926] | 0.0087 |
| GER40@H1 | 7 | 7 | +0.439 | [-0.284, +1.161] | 0.2826 |
| GER40@H4 | 3 | 3 | +0.327 | [-1.426, +2.080] | 0.6407 |
| NAS100@H1 | 7 | 7 | +0.109 | [-0.661, +0.879] | 0.7926 |
| NAS100@H4 | 1 | 1 | -1.088 | - | - |
| US500@H1 | 6 | 6 | +0.351 | [-0.539, +1.242] | 0.4627 |
| US500@H4 | 1 | 1 | -0.970 | - | - |
| USDJPY@H1 | 2 | 2 | +1.036 | [+1.026, +1.045] | 0.0009 |
| USDJPY@H4 | 1 | 1 | -0.986 | - | - |
| XAUUSD@H1 | 1 | 1 | +1.007 | - | - |
| XAUUSD@H4 | 2 | 2 | +0.937 | [+0.682, +1.192] | 0.0274 |
| XTIUSD@H1 | 2 | 2 | +0.013 | [-6.444, +6.470] | 0.9918 |

Target before stop: 54% of events vs 46% baseline (excess +0.072, 90% CI [-0.054, +0.198]).
FDR: p 0.3622, BH q - over 190 tests (every formation ever tested, the untested at p = 1).
Detected on 54 bars of 721882; 54 events after the no-overlap rule.

## Mini-backtest

Not run: too few events.

_Run time 337 s._
