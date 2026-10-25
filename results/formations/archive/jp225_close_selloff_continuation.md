# jp225_close_selloff_continuation · REJECTED

Tokyo-close sell-off continues into Europe (continuation). Claim: with the detected side, 1.0 ATR within 16 bars.
Tracks: JP225 × M15. Tested 2026-10-25, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.08 R, 90% CI top +0.04 < 0.1; as a trade -0.36R after costs on 256

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 194 | 194 | -0.081 | [-0.199, +0.037] | 0.2586 |
| high | 138 | 138 | +0.031 | [-0.111, +0.172] | 0.7181 |
| low | 12 | 12 | -0.669 | [-1.073, -0.266] | 0.0126 |
| mid | 44 | 44 | -0.272 | [-0.515, -0.029] | 0.0669 |
| short | 194 | 194 | -0.081 | [-0.199, +0.037] | 0.2586 |
| 1st half | 97 | 97 | -0.031 | [-0.200, +0.139] | 0.7629 |
| 2nd half | 97 | 97 | -0.131 | [-0.298, +0.036] | 0.1952 |
| JP225@M15 | 194 | 194 | -0.081 | [-0.199, +0.037] | 0.2586 |

Target before stop: 45% of events vs 48% baseline (excess -0.031, 90% CI [-0.091, +0.028]).
FDR: p 0.2586, BH q 0.6661 over 608 tests (every formation ever tested, the untested at p = 1).
Detected on 319 bars of 258584; 194 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 256 trades, E -0.360R, 90% CI [-0.456, -0.264], PF 0.47, total -92.2R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| JP225@M15 | 256 | -92.2 | 0.468 | 0 | ok |

_Run time 7 s._
