# gold_comex_open_decline · REJECTED

Gold declines into the COMEX open / New York session (timing). Claim: with the detected side, 1.0 ATR within 12 bars.
Tracks: XAUUSD × M15, H1. Tested 2026-10-14, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.02 R, 90% CI top +0.05 < 0.1; as a trade -0.20R after costs on 4293

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 2580 | 2580 | +0.019 | [-0.013, +0.051] | 0.3336 |
| high | 743 | 743 | +0.017 | [-0.044, +0.077] | 0.6464 |
| low | 1045 | 1045 | +0.016 | [-0.035, +0.067] | 0.6023 |
| mid | 792 | 792 | +0.025 | [-0.034, +0.084] | 0.4833 |
| short | 2580 | 2580 | +0.019 | [-0.013, +0.051] | 0.3336 |
| 1st half | 1290 | 1290 | +0.012 | [-0.034, +0.058] | 0.6594 |
| 2nd half | 1290 | 1290 | +0.026 | [-0.020, +0.072] | 0.3542 |
| XAUUSD@M15 | 2580 | 2580 | +0.019 | [-0.013, +0.051] | 0.3336 |

Target before stop: 51% of events vs 50% baseline (excess +0.010, 90% CI [-0.007, +0.026]).
FDR: p 0.3336, BH q 0.7726 over 542 tests (every formation ever tested, the untested at p = 1).
Detected on 5160 bars of 327378; 2580 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 4293 trades, E -0.195R, 90% CI [-0.221, -0.169], PF 0.68, total -838.1R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@M15 | 4293 | -838.1 | 0.676 | 19 | ok |
| XAUUSD@H1 | 0 | +0.0 | - | 0 | ok |

_Run time 9 s._
