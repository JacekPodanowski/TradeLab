# cp_rising_wedge · NEEDS_MORE_DATA

Rising wedge breakdown (chart-pattern catalogue, #56) (reversal). Claim: with the detected side, 1.0 ATR within 1d.
Tracks: XAUUSD, NAS100, EURUSD, GBPUSD, USDJPY, BTCUSD, XTIUSD, US500, GER40 × H1, H4. Tested 2026-10-09, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** needs_more_data: 91 events < 100

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 91 | 83 | -0.046 | [-0.227, +0.135] | 0.6736 |
| high | 24 | 22 | +0.230 | [-0.121, +0.580] | 0.2723 |
| low | 46 | 43 | -0.157 | [-0.418, +0.105] | 0.3196 |
| mid | 21 | 21 | -0.119 | [-0.501, +0.264] | 0.5990 |
| short | 91 | 83 | -0.046 | [-0.227, +0.135] | 0.6736 |
| 1st half | 45 | 40 | +0.084 | [-0.179, +0.347] | 0.5942 |
| 2nd half | 46 | 43 | -0.173 | [-0.434, +0.088] | 0.2706 |
| BTCUSD@H1 | 11 | 11 | +0.198 | [-0.328, +0.723] | 0.5108 |
| BTCUSD@H4 | 1 | 1 | -1.050 | - | - |
| EURUSD@H1 | 5 | 5 | -0.586 | [-1.437, +0.266] | 0.2163 |
| EURUSD@H4 | 2 | 2 | +1.030 | [+0.831, +1.229] | 0.0195 |
| GBPUSD@H1 | 7 | 7 | -0.129 | [-0.912, +0.653] | 0.7590 |
| GER40@H1 | 9 | 9 | -0.300 | [-0.925, +0.325] | 0.3983 |
| GER40@H4 | 4 | 4 | +0.028 | [-1.355, +1.412] | 0.9648 |
| NAS100@H1 | 12 | 12 | +0.046 | [-0.496, +0.588] | 0.8823 |
| NAS100@H4 | 2 | 2 | -0.978 | [-1.013, -0.943] | 0.0036 |
| US500@H1 | 9 | 9 | +0.156 | [-0.492, +0.803] | 0.6671 |
| US500@H4 | 3 | 3 | -0.349 | [-2.324, +1.626] | 0.6573 |
| USDJPY@H1 | 13 | 13 | -0.063 | [-0.572, +0.445] | 0.8284 |
| XAUUSD@H1 | 6 | 6 | -0.669 | [-1.325, -0.014] | 0.0948 |
| XAUUSD@H4 | 3 | 3 | +1.024 | [+0.972, +1.076] | 0.0003 |
| XTIUSD@H1 | 4 | 4 | +0.467 | [-0.738, +1.673] | 0.4288 |

Target before stop: 46% of events vs 47% baseline (excess -0.010, 90% CI [-0.102, +0.082]).
FDR: p 0.6736, BH q - over 195 tests (every formation ever tested, the untested at p = 1).
Detected on 93 bars of 721882; 91 events after the no-overlap rule.

## Mini-backtest

Not run: too few events.

_Run time 406 s._
