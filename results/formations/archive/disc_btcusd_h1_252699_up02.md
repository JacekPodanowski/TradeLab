# disc_btcusd_h1_252699_up02 · REJECTED

A tight range (1.2 ATR high to low) over 12 bars, before a 2-ATR move up within 6 bars (BTCUSD H1) (breakout). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: BTCUSD × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.02 R, 90% CI top +0.06 < 0.1; as a trade -0.24R after costs on 4067

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 3346 | 1968 | +0.022 | [-0.014, +0.057] | 0.3138 |
| high | 1161 | 755 | +0.011 | [-0.045, +0.066] | 0.7548 |
| low | 1292 | 819 | +0.022 | [-0.036, +0.080] | 0.5374 |
| mid | 893 | 638 | +0.036 | [-0.035, +0.108] | 0.4031 |
| long | 3346 | 1968 | +0.022 | [-0.014, +0.057] | 0.3138 |
| 1st half | 1673 | 962 | +0.015 | [-0.037, +0.068] | 0.6310 |
| 2nd half | 1673 | 1007 | +0.028 | [-0.020, +0.076] | 0.3312 |
| BTCUSD@H1 | 3346 | 1968 | +0.022 | [-0.014, +0.057] | 0.3138 |

Target before stop: 19% of events vs 16% baseline (excess +0.026, 90% CI [+0.015, +0.038]).
FDR: p 0.3138, BH q 0.7546 over 341 tests (every formation ever tested, the untested at p = 1).
Detected on 12231 bars of 59557; 3346 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 4067 trades, E -0.240R, 90% CI [-0.269, -0.211], PF 0.61, total -975.2R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| BTCUSD@H1 | 4067 | -975.2 | 0.606 | 27 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |

_Run time 7 s._
