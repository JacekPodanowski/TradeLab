# disc_xagusd_h1_252699_down03 · REJECTED

A steady fall of 1.7 ATR over 12 bars, before a 2-ATR move down within 6 bars (XAGUSD H1) (continuation). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: XAGUSD × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.00 R, 90% CI top +0.03 < 0.1; as a trade -0.58R after costs on 4154

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 2913 | 1961 | -0.002 | [-0.039, +0.034] | 0.9200 |
| high | 956 | 706 | +0.020 | [-0.042, +0.081] | 0.6016 |
| low | 1144 | 859 | -0.013 | [-0.073, +0.046] | 0.7135 |
| mid | 813 | 669 | -0.012 | [-0.079, +0.055] | 0.7644 |
| short | 2913 | 1961 | -0.002 | [-0.039, +0.034] | 0.9200 |
| 1st half | 1456 | 974 | +0.008 | [-0.046, +0.061] | 0.8125 |
| 2nd half | 1457 | 988 | -0.012 | [-0.062, +0.037] | 0.6874 |
| XAGUSD@H1 | 2913 | 1961 | -0.002 | [-0.039, +0.034] | 0.9200 |

Target before stop: 19% of events vs 18% baseline (excess +0.009, 90% CI [-0.003, +0.020]).
FDR: p 0.9200, BH q 1.0000 over 429 tests (every formation ever tested, the untested at p = 1).
Detected on 9951 bars of 65500; 2913 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 4154 trades, E -0.578R, 90% CI [-0.608, -0.548], PF 0.32, total -2401.1R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAGUSD@H1 | 4154 | -2401.1 | 0.323 | 45 | ok |

_Run time 8 s._
