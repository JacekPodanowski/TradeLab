# gold_silver_ratio_reversion · REJECTED

Gold/silver ratio z-score reversion (reversal). Claim: with the detected side, 1.0 ATR within 20 bars.
Tracks: XAUUSD × M15, H1. Tested 2026-11-10, period 2016-05 .. 2026-05 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.03 R, 90% CI top +0.06 < 0.1; as a trade -0.13R after costs on 7624

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 4496 | 2306 | +0.031 | [+0.006, +0.056] | 0.0444 |
| high | 1663 | 1042 | +0.058 | [+0.017, +0.100] | 0.0215 |
| low | 1470 | 966 | +0.041 | [-0.002, +0.085] | 0.1149 |
| mid | 1363 | 1006 | -0.014 | [-0.059, +0.031] | 0.6101 |
| long | 2135 | 1321 | +0.037 | [-0.000, +0.074] | 0.1033 |
| short | 2361 | 1379 | +0.026 | [-0.009, +0.061] | 0.2254 |
| 1st half | 2248 | 1150 | +0.011 | [-0.026, +0.048] | 0.6385 |
| 2nd half | 2248 | 1157 | +0.051 | [+0.017, +0.086] | 0.0147 |
| XAUUSD@H1 | 939 | 929 | +0.042 | [-0.012, +0.095] | 0.1976 |
| XAUUSD@M15 | 3557 | 2255 | +0.028 | [+0.000, +0.056] | 0.0998 |

Target before stop: 51% of events vs 49% baseline (excess +0.017, 90% CI [+0.004, +0.030]).
FDR: p 0.0444, BH q 0.2773 over 674 tests (every formation ever tested, the untested at p = 1).
Detected on 8469 bars of 327268; 4496 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 7624 trades, E -0.125R, 90% CI [-0.145, -0.106], PF 0.77, total -955.7R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@M15 | 6099 | -829.8 | 0.752 | 2 | ok |
| XAUUSD@H1 | 1525 | -125.9 | 0.845 | 5 | ok |

_Run time 16 s._
