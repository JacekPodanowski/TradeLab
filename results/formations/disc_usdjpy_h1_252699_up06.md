# disc_usdjpy_h1_252699_up06 · NEEDS_MORE_DATA

A steady rise of 3.6 ATR over 12 bars, before a 2-ATR move up within 6 bars (USDJPY H1) (continuation). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: USDJPY × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** needs_more_data: inconclusive: excess +0.06 R, q 0.284; as a trade -0.04R after costs on 1522

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 1226 | 1025 | +0.065 | [+0.009, +0.121] | 0.0571 |
| high | 390 | 342 | +0.000 | [-0.095, +0.095] | 0.9990 |
| low | 474 | 414 | +0.093 | [-0.003, +0.188] | 0.1105 |
| mid | 362 | 323 | +0.098 | [-0.004, +0.200] | 0.1126 |
| long | 1226 | 1025 | +0.065 | [+0.009, +0.121] | 0.0571 |
| 1st half | 613 | 522 | +0.079 | [+0.000, +0.158] | 0.0995 |
| 2nd half | 613 | 503 | +0.051 | [-0.029, +0.132] | 0.2963 |
| USDJPY@H1 | 1226 | 1025 | +0.065 | [+0.009, +0.121] | 0.0571 |

Target before stop: 21% of events vs 18% baseline (excess +0.029, 90% CI [+0.010, +0.047]).
FDR: p 0.0571, BH q 0.2840 over 329 tests (every formation ever tested, the untested at p = 1).
Detected on 3564 bars of 68978; 1226 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 1522 trades, E -0.043R, 90% CI [-0.092, +0.007], PF 0.92, total -64.8R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| USDJPY@H1 | 1522 | -64.8 | 0.924 | 3 | ok |

_Run time 5 s._
