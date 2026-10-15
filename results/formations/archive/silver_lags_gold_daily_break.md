# silver_lags_gold_daily_break · NEEDS_MORE_DATA

Silver catches up after gold breaks its daily band alone (flow). Claim: with the detected side, 1.5 ATR within 30 bars.
Tracks: XAGUSD × H4. Tested 2026-10-15, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** needs_more_data: 91 events < 100

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.5 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 91 | 91 | +0.155 | [-0.063, +0.374] | 0.2410 |
| high | 41 | 41 | +0.224 | [-0.108, +0.556] | 0.2631 |
| low | 21 | 21 | -0.038 | [-0.503, +0.428] | 0.8905 |
| mid | 29 | 29 | +0.198 | [-0.208, +0.604] | 0.4139 |
| long | 65 | 65 | +0.182 | [-0.078, +0.441] | 0.2470 |
| short | 26 | 26 | +0.089 | [-0.339, +0.517] | 0.7257 |
| 1st half | 45 | 45 | +0.063 | [-0.252, +0.378] | 0.7383 |
| 2nd half | 46 | 46 | +0.245 | [-0.066, +0.557] | 0.1928 |
| XAGUSD@H4 | 91 | 91 | +0.155 | [-0.063, +0.374] | 0.2410 |

Target before stop: 46% of events vs 40% baseline (excess +0.062, 90% CI [-0.025, +0.150]).
FDR: p 0.2410, BH q - over 560 tests (every formation ever tested, the untested at p = 1).
Detected on 200 bars of 17134; 91 events after the no-overlap rule.

## Mini-backtest

Not run: too few events.

_Run time 7 s._
