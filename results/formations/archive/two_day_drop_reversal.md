# two_day_drop_reversal · NEEDS_MORE_DATA

Two-day drop reversal in an uptrend (reversal). Claim: with the detected side, 1.0 ATR within 6 bars.
Tracks: NAS100, US500 × H4. Tested 2026-11-11, period 2016-05 .. 2026-05 (the 6-month holdout untouched).

**Verdict:** needs_more_data: 33 events < 100

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 33 | 27 | -0.228 | [-0.509, +0.054] | 0.1796 |
| high | 17 | 16 | -0.186 | [-0.630, +0.258] | 0.4736 |
| low | 10 | 6 | -0.489 | [-1.034, +0.056] | 0.1303 |
| mid | 6 | 5 | +0.090 | [-0.591, +0.772] | 0.7914 |
| long | 33 | 27 | -0.228 | [-0.509, +0.054] | 0.1796 |
| 1st half | 16 | 13 | -0.053 | [-0.418, +0.313] | 0.8021 |
| 2nd half | 17 | 14 | -0.392 | [-0.827, +0.042] | 0.1336 |
| NAS100@H4 | 22 | 22 | -0.174 | [-0.533, +0.185] | 0.4140 |
| US500@H4 | 11 | 11 | -0.335 | [-0.875, +0.204] | 0.2864 |

Target before stop: 36% of events vs 47% baseline (excess -0.107, 90% CI [-0.255, +0.041]).
FDR: p 0.1796, BH q - over 679 tests (every formation ever tested, the untested at p = 1).
Detected on 41 bars of 34776; 33 events after the no-overlap rule.

## Mini-backtest

Not run: too few events.

_Run time 1 s._
