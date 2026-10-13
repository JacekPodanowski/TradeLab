# disc_btcusd_h1_252699_up04 · REJECTED

A steady rise of 2.9 ATR over 12 bars, before a 2-ATR move up within 6 bars (BTCUSD H1) (continuation). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: BTCUSD × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.03 R, 90% CI top +0.08 < 0.1; as a trade -0.18R after costs on 2266

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 1836 | 1337 | +0.032 | [-0.016, +0.079] | 0.2714 |
| high | 696 | 531 | +0.010 | [-0.065, +0.084] | 0.8282 |
| low | 596 | 466 | +0.073 | [-0.010, +0.155] | 0.1479 |
| mid | 544 | 431 | +0.015 | [-0.076, +0.107] | 0.7859 |
| long | 1836 | 1337 | +0.032 | [-0.016, +0.079] | 0.2714 |
| 1st half | 918 | 669 | +0.024 | [-0.046, +0.093] | 0.5785 |
| 2nd half | 918 | 668 | +0.040 | [-0.025, +0.105] | 0.3096 |
| BTCUSD@H1 | 1836 | 1337 | +0.032 | [-0.016, +0.079] | 0.2714 |

Target before stop: 21% of events vs 16% baseline (excess +0.046, 90% CI [+0.031, +0.062]).
FDR: p 0.2714, BH q 0.7147 over 341 tests (every formation ever tested, the untested at p = 1).
Detected on 6115 bars of 59557; 1836 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 2266 trades, E -0.178R, 90% CI [-0.217, -0.139], PF 0.69, total -403.5R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| BTCUSD@H1 | 2266 | -403.5 | 0.69 | 6 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |

_Run time 5 s._
