# island_reversal_top · NEEDS_MORE_DATA

Island reversal top (one-bar island after an uptrend) (reversal). Claim: with the detected side, 1.0 ATR within 24 bars.
Tracks: NAS100, US500, GER40 × H1. Tested 2026-10-09, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** needs_more_data: 6 events < 100

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 6 | 6 | +0.042 | [-0.836, +0.920] | 0.9268 |
| high | 2 | 2 | +0.046 | [-6.267, +6.360] | 0.9705 |
| low | 2 | 2 | +1.001 | [+0.975, +1.027] | 0.0026 |
| mid | 2 | 2 | -0.921 | [-1.010, -0.833] | 0.0097 |
| short | 6 | 6 | +0.042 | [-0.836, +0.920] | 0.9268 |
| 1st half | 3 | 3 | -0.282 | [-2.149, +1.586] | 0.7025 |
| 2nd half | 3 | 3 | +0.366 | [-1.561, +2.293] | 0.6349 |
| GER40@H1 | 5 | 5 | +0.238 | [-0.779, +1.254] | 0.6446 |
| US500@H1 | 1 | 1 | -0.935 | - | - |

Target before stop: 50% of events vs 48% baseline (excess +0.020, 90% CI [-0.418, +0.459]).
FDR: p 0.9268, BH q - over 163 tests (every formation ever tested, the untested at p = 1).
Detected on 6 bars of 191391; 6 events after the no-overlap rule.

## Mini-backtest

Not run: too few events.

_Run time 35 s._
