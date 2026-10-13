# disc_xauusd_h1_252699_down05 · REJECTED

A steady rise of 3.7 ATR over 12 bars, before a 2-ATR move down within 6 bars (XAUUSD H1) (reversal). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: XAUUSD × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.01 R, 90% CI top +0.08 < 0.1; as a trade -0.11R after costs on 1421

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 917 | 829 | +0.012 | [-0.054, +0.078] | 0.7698 |
| high | 323 | 294 | -0.011 | [-0.123, +0.101] | 0.8708 |
| low | 294 | 276 | +0.037 | [-0.083, +0.158] | 0.6091 |
| mid | 300 | 290 | +0.011 | [-0.101, +0.124] | 0.8705 |
| short | 917 | 829 | +0.012 | [-0.054, +0.078] | 0.7698 |
| 1st half | 458 | 415 | +0.011 | [-0.083, +0.105] | 0.8457 |
| 2nd half | 459 | 414 | +0.012 | [-0.081, +0.106] | 0.8267 |
| XAUUSD@H1 | 917 | 829 | +0.012 | [-0.054, +0.078] | 0.7698 |

Target before stop: 19% of events vs 19% baseline (excess +0.006, 90% CI [-0.014, +0.027]).
FDR: p 0.7698, BH q 0.9993 over 284 tests (every formation ever tested, the untested at p = 1).
Detected on 2313 bars of 65510; 917 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 1421 trades, E -0.112R, 90% CI [-0.165, -0.058], PF 0.82, total -158.7R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@H1 | 1421 | -158.7 | 0.815 | 2 | ok |

_Run time 5 s._
