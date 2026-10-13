# disc_eurusd_h1_252699_up06 · REJECTED

A steady fall of 3.6 ATR over 12 bars, before a 2-ATR move up within 6 bars (EURUSD H1) (reversal). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: EURUSD × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: doesn't pay: excess +0.04 R (q 0.721), but as a trade -0.12R after costs, 90% CI top -0.06 < 0 on 1313

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 865 | 813 | +0.042 | [-0.026, +0.110] | 0.3132 |
| high | 311 | 295 | -0.035 | [-0.143, +0.074] | 0.5958 |
| low | 292 | 276 | +0.111 | [-0.014, +0.236] | 0.1441 |
| mid | 262 | 257 | +0.055 | [-0.068, +0.178] | 0.4601 |
| long | 865 | 813 | +0.042 | [-0.026, +0.110] | 0.3132 |
| 1st half | 432 | 403 | -0.059 | [-0.150, +0.032] | 0.2880 |
| 2nd half | 433 | 410 | +0.142 | [+0.041, +0.242] | 0.0203 |
| EURUSD@H1 | 865 | 813 | +0.042 | [-0.026, +0.110] | 0.3132 |

Target before stop: 22% of events vs 20% baseline (excess +0.015, 90% CI [-0.007, +0.038]).
FDR: p 0.3132, BH q 0.7213 over 301 tests (every formation ever tested, the untested at p = 1).
Detected on 2014 bars of 68978; 865 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 1313 trades, E -0.117R, 90% CI [-0.172, -0.063], PF 0.80, total -154.0R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| EURUSD@H1 | 1313 | -154.0 | 0.803 | 0 | ok |

_Run time 4 s._
