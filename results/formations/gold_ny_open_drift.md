# gold_ny_open_drift · REJECTED

Gold falls after the New York (COMEX) open (timing). Claim: with the detected side, 1.0 ATR within 24 bars.
Tracks: XAUUSD × M5. Tested 2026-10-12, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.02 R, 90% CI top +0.06 < 0.1; as a trade -0.27R after costs on 2579

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 2580 | 2580 | +0.024 | [-0.008, +0.057] | 0.2214 |
| high | 588 | 588 | +0.026 | [-0.042, +0.094] | 0.5306 |
| low | 1150 | 1150 | +0.018 | [-0.031, +0.066] | 0.5484 |
| mid | 842 | 842 | +0.032 | [-0.025, +0.088] | 0.3610 |
| short | 2580 | 2580 | +0.024 | [-0.008, +0.057] | 0.2214 |
| 1st half | 1290 | 1290 | +0.021 | [-0.025, +0.067] | 0.4498 |
| 2nd half | 1290 | 1290 | +0.027 | [-0.019, +0.073] | 0.3304 |
| XAUUSD@M5 | 2580 | 2580 | +0.024 | [-0.008, +0.057] | 0.2214 |

Target before stop: 51% of events vs 50% baseline (excess +0.012, 90% CI [-0.004, +0.028]).
FDR: p 0.2214, BH q 0.5643 over 265 tests (every formation ever tested, the untested at p = 1).
Detected on 2580 bars of 785400; 2580 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 2579 trades, E -0.266R, 90% CI [-0.299, -0.233], PF 0.59, total -686.0R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@M5 | 2579 | -686.0 | 0.587 | 1 | ok |

_Run time 9 s._
