# fear_index_extreme_fear_rebound · NEEDS_MORE_DATA

US stocks rise in the month after CNN's fear index closes in extreme fear (timing). Claim: with the detected side, 2.0 ATR within 28d.
Tracks: US500, NAS100 × H4. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** needs_more_data: 38 events < 100

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 38 | 19 | +0.234 | [-0.311, +0.779] | 0.4662 |
| high | 25 | 15 | +0.263 | [-0.439, +0.965] | 0.5199 |
| low | 4 | 3 | +0.210 | [-1.687, +2.107] | 0.7772 |
| mid | 9 | 7 | +0.164 | [-1.104, +1.432] | 0.8102 |
| long | 38 | 19 | +0.234 | [-0.311, +0.779] | 0.4662 |
| 1st half | 18 | 9 | +0.471 | [-0.396, +1.338] | 0.3421 |
| 2nd half | 20 | 10 | +0.021 | [-0.780, +0.822] | 0.9628 |
| NAS100@H4 | 19 | 19 | +0.383 | [-0.231, +0.997] | 0.2937 |
| US500@H4 | 19 | 19 | +0.085 | [-0.520, +0.690] | 0.8104 |

Target before stop: 47% of events vs 38% baseline (excess +0.097, 90% CI [-0.083, +0.278]).
FDR: p 0.4662, BH q - over 527 tests (every formation ever tested, the untested at p = 1).
Detected on 336 bars of 34177; 38 events after the no-overlap rule.

## Mini-backtest

Not run: too few events.

_Run time 5 s._
