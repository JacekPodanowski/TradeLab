# disc_solusd_h1_252699_down02 · REJECTED

A steady rise of 2.3 ATR over 12 bars, before a 2-ATR move down within 6 bars (SOLUSD H1) (reversal). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: SOLUSD × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.06 R, 90% CI top -0.01 < 0.1; as a trade -0.56R after costs on 1825

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 1276 | 796 | -0.061 | [-0.114, -0.009] | 0.0553 |
| high | 433 | 286 | -0.072 | [-0.165, +0.022] | 0.2082 |
| low | 461 | 321 | -0.079 | [-0.166, +0.009] | 0.1405 |
| mid | 382 | 278 | -0.029 | [-0.125, +0.068] | 0.6222 |
| short | 1276 | 796 | -0.061 | [-0.114, -0.009] | 0.0553 |
| 1st half | 638 | 415 | -0.059 | [-0.134, +0.015] | 0.1888 |
| 2nd half | 638 | 382 | -0.063 | [-0.138, +0.011] | 0.1636 |
| SOLUSD@H1 | 1276 | 796 | -0.061 | [-0.114, -0.009] | 0.0553 |

Target before stop: 17% of events vs 19% baseline (excess -0.024, 90% CI [-0.041, -0.007]).
FDR: p 0.0553, BH q 0.3456 over 508 tests (every formation ever tested, the untested at p = 1).
Detected on 4647 bars of 34374; 1276 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 1825 trades, E -0.563R, 90% CI [-0.610, -0.516], PF 0.32, total -1028.0R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| SOLUSD@H1 | 1825 | -1028.0 | 0.324 | 1111 | 71 of 120 months without bars (2016-04 .. 2022-02); 1 thin months (2022-03) |

_Run time 5 s._
