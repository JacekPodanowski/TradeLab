# disc_solusd_h1_252699_down03 · REJECTED

A steady fall of 2.7 ATR over 12 bars, before a 2-ATR move down within 6 bars (SOLUSD H1) (continuation). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: SOLUSD × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.01 R, 90% CI top +0.07 < 0.1; as a trade -0.54R after costs on 1390

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 1243 | 787 | +0.014 | [-0.043, +0.072] | 0.6791 |
| high | 402 | 274 | -0.022 | [-0.119, +0.074] | 0.7015 |
| low | 466 | 328 | +0.025 | [-0.071, +0.121] | 0.6664 |
| mid | 375 | 278 | +0.041 | [-0.065, +0.146] | 0.5260 |
| short | 1243 | 787 | +0.014 | [-0.043, +0.072] | 0.6791 |
| 1st half | 621 | 399 | +0.013 | [-0.069, +0.096] | 0.7897 |
| 2nd half | 622 | 389 | +0.015 | [-0.064, +0.095] | 0.7493 |
| SOLUSD@H1 | 1243 | 787 | +0.014 | [-0.043, +0.072] | 0.6791 |

Target before stop: 23% of events vs 19% baseline (excess +0.033, 90% CI [+0.013, +0.052]).
FDR: p 0.6791, BH q 1.0000 over 508 tests (every formation ever tested, the untested at p = 1).
Detected on 4632 bars of 34374; 1243 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 1390 trades, E -0.545R, 90% CI [-0.597, -0.492], PF 0.35, total -757.2R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| SOLUSD@H1 | 1390 | -757.2 | 0.349 | 1193 | 71 of 120 months without bars (2016-04 .. 2022-02); 1 thin months (2022-03) |

_Run time 4 s._
