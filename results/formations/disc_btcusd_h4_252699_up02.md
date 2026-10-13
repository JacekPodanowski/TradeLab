# disc_btcusd_h4_252699_up02 · REJECTED

A steady rise of 2.4 ATR over 12 bars, before a 2-ATR move up within 6 bars (BTCUSD H4) (continuation). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: BTCUSD × H4. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: doesn't pay: excess +0.04 R (q 0.757), but as a trade -0.11R after costs, 90% CI top -0.06 < 0 on 1467

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 1063 | 1063 | +0.041 | [-0.022, +0.104] | 0.2859 |
| high | 390 | 390 | -0.059 | [-0.155, +0.037] | 0.3141 |
| low | 404 | 404 | +0.153 | [+0.044, +0.262] | 0.0213 |
| mid | 269 | 269 | +0.017 | [-0.108, +0.141] | 0.8234 |
| long | 1063 | 1063 | +0.041 | [-0.022, +0.104] | 0.2859 |
| 1st half | 531 | 531 | +0.084 | [-0.006, +0.175] | 0.1249 |
| 2nd half | 532 | 532 | -0.003 | [-0.090, +0.085] | 0.9576 |
| BTCUSD@H4 | 1063 | 1063 | +0.041 | [-0.022, +0.104] | 0.2859 |

Target before stop: 21% of events vs 19% baseline (excess +0.021, 90% CI [+0.000, +0.041]).
FDR: p 0.2859, BH q 0.7571 over 377 tests (every formation ever tested, the untested at p = 1).
Detected on 4836 bars of 15282; 1063 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 1467 trades, E -0.112R, 90% CI [-0.164, -0.061], PF 0.81, total -164.9R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| BTCUSD@H4 | 1467 | -164.9 | 0.805 | 1 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |

_Run time 6 s._
