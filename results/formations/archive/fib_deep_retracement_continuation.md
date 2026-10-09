# fib_deep_retracement_continuation · REJECTED

Deep Fibonacci retracement (61.8%-78.6%) continuation (continuation). Claim: with the detected side, 1.0 ATR within 12 bars.
Tracks: XAUUSD, EURUSD, GBPUSD, USDJPY, NAS100, US500 × H4. Tested 2026-10-09, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.00 R, 90% CI top +0.03 < 0.1; as a trade -0.06R after costs on 6560

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 4353 | 1855 | +0.001 | [-0.024, +0.027] | 0.9430 |
| high | 1355 | 839 | -0.029 | [-0.076, +0.018] | 0.3130 |
| low | 1678 | 972 | -0.009 | [-0.049, +0.031] | 0.7057 |
| mid | 1320 | 902 | +0.045 | [-0.001, +0.091] | 0.1092 |
| long | 2122 | 1327 | -0.011 | [-0.049, +0.027] | 0.6285 |
| short | 2231 | 1365 | +0.013 | [-0.024, +0.049] | 0.5632 |
| 1st half | 2176 | 944 | -0.011 | [-0.047, +0.024] | 0.6010 |
| 2nd half | 2177 | 912 | +0.014 | [-0.023, +0.050] | 0.5414 |
| EURUSD@H4 | 765 | 702 | -0.021 | [-0.079, +0.037] | 0.5605 |
| GBPUSD@H4 | 730 | 672 | +0.015 | [-0.044, +0.075] | 0.6746 |
| NAS100@H4 | 684 | 622 | -0.027 | [-0.089, +0.036] | 0.4807 |
| US500@H4 | 712 | 664 | -0.023 | [-0.085, +0.038] | 0.5325 |
| USDJPY@H4 | 717 | 666 | +0.047 | [-0.013, +0.108] | 0.2002 |
| XAUUSD@H4 | 745 | 681 | +0.014 | [-0.043, +0.072] | 0.6827 |

Target before stop: 50% of events vs 49% baseline (excess +0.001, 90% CI [-0.012, +0.014]).
FDR: p 0.9430, BH q 1.0000 over 169 tests (every formation ever tested, the untested at p = 1).
Detected on 6804 bars of 102814; 4353 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 6560 trades, E -0.060R, 90% CI [-0.083, -0.038], PF 0.88, total -396.8R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@H4 | 1078 | -108.8 | 0.813 | 2 | ok |
| EURUSD@H4 | 1154 | -35.6 | 0.94 | 1 | ok |
| GBPUSD@H4 | 1114 | -35.2 | 0.938 | 3 | ok |
| USDJPY@H4 | 1045 | -42.9 | 0.92 | 2 | ok |
| NAS100@H4 | 1063 | -70.6 | 0.873 | 4 | ok |
| US500@H4 | 1106 | -103.8 | 0.823 | 6 | ok |

_Run time 98 s._
