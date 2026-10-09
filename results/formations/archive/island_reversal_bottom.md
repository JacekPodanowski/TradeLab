# island_reversal_bottom · NEEDS_MORE_DATA

Island reversal bottom (one-bar island after a downtrend) (reversal). Claim: with the detected side, 1.0 ATR within 24 bars.
Tracks: NAS100, US500, GER40 × H1. Tested 2026-10-09, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** needs_more_data: 4 events < 100

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 4 | 4 | +0.940 | [+0.905, +0.974] | 0.0000 |
| high | 3 | 3 | +0.954 | [+0.947, +0.961] | 0.0000 |
| mid | 1 | 1 | +0.896 | - | - |
| long | 4 | 4 | +0.940 | [+0.905, +0.974] | 0.0000 |
| 1st half | 2 | 2 | +0.923 | [+0.753, +1.093] | 0.0186 |
| 2nd half | 2 | 2 | +0.956 | [+0.947, +0.965] | 0.0010 |
| GER40@H1 | 2 | 2 | +0.956 | [+0.947, +0.965] | 0.0010 |
| NAS100@H1 | 2 | 2 | +0.923 | [+0.753, +1.093] | 0.0186 |

Target before stop: 100% of events vs 53% baseline (excess +0.470, 90% CI [+0.453, +0.488]).
FDR: p 0.0000, BH q - over 164 tests (every formation ever tested, the untested at p = 1).
Detected on 4 bars of 191391; 4 events after the no-overlap rule.

## Mini-backtest

Not run: too few events.

_Run time 35 s._
