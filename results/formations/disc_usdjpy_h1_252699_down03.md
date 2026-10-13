# disc_usdjpy_h1_252699_down03 · REJECTED

A steady fall of 1.3 ATR over 12 bars, before a 2-ATR move down within 6 bars (USDJPY H1) (continuation). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: USDJPY × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.04 R, 90% CI top +0.07 < 0.1; as a trade -0.13R after costs on 3841

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 3140 | 2013 | +0.040 | [+0.004, +0.075] | 0.0644 |
| high | 937 | 677 | +0.025 | [-0.037, +0.088] | 0.5052 |
| low | 1288 | 891 | +0.049 | [-0.007, +0.105] | 0.1477 |
| mid | 915 | 712 | +0.040 | [-0.024, +0.105] | 0.3015 |
| short | 3140 | 2013 | +0.040 | [+0.004, +0.075] | 0.0644 |
| 1st half | 1570 | 990 | +0.030 | [-0.020, +0.079] | 0.3215 |
| 2nd half | 1570 | 1023 | +0.049 | [-0.001, +0.100] | 0.1057 |
| USDJPY@H1 | 3140 | 2013 | +0.040 | [+0.004, +0.075] | 0.0644 |

Target before stop: 20% of events vs 18% baseline (excess +0.014, 90% CI [+0.002, +0.026]).
FDR: p 0.0644, BH q 0.3123 over 329 tests (every formation ever tested, the untested at p = 1).
Detected on 10791 bars of 68978; 3140 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 3841 trades, E -0.125R, 90% CI [-0.157, -0.093], PF 0.79, total -481.7R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| USDJPY@H1 | 3841 | -481.7 | 0.792 | 2 | ok |

_Run time 9 s._
