# xauusd_friday_anomaly · REJECTED

Gold Friday-session positive drift (timing). Claim: with the detected side, 1.0 ATR within 6 bars.
Tracks: XAUUSD × H4. Tested 2026-10-09, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.02 R, 90% CI top +0.09 < 0.1; as a trade -0.01R after costs on 511

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 438 | 438 | +0.016 | [-0.060, +0.092] | 0.7359 |
| high | 151 | 151 | +0.072 | [-0.057, +0.200] | 0.3569 |
| low | 167 | 167 | -0.017 | [-0.143, +0.108] | 0.8187 |
| mid | 120 | 120 | -0.009 | [-0.155, +0.136] | 0.9172 |
| long | 438 | 438 | +0.016 | [-0.060, +0.092] | 0.7359 |
| 1st half | 219 | 219 | -0.029 | [-0.137, +0.079] | 0.6574 |
| 2nd half | 219 | 219 | +0.060 | [-0.047, +0.168] | 0.3553 |
| XAUUSD@H4 | 438 | 438 | +0.016 | [-0.060, +0.092] | 0.7359 |

Target before stop: 51% of events vs 48% baseline (excess +0.028, 90% CI [-0.012, +0.067]).
FDR: p 0.7359, BH q 0.9395 over 203 tests (every formation ever tested, the untested at p = 1).
Detected on 438 bars of 17140; 438 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 511 trades, E -0.015R, 90% CI [-0.077, +0.047], PF 0.96, total -7.6R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@H4 | 511 | -7.6 | 0.964 | 2 | ok |

_Run time 22 s._
