# disc_solusd_h1_252699_up02 · REJECTED

A steady fall of 2.1 ATR over 12 bars, before a 2-ATR move up within 6 bars (SOLUSD H1) (reversal). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: SOLUSD × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.06 R, 90% CI top -0.01 < 0.1; as a trade -0.58R after costs on 2155

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 1351 | 829 | -0.059 | [-0.110, -0.007] | 0.0615 |
| high | 438 | 294 | -0.061 | [-0.152, +0.029] | 0.2637 |
| low | 504 | 348 | +0.004 | [-0.085, +0.093] | 0.9425 |
| mid | 409 | 291 | -0.133 | [-0.222, -0.043] | 0.0150 |
| long | 1351 | 829 | -0.059 | [-0.110, -0.007] | 0.0615 |
| 1st half | 675 | 420 | -0.102 | [-0.175, -0.030] | 0.0201 |
| 2nd half | 676 | 409 | -0.015 | [-0.089, +0.059] | 0.7368 |
| SOLUSD@H1 | 1351 | 829 | -0.059 | [-0.110, -0.007] | 0.0615 |

Target before stop: 15% of events vs 16% baseline (excess -0.007, 90% CI [-0.023, +0.009]).
FDR: p 0.0615, BH q 0.3627 over 508 tests (every formation ever tested, the untested at p = 1).
Detected on 4891 bars of 34374; 1351 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 2155 trades, E -0.577R, 90% CI [-0.609, -0.545], PF 0.24, total -1243.3R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| SOLUSD@H1 | 2155 | -1243.3 | 0.241 | 13 | 71 of 120 months without bars (2016-04 .. 2022-02); 1 thin months (2022-03) |

_Run time 3 s._
