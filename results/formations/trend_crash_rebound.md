# trend_crash_rebound · NEEDS_MORE_DATA

A fall with a volatility spike rebounds (trend followers' crash) (reversal). Claim: with the detected side, 1.0 ATR within 8d.
Tracks: NAS100, XAUUSD, XTIUSD, EURUSD, GBPUSD, USDJPY × H4. Tested 2026-10-06, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** needs_more_data: 70 events < 100

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 70 | 63 | +0.078 | [-0.104, +0.260] | 0.4760 |
| high | 69 | 62 | +0.094 | [-0.088, +0.277] | 0.3916 |
| mid | 1 | 1 | -1.037 | - | - |
| long | 70 | 63 | +0.078 | [-0.104, +0.260] | 0.4760 |
| 1st half | 35 | 31 | -0.092 | [-0.347, +0.164] | 0.5481 |
| 2nd half | 35 | 32 | +0.248 | [-0.014, +0.510] | 0.1190 |
| EURUSD@H4 | 6 | 6 | +0.263 | [-0.549, +1.075] | 0.5431 |
| GBPUSD@H4 | 10 | 10 | -0.076 | [-0.660, +0.508] | 0.8159 |
| NAS100@H4 | 27 | 27 | +0.089 | [-0.240, +0.418] | 0.6486 |
| USDJPY@H4 | 14 | 14 | -0.165 | [-0.637, +0.307] | 0.5459 |
| XAUUSD@H4 | 2 | 2 | +0.899 | [+0.899, +0.899] | 0.0000 |
| XTIUSD@H4 | 11 | 11 | +0.252 | [-0.271, +0.775] | 0.4034 |

Target before stop: 53% of events vs 47% baseline (excess +0.062, 90% CI [-0.030, +0.155]).
FDR: p 0.4760, BH q - over 102 tests (every formation ever tested, the untested at p = 1).
Detected on 247 bars of 97729; 70 events after the no-overlap rule.

## Mini-backtest

Not run: too few events.

_Run time 105 s._
