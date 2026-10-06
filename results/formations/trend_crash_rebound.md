# trend_crash_rebound · NEEDS_MORE_DATA

A fall with a volatility spike rebounds (trend followers' crash) (reversal). Claim: with the detected side, 1.0 ATR within 8d.
Tracks: NAS100, XAUUSD, XTIUSD, EURUSD, GBPUSD, USDJPY × H4. Tested 2026-10-06, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** needs_more_data: 71 events < 100

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 71 | 63 | +0.089 | [-0.091, +0.268] | 0.4124 |
| high | 70 | 62 | +0.105 | [-0.075, +0.285] | 0.3346 |
| mid | 1 | 1 | -1.037 | - | - |
| long | 71 | 63 | +0.089 | [-0.091, +0.268] | 0.4124 |
| 1st half | 35 | 30 | -0.081 | [-0.341, +0.179] | 0.6009 |
| 2nd half | 36 | 33 | +0.254 | [-0.001, +0.508] | 0.1012 |
| EURUSD@H4 | 6 | 6 | +0.258 | [-0.554, +1.070] | 0.5509 |
| GBPUSD@H4 | 10 | 10 | -0.076 | [-0.660, +0.508] | 0.8159 |
| NAS100@H4 | 28 | 28 | +0.118 | [-0.202, +0.438] | 0.5356 |
| USDJPY@H4 | 14 | 14 | -0.168 | [-0.640, +0.304] | 0.5398 |
| XAUUSD@H4 | 2 | 2 | +0.899 | [+0.899, +0.899] | 0.0000 |
| XTIUSD@H4 | 11 | 11 | +0.252 | [-0.271, +0.775] | 0.4034 |

Target before stop: 54% of events vs 47% baseline (excess +0.068, 90% CI [-0.024, +0.160]).
FDR: p 0.4124, BH q - over 123 tests (every formation ever tested, the untested at p = 1).
Detected on 249 bars of 100426; 71 events after the no-overlap rule.

## Mini-backtest

Not run: too few events.

_Run time 43 s._
