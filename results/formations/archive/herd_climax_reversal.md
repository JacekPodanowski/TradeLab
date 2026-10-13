# herd_climax_reversal · NEEDS_MORE_DATA

A one-day panic drop (climax) rebounds (reversal). Claim: with the detected side, 0.5 ATR within 5d.
Tracks: NAS100, US500, GER40, XAUUSD, XAGUSD, XTIUSD, EURUSD, GBPUSD, USDJPY, AUDUSD, USDCAD × H4. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** needs_more_data: 39 events < 100

**Claim warning:** random bars reach the 0.5-ATR target first 63% of the time (> 60%): a wider target makes it a real claim.

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 0.5 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 39 | 23 | +0.123 | [-0.054, +0.300] | 0.2451 |
| high | 30 | 18 | +0.072 | [-0.145, +0.289] | 0.5718 |
| low | 1 | 1 | +0.437 | - | - |
| mid | 8 | 7 | +0.275 | [-0.107, +0.657] | 0.2118 |
| long | 39 | 23 | +0.123 | [-0.054, +0.300] | 0.2451 |
| 1st half | 19 | 12 | +0.076 | [-0.236, +0.388] | 0.6690 |
| 2nd half | 20 | 11 | +0.167 | [-0.053, +0.387] | 0.1983 |
| AUDUSD@H4 | 1 | 1 | +0.457 | - | - |
| EURUSD@H4 | 1 | 1 | +0.497 | - | - |
| GBPUSD@H4 | 2 | 2 | -1.001 | [-1.001, -1.001] | 0.0000 |
| GER40@H4 | 5 | 5 | +0.477 | [+0.458, +0.497] | 0.0000 |
| NAS100@H4 | 8 | 8 | +0.097 | [-0.366, +0.560] | 0.7037 |
| US500@H4 | 10 | 10 | +0.329 | [+0.054, +0.603] | 0.0556 |
| USDJPY@H4 | 3 | 3 | -0.545 | [-2.021, +0.931] | 0.3936 |
| XAGUSD@H4 | 3 | 3 | +0.398 | [+0.398, +0.398] | 0.0000 |
| XAUUSD@H4 | 4 | 4 | -0.304 | [-1.350, +0.741] | 0.5425 |
| XTIUSD@H4 | 2 | 2 | +0.526 | [+0.526, +0.526] | 0.0000 |

Target before stop: 77% of events vs 63% baseline (excess +0.141, 90% CI [+0.023, +0.259]).
FDR: p 0.2451, BH q - over 486 tests (every formation ever tested, the untested at p = 1).
Detected on 40 bars of 185093; 39 events after the no-overlap rule.

## Mini-backtest

Not run: too few events.

_Run time 28 s._
