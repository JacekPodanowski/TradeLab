# disc_eurusd_h1_252699_down02 · REJECTED

A steady rise of 1.5 ATR over 12 bars, before a 2-ATR move down within 6 bars (EURUSD H1) (reversal). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: EURUSD × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.01 R, 90% CI top +0.05 < 0.1; as a trade -0.07R after costs on 3601

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 2642 | 1899 | +0.010 | [-0.029, +0.048] | 0.6837 |
| high | 724 | 581 | -0.003 | [-0.075, +0.069] | 0.9454 |
| low | 1086 | 840 | +0.050 | [-0.011, +0.111] | 0.1770 |
| mid | 832 | 707 | -0.033 | [-0.100, +0.035] | 0.4297 |
| short | 2642 | 1899 | +0.010 | [-0.029, +0.048] | 0.6837 |
| 1st half | 1321 | 932 | -0.014 | [-0.068, +0.040] | 0.6768 |
| 2nd half | 1321 | 967 | +0.033 | [-0.022, +0.087] | 0.3241 |
| EURUSD@H1 | 2642 | 1899 | +0.010 | [-0.029, +0.048] | 0.6837 |

Target before stop: 20% of events vs 20% baseline (excess +0.000, 90% CI [-0.012, +0.012]).
FDR: p 0.6837, BH q 0.9779 over 301 tests (every formation ever tested, the untested at p = 1).
Detected on 7906 bars of 68978; 2642 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 3601 trades, E -0.073R, 90% CI [-0.106, -0.039], PF 0.88, total -261.2R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| EURUSD@H1 | 3601 | -261.2 | 0.878 | 0 | ok |

_Run time 6 s._
