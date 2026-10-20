# nikkei_tokyo_fix_dip · REJECTED

Nikkei dips after the Tokyo 09:55 fix (timing). Claim: with the detected side, 0.15 ATR within 25m.
Tracks: JP225 × M5. Tested 2026-10-20, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.00 R, 90% CI top +0.00 < 0.1; as a trade -0.04R after costs on 2572

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 0.15 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 2572 | 2572 | -0.002 | [-0.006, +0.002] | 0.3421 |
| high | 856 | 856 | -0.004 | [-0.010, +0.003] | 0.3244 |
| low | 1046 | 1046 | -0.003 | [-0.008, +0.003] | 0.4288 |
| mid | 670 | 670 | +0.001 | [-0.006, +0.008] | 0.7777 |
| short | 2572 | 2572 | -0.002 | [-0.006, +0.002] | 0.3421 |
| 1st half | 1286 | 1286 | -0.004 | [-0.009, +0.001] | 0.1562 |
| 2nd half | 1286 | 1286 | +0.000 | [-0.005, +0.005] | 0.9563 |
| JP225@M5 | 2572 | 2572 | -0.002 | [-0.006, +0.002] | 0.3421 |

Target before stop: 18% of events vs 23% baseline (excess -0.048, 90% CI [-0.061, -0.036]).
FDR: p 0.3421, BH q 0.7587 over 595 tests (every formation ever tested, the untested at p = 1).
Detected on 2572 bars of 762222; 2572 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 0.15 ATR, closed at the horizon), after costs: 2572 trades, E -0.041R, 90% CI [-0.045, -0.037], PF 0.41, total -105.3R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| JP225@M5 | 2572 | -105.3 | 0.406 | 0 | ok |

_Run time 10 s._
