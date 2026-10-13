# disc_ger40_h1_252699_down05 · REJECTED

A steady rise of 3.7 ATR over 12 bars, before a 2-ATR move down within 6 bars (GER40 H1) (reversal). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: GER40 × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.01 R, 90% CI top +0.08 < 0.1; as a trade -0.08R after costs on 1330

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 899 | 829 | +0.014 | [-0.053, +0.082] | 0.7278 |
| high | 287 | 270 | +0.092 | [-0.024, +0.208] | 0.1908 |
| low | 333 | 315 | +0.011 | [-0.104, +0.126] | 0.8757 |
| mid | 279 | 266 | -0.062 | [-0.182, +0.059] | 0.3978 |
| short | 899 | 829 | +0.014 | [-0.053, +0.082] | 0.7278 |
| 1st half | 449 | 411 | +0.022 | [-0.074, +0.119] | 0.7006 |
| 2nd half | 450 | 418 | +0.006 | [-0.090, +0.102] | 0.9150 |
| GER40@H1 | 899 | 829 | +0.014 | [-0.053, +0.082] | 0.7278 |

Target before stop: 21% of events vs 21% baseline (excess +0.002, 90% CI [-0.020, +0.024]).
FDR: p 0.7278, BH q 1.0000 over 413 tests (every formation ever tested, the untested at p = 1).
Detected on 2241 bars of 64373; 899 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 1330 trades, E -0.083R, 90% CI [-0.139, -0.028], PF 0.86, total -110.7R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| GER40@H1 | 1330 | -110.7 | 0.856 | 4 | ok |

_Run time 5 s._
