# ib_midpoint_reversal · REJECTED

Initial-Balance Midpoint Reversal (reversal). Claim: with the detected side, 1.0 ATR within 12 bars.
Tracks: NAS100 × M30. Tested 2026-10-12, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.03 R, 90% CI top +0.03 < 0.1; as a trade -0.12R after costs on 1241

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 1016 | 1016 | -0.027 | [-0.080, +0.025] | 0.3937 |
| high | 340 | 340 | -0.026 | [-0.115, +0.063] | 0.6294 |
| low | 352 | 352 | -0.008 | [-0.097, +0.080] | 0.8743 |
| mid | 324 | 324 | -0.049 | [-0.148, +0.049] | 0.4093 |
| long | 555 | 555 | -0.038 | [-0.108, +0.032] | 0.3714 |
| short | 461 | 461 | -0.014 | [-0.095, +0.066] | 0.7674 |
| 1st half | 508 | 508 | -0.023 | [-0.100, +0.053] | 0.6160 |
| 2nd half | 508 | 508 | -0.031 | [-0.104, +0.042] | 0.4783 |
| NAS100@M30 | 1016 | 1016 | -0.027 | [-0.080, +0.025] | 0.3937 |

Target before stop: 48% of events vs 48% baseline (excess -0.005, 90% CI [-0.031, +0.021]).
FDR: p 0.3937, BH q 0.7757 over 266 tests (every formation ever tested, the untested at p = 1).
Detected on 1289 bars of 130772; 1016 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 1241 trades, E -0.122R, 90% CI [-0.168, -0.077], PF 0.77, total -151.5R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| NAS100@M30 | 1241 | -151.5 | 0.772 | 3 | ok |

_Run time 6 s._
