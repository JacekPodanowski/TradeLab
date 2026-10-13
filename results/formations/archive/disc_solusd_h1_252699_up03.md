# disc_solusd_h1_252699_up03 · REJECTED

A steady rise of 2.5 ATR over 12 bars, before a 2-ATR move up within 6 bars (SOLUSD H1) (continuation). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: SOLUSD × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.03 R, 90% CI top +0.08 < 0.1; as a trade -0.53R after costs on 1718

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 1286 | 801 | +0.026 | [-0.029, +0.080] | 0.4401 |
| high | 439 | 295 | +0.048 | [-0.044, +0.140] | 0.3895 |
| low | 464 | 324 | +0.011 | [-0.083, +0.104] | 0.8515 |
| mid | 383 | 281 | +0.018 | [-0.078, +0.114] | 0.7543 |
| long | 1286 | 801 | +0.026 | [-0.029, +0.080] | 0.4401 |
| 1st half | 643 | 415 | +0.050 | [-0.028, +0.128] | 0.2890 |
| 2nd half | 643 | 387 | +0.001 | [-0.076, +0.079] | 0.9779 |
| SOLUSD@H1 | 1286 | 801 | +0.026 | [-0.029, +0.080] | 0.4401 |

Target before stop: 18% of events vs 16% baseline (excess +0.025, 90% CI [+0.007, +0.043]).
FDR: p 0.4401, BH q 0.8677 over 508 tests (every formation ever tested, the untested at p = 1).
Detected on 4920 bars of 34374; 1286 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 1718 trades, E -0.528R, 90% CI [-0.565, -0.491], PF 0.27, total -907.3R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| SOLUSD@H1 | 1718 | -907.3 | 0.273 | 8 | 71 of 120 months without bars (2016-04 .. 2022-02); 1 thin months (2022-03) |

_Run time 4 s._
