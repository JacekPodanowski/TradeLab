# trend_crash_rebound_wide · NEEDS_MORE_DATA

A fall with a volatility spike rebounds (trend followers' crash) (widened) (reversal). Claim: with the detected side, 1.0 ATR within 8d.
Tracks: NAS100, XAUUSD, XTIUSD, EURUSD, GBPUSD, USDJPY, BTCUSD, US500 × H4. Tested 2026-10-06, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** needs_more_data: 84 events < 100

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 84 | 70 | +0.083 | [-0.090, +0.255] | 0.4275 |
| high | 82 | 68 | +0.110 | [-0.063, +0.284] | 0.2920 |
| mid | 2 | 2 | -1.054 | [-1.160, -0.948] | 0.0102 |
| long | 84 | 70 | +0.083 | [-0.090, +0.255] | 0.4275 |
| 1st half | 42 | 33 | -0.078 | [-0.347, +0.191] | 0.6277 |
| 2nd half | 42 | 37 | +0.243 | [+0.015, +0.472] | 0.0810 |
| EURUSD@H4 | 6 | 6 | +0.258 | [-0.554, +1.070] | 0.5509 |
| GBPUSD@H4 | 10 | 10 | -0.076 | [-0.660, +0.508] | 0.8159 |
| NAS100@H4 | 28 | 28 | +0.118 | [-0.202, +0.438] | 0.5356 |
| US500@H4 | 13 | 13 | +0.049 | [-0.436, +0.534] | 0.8595 |
| USDJPY@H4 | 14 | 14 | -0.168 | [-0.640, +0.304] | 0.5398 |
| XAUUSD@H4 | 2 | 2 | +0.899 | [+0.899, +0.899] | 0.0000 |
| XTIUSD@H4 | 11 | 11 | +0.252 | [-0.271, +0.775] | 0.4034 |

Target before stop: 54% of events vs 47% baseline (excess +0.068, 90% CI [-0.021, +0.157]).
FDR: p 0.4275, BH q - over 133 tests (every formation ever tested, the untested at p = 1).
Detected on 300 bars of 121623; 84 events after the no-overlap rule.

## Mini-backtest

Not run: too few events.

_Run time 72 s._
