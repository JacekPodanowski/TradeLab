# disc_usdjpy_h1_252699_up04 · REJECTED

A steady rise of 2.3 ATR over 12 bars, before a 2-ATR move up within 6 bars (USDJPY H1) (continuation). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: USDJPY × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.01 R, 90% CI top +0.05 < 0.1; as a trade -0.10R after costs on 3480

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 2899 | 1883 | +0.012 | [-0.024, +0.048] | 0.5825 |
| high | 869 | 648 | +0.028 | [-0.036, +0.092] | 0.4656 |
| low | 1177 | 833 | -0.006 | [-0.064, +0.051] | 0.8525 |
| mid | 853 | 664 | +0.021 | [-0.044, +0.086] | 0.5985 |
| long | 2899 | 1883 | +0.012 | [-0.024, +0.048] | 0.5825 |
| 1st half | 1449 | 961 | -0.011 | [-0.063, +0.041] | 0.7314 |
| 2nd half | 1450 | 923 | +0.035 | [-0.015, +0.084] | 0.2496 |
| USDJPY@H1 | 2899 | 1883 | +0.012 | [-0.024, +0.048] | 0.5825 |

Target before stop: 19% of events vs 18% baseline (excess +0.010, 90% CI [-0.002, +0.022]).
FDR: p 0.5825, BH q 0.9381 over 329 tests (every formation ever tested, the untested at p = 1).
Detected on 10189 bars of 68978; 2899 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 3480 trades, E -0.097R, 90% CI [-0.129, -0.065], PF 0.83, total -338.0R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| USDJPY@H1 | 3480 | -338.0 | 0.83 | 9 | ok |

_Run time 6 s._
