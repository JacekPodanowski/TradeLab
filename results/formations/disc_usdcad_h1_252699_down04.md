# disc_usdcad_h1_252699_down04 · REJECTED

A steady fall of 1.9 ATR over 12 bars, before a 2-ATR move down within 6 bars (USDCAD H1) (continuation). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: USDCAD × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.04 R, 90% CI top -0.01 < 0.1; as a trade -0.18R after costs on 3499

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 2820 | 1927 | -0.041 | [-0.076, -0.005] | 0.0598 |
| high | 763 | 583 | +0.005 | [-0.064, +0.073] | 0.9110 |
| low | 1222 | 911 | -0.066 | [-0.120, -0.012] | 0.0434 |
| mid | 835 | 678 | -0.045 | [-0.110, +0.021] | 0.2621 |
| short | 2820 | 1927 | -0.041 | [-0.076, -0.005] | 0.0598 |
| 1st half | 1410 | 959 | -0.045 | [-0.095, +0.005] | 0.1420 |
| 2nd half | 1410 | 968 | -0.036 | [-0.086, +0.014] | 0.2340 |
| USDCAD@H1 | 2820 | 1927 | -0.041 | [-0.076, -0.005] | 0.0598 |

Target before stop: 16% of events vs 17% baseline (excess -0.009, 90% CI [-0.020, +0.002]).
FDR: p 0.0598, BH q 0.3557 over 465 tests (every formation ever tested, the untested at p = 1).
Detected on 9524 bars of 68977; 2820 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 3499 trades, E -0.185R, 90% CI [-0.216, -0.153], PF 0.70, total -645.7R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| USDCAD@H1 | 3499 | -645.7 | 0.701 | 3 | ok |

_Run time 7 s._
