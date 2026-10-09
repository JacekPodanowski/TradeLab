# btc_expiry_reversal · REJECTED

BTC rebound after the fall into the 08:00 UTC option expiry (timing). Claim: with the detected side, 1.0 ATR within 24 bars.
Tracks: BTCUSD × M5. Tested 2026-10-09, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: doesn't pay: excess +0.06 R (q 0.246), but as a trade -0.46R after costs, 90% CI top -0.42 < 0 on 1122

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 1122 | 1122 | +0.059 | [+0.010, +0.108] | 0.0492 |
| high | 402 | 402 | +0.053 | [-0.029, +0.135] | 0.2883 |
| low | 411 | 411 | +0.059 | [-0.022, +0.141] | 0.2298 |
| mid | 309 | 309 | +0.065 | [-0.029, +0.159] | 0.2535 |
| long | 1122 | 1122 | +0.059 | [+0.010, +0.108] | 0.0492 |
| 1st half | 561 | 561 | +0.003 | [-0.067, +0.072] | 0.9453 |
| 2nd half | 561 | 561 | +0.114 | [+0.045, +0.184] | 0.0067 |
| BTCUSD@M5 | 1122 | 1122 | +0.059 | [+0.010, +0.108] | 0.0492 |

Target before stop: 52% of events vs 49% baseline (excess +0.028, 90% CI [+0.004, +0.053]).
FDR: p 0.0492, BH q 0.2458 over 156 tests (every formation ever tested, the untested at p = 1).
Detected on 1122 bars of 710265; 1122 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 1122 trades, E -0.458R, 90% CI [-0.495, -0.422], PF 0.26, total -514.3R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| BTCUSD@M5 | 1122 | -514.3 | 0.26 | 0 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |

_Run time 16 s._
