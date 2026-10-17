# gold_r5_last_half_hour_momentum · REJECTED

Gold last-half-hour momentum after a strong 5th half-hour (continuation). Claim: with the detected side, 1.0 ATR within 1 bars.
Tracks: XAUUSD × M30. Tested 2026-10-17, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.02 R, 90% CI top +0.03 < 0.1; as a trade -0.09R after costs on 2496

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 2497 | 2497 | +0.017 | [+0.002, +0.032] | 0.0676 |
| high | 878 | 878 | +0.030 | [+0.002, +0.057] | 0.0738 |
| low | 858 | 858 | +0.011 | [-0.012, +0.034] | 0.4215 |
| mid | 761 | 761 | +0.008 | [-0.020, +0.036] | 0.6364 |
| long | 1258 | 1258 | +0.006 | [-0.016, +0.028] | 0.6522 |
| short | 1239 | 1239 | +0.028 | [+0.007, +0.049] | 0.0291 |
| 1st half | 1248 | 1248 | -0.003 | [-0.024, +0.019] | 0.8468 |
| 2nd half | 1249 | 1249 | +0.036 | [+0.015, +0.057] | 0.0049 |
| XAUUSD@M30 | 2497 | 2497 | +0.017 | [+0.002, +0.032] | 0.0676 |

Target before stop: 5% of events vs 5% baseline (excess +0.008, 90% CI [+0.001, +0.015]).
FDR: p 0.0676, BH q 0.3453 over 583 tests (every formation ever tested, the untested at p = 1).
Detected on 2497 bars of 130966; 2497 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 2496 trades, E -0.090R, 90% CI [-0.105, -0.075], PF 0.60, total -223.8R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@M30 | 2496 | -223.8 | 0.6 | 1 | ok |

_Run time 5 s._
