# liquidity_sweep_bos · NEEDS_MORE_DATA

Liquidity sweep then break of structure (ICT-style) (reversal). Claim: with the detected side, 1.0 ATR within 20 bars.
Tracks: NAS100, XAUUSD, EURUSD × M5. Tested 2026-10-09, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** needs_more_data: 93 events < 100

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 93 | 93 | -0.095 | [-0.267, +0.077] | 0.3611 |
| high | 45 | 45 | -0.062 | [-0.313, +0.189] | 0.6800 |
| low | 24 | 24 | -0.165 | [-0.517, +0.188] | 0.4314 |
| mid | 24 | 24 | -0.087 | [-0.445, +0.270] | 0.6796 |
| long | 42 | 42 | -0.151 | [-0.409, +0.107] | 0.3310 |
| short | 51 | 51 | -0.049 | [-0.287, +0.188] | 0.7297 |
| 1st half | 46 | 46 | -0.000 | [-0.250, +0.250] | 0.9993 |
| 2nd half | 47 | 47 | -0.188 | [-0.431, +0.055] | 0.1996 |
| EURUSD@M5 | 24 | 24 | -0.492 | [-0.797, -0.186] | 0.0112 |
| NAS100@M5 | 44 | 44 | +0.223 | [-0.029, +0.474] | 0.1436 |
| XAUUSD@M5 | 25 | 25 | -0.273 | [-0.609, +0.062] | 0.1756 |

Target before stop: 45% of events vs 50% baseline (excess -0.047, 90% CI [-0.133, +0.039]).
FDR: p 0.3611, BH q - over 152 tests (every formation ever tested, the untested at p = 1).
Detected on 93 bars of 2382368; 93 events after the no-overlap rule.

## Mini-backtest

Not run: too few events.

_Run time 28 s._
