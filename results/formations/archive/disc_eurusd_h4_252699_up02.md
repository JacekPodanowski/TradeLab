# disc_eurusd_h4_252699_up02 · REJECTED

A steady rise of 1.5 ATR over 12 bars, before a 2-ATR move up within 6 bars (EURUSD H4) (continuation). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: EURUSD × H4. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.03 R, 90% CI top +0.09 < 0.1; as a trade -0.05R after costs on 1718

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 1083 | 1083 | +0.031 | [-0.030, +0.093] | 0.4032 |
| high | 277 | 277 | -0.016 | [-0.135, +0.104] | 0.8294 |
| low | 465 | 465 | +0.025 | [-0.071, +0.120] | 0.6696 |
| mid | 341 | 341 | +0.079 | [-0.033, +0.190] | 0.2447 |
| long | 1083 | 1083 | +0.031 | [-0.030, +0.093] | 0.4032 |
| 1st half | 541 | 541 | +0.079 | [-0.009, +0.167] | 0.1385 |
| 2nd half | 542 | 542 | -0.016 | [-0.103, +0.070] | 0.7555 |
| EURUSD@H4 | 1083 | 1083 | +0.031 | [-0.030, +0.093] | 0.4032 |

Target before stop: 22% of events vs 20% baseline (excess +0.012, 90% CI [-0.008, +0.033]).
FDR: p 0.4032, BH q 0.8339 over 365 tests (every formation ever tested, the untested at p = 1).
Detected on 4886 bars of 17259; 1083 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 1718 trades, E -0.047R, 90% CI [-0.095, +0.000], PF 0.92, total -81.3R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| EURUSD@H4 | 1718 | -81.3 | 0.917 | 5 | ok |

_Run time 5 s._
