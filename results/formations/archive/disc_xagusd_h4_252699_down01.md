# disc_xagusd_h4_252699_down01 · REJECTED

A steady rise of 1.9 ATR over 12 bars, before a 2-ATR move down within 6 bars (XAGUSD H4) (reversal). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: XAGUSD × H4. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.01 R, 90% CI top +0.05 < 0.1; as a trade -0.55R after costs on 2063

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 985 | 985 | -0.012 | [-0.075, +0.051] | 0.7531 |
| high | 318 | 318 | -0.031 | [-0.139, +0.077] | 0.6354 |
| low | 378 | 378 | +0.002 | [-0.102, +0.106] | 0.9741 |
| mid | 289 | 289 | -0.009 | [-0.124, +0.106] | 0.8938 |
| short | 985 | 985 | -0.012 | [-0.075, +0.051] | 0.7531 |
| 1st half | 492 | 492 | -0.058 | [-0.144, +0.028] | 0.2697 |
| 2nd half | 493 | 493 | +0.034 | [-0.057, +0.125] | 0.5372 |
| XAGUSD@H4 | 985 | 985 | -0.012 | [-0.075, +0.051] | 0.7531 |

Target before stop: 19% of events vs 19% baseline (excess +0.004, 90% CI [-0.017, +0.024]).
FDR: p 0.7531, BH q 1.0000 over 433 tests (every formation ever tested, the untested at p = 1).
Detected on 4297 bars of 17134; 985 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 2063 trades, E -0.554R, 90% CI [-0.597, -0.512], PF 0.36, total -1143.2R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAGUSD@H4 | 2063 | -1143.2 | 0.359 | 80 | ok |

_Run time 5 s._
