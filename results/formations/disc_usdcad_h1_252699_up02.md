# disc_usdcad_h1_252699_up02 · REJECTED

A steady fall of 2.1 ATR over 12 bars, before a 2-ATR move up within 6 bars (USDCAD H1) (reversal). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: USDCAD × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.05 R, 90% CI top +0.09 < 0.1; as a trade -0.06R after costs on 3027

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 2221 | 1662 | +0.052 | [+0.010, +0.094] | 0.0427 |
| high | 606 | 499 | +0.075 | [-0.003, +0.153] | 0.1156 |
| low | 974 | 773 | +0.038 | [-0.027, +0.103] | 0.3393 |
| mid | 641 | 547 | +0.051 | [-0.027, +0.128] | 0.2798 |
| long | 2221 | 1662 | +0.052 | [+0.010, +0.094] | 0.0427 |
| 1st half | 1110 | 820 | +0.052 | [-0.007, +0.110] | 0.1490 |
| 2nd half | 1111 | 842 | +0.052 | [-0.008, +0.112] | 0.1557 |
| USDCAD@H1 | 2221 | 1662 | +0.052 | [+0.010, +0.094] | 0.0427 |

Target before stop: 21% of events vs 20% baseline (excess +0.009, 90% CI [-0.004, +0.023]).
FDR: p 0.0427, BH q 0.2873 over 465 tests (every formation ever tested, the untested at p = 1).
Detected on 6426 bars of 68977; 2221 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 3027 trades, E -0.064R, 90% CI [-0.100, -0.027], PF 0.89, total -192.5R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| USDCAD@H1 | 3027 | -192.5 | 0.889 | 3 | ok |

_Run time 7 s._
