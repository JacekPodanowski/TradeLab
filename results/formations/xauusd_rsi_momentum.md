# xauusd_rsi_momentum · NEEDS_MORE_DATA

Gold RSI(14) high-band momentum continuation (continuation). Claim: with the detected side, 1.0 ATR within 24 bars.
Tracks: XAUUSD × H1. Tested 2026-10-12, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** needs_more_data: inconclusive: excess +0.08 R, q 0.303; as a trade -0.03R after costs on 1009

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 583 | 583 | +0.075 | [+0.007, +0.143] | 0.0695 |
| high | 208 | 208 | +0.102 | [-0.012, +0.216] | 0.1409 |
| low | 184 | 184 | +0.027 | [-0.095, +0.150] | 0.7105 |
| mid | 191 | 191 | +0.091 | [-0.027, +0.210] | 0.2052 |
| long | 583 | 583 | +0.075 | [+0.007, +0.143] | 0.0695 |
| 1st half | 291 | 291 | +0.074 | [-0.022, +0.171] | 0.2055 |
| 2nd half | 292 | 292 | +0.076 | [-0.020, +0.172] | 0.1944 |
| XAUUSD@H1 | 583 | 583 | +0.075 | [+0.007, +0.143] | 0.0695 |

Target before stop: 55% of events vs 51% baseline (excess +0.037, 90% CI [+0.003, +0.071]).
FDR: p 0.0695, BH q 0.3032 over 253 tests (every formation ever tested, the untested at p = 1).
Detected on 1114 bars of 65510; 583 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 1009 trades, E -0.033R, 90% CI [-0.084, +0.017], PF 0.93, total -33.4R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@H1 | 1009 | -33.4 | 0.933 | 1 | ok |

_Run time 6 s._
