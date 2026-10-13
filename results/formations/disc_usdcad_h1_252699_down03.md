# disc_usdcad_h1_252699_down03 · REJECTED

A steady rise of 2.3 ATR over 12 bars, before a 2-ATR move down within 6 bars (USDCAD H1) (reversal). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: USDCAD × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: edge +0.07 R (q 0.098) doesn't pay: -0.10R after costs

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 2178 | 1651 | +0.070 | [+0.027, +0.112] | 0.0072 |
| high | 597 | 493 | +0.028 | [-0.051, +0.106] | 0.5592 |
| low | 892 | 740 | +0.071 | [+0.004, +0.139] | 0.0808 |
| mid | 689 | 591 | +0.104 | [+0.027, +0.180] | 0.0258 |
| short | 2178 | 1651 | +0.070 | [+0.027, +0.112] | 0.0072 |
| 1st half | 1089 | 833 | +0.070 | [+0.009, +0.130] | 0.0573 |
| 2nd half | 1089 | 818 | +0.070 | [+0.009, +0.130] | 0.0584 |
| USDCAD@H1 | 2178 | 1651 | +0.070 | [+0.027, +0.112] | 0.0072 |

Target before stop: 20% of events vs 18% baseline (excess +0.015, 90% CI [+0.002, +0.029]).
FDR: p 0.0072, BH q 0.0982 over 465 tests (every formation ever tested, the untested at p = 1).
Detected on 6346 bars of 68977; 2178 events after the no-overlap rule.

## Mini-backtest

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 3208 trades, E -0.097R, 90% CI [-0.133, -0.062], PF 0.84, total -312.7R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| USDCAD@H1 | 3208 | -312.7 | 0.839 | 2 | ok |

_Run time 7 s._
