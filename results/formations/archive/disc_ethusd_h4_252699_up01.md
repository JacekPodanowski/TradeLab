# disc_ethusd_h4_252699_up01 · REJECTED

A tight range (1.4 ATR high to low) over 12 bars, before a 2-ATR move up within 6 bars (ETHUSD H4) (breakout). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: ETHUSD × H4. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.03 R, 90% CI top +0.09 < 0.1; as a trade -0.22R after costs on 1744

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 1165 | 1165 | +0.027 | [-0.031, +0.086] | 0.4432 |
| high | 383 | 383 | +0.108 | [+0.008, +0.209] | 0.0770 |
| low | 498 | 498 | -0.045 | [-0.136, +0.047] | 0.4200 |
| mid | 284 | 284 | +0.045 | [-0.074, +0.163] | 0.5352 |
| long | 1165 | 1165 | +0.027 | [-0.031, +0.086] | 0.4432 |
| 1st half | 582 | 582 | -0.001 | [-0.085, +0.082] | 0.9766 |
| 2nd half | 583 | 583 | +0.056 | [-0.026, +0.138] | 0.2620 |
| ETHUSD@H4 | 1165 | 1165 | +0.027 | [-0.031, +0.086] | 0.4432 |

Target before stop: 18% of events vs 18% baseline (excess -0.008, 90% CI [-0.027, +0.010]).
FDR: p 0.4432, BH q 0.8686 over 487 tests (every formation ever tested, the untested at p = 1).
Detected on 5217 bars of 14878; 1165 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 1744 trades, E -0.218R, 90% CI [-0.264, -0.171], PF 0.65, total -379.6R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| ETHUSD@H4 | 1744 | -379.6 | 0.648 | 1 | 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10) |

_Run time 4 s._
