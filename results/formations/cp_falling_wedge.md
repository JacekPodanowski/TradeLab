# cp_falling_wedge · NEEDS_MORE_DATA

Falling wedge breakout (chart-pattern catalogue, #57) (reversal). Claim: with the detected side, 1.0 ATR within 1d.
Tracks: XAUUSD, NAS100, EURUSD, GBPUSD, USDJPY, BTCUSD, XTIUSD, US500, GER40 × H1, H4. Tested 2026-10-09, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** needs_more_data: 42 events < 100

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 42 | 41 | +0.020 | [-0.245, +0.285] | 0.9003 |
| high | 18 | 17 | +0.218 | [-0.211, +0.647] | 0.3881 |
| low | 13 | 13 | -0.246 | [-0.739, +0.247] | 0.3914 |
| mid | 11 | 11 | +0.010 | [-0.535, +0.555] | 0.9748 |
| long | 42 | 41 | +0.020 | [-0.245, +0.285] | 0.9003 |
| 1st half | 21 | 21 | -0.273 | [-0.636, +0.089] | 0.2086 |
| 2nd half | 21 | 20 | +0.313 | [-0.060, +0.686] | 0.1628 |
| BTCUSD@H1 | 3 | 3 | +0.360 | [-1.549, +2.269] | 0.6371 |
| BTCUSD@H4 | 1 | 1 | +0.241 | - | - |
| EURUSD@H1 | 6 | 6 | -0.661 | [-1.352, +0.030] | 0.1118 |
| EURUSD@H4 | 3 | 3 | -1.013 | [-1.124, -0.903] | 0.0014 |
| GBPUSD@H1 | 7 | 7 | +0.131 | [-0.658, +0.921] | 0.7575 |
| GBPUSD@H4 | 3 | 3 | -0.344 | [-2.148, +1.460] | 0.6336 |
| GER40@H1 | 1 | 1 | +1.009 | - | - |
| NAS100@H1 | 2 | 2 | -1.027 | [-1.208, -0.846] | 0.0178 |
| US500@H1 | 2 | 2 | -0.042 | [-6.331, +6.248] | 0.9735 |
| USDJPY@H1 | 4 | 4 | -0.015 | [-1.381, +1.351] | 0.9807 |
| XAUUSD@H1 | 3 | 3 | +1.023 | [+0.968, +1.078] | 0.0003 |
| XAUUSD@H4 | 4 | 4 | +0.433 | [-0.685, +1.551] | 0.4292 |
| XTIUSD@H1 | 2 | 2 | +1.034 | [+1.005, +1.063] | 0.0028 |
| XTIUSD@H4 | 1 | 1 | +0.952 | - | - |

Target before stop: 50% of events vs 48% baseline (excess +0.020, 90% CI [-0.116, +0.156]).
FDR: p 0.9003, BH q - over 190 tests (every formation ever tested, the untested at p = 1).
Detected on 43 bars of 721882; 42 events after the no-overlap rule.

## Mini-backtest

Not run: too few events.

_Run time 421 s._
