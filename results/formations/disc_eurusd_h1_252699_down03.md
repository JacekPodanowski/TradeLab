# disc_eurusd_h1_252699_down03 · REJECTED

A tight range (1.0 ATR high to low) over 12 bars, before a 2-ATR move down within 6 bars (EURUSD H1) (breakout). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: EURUSD × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.00 R, 90% CI top +0.03 < 0.1; as a trade -0.11R after costs on 3946

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 3221 | 2097 | -0.002 | [-0.037, +0.032] | 0.9085 |
| high | 850 | 623 | -0.053 | [-0.119, +0.013] | 0.1832 |
| low | 1397 | 1012 | +0.009 | [-0.045, +0.063] | 0.7807 |
| mid | 974 | 783 | +0.026 | [-0.037, +0.088] | 0.5006 |
| short | 3221 | 2097 | -0.002 | [-0.037, +0.032] | 0.9085 |
| 1st half | 1610 | 1038 | +0.011 | [-0.038, +0.060] | 0.7112 |
| 2nd half | 1611 | 1059 | -0.016 | [-0.064, +0.033] | 0.5931 |
| EURUSD@H1 | 3221 | 2097 | -0.002 | [-0.037, +0.032] | 0.9085 |

Target before stop: 19% of events vs 19% baseline (excess +0.003, 90% CI [-0.008, +0.014]).
FDR: p 0.9085, BH q 1.0000 over 301 tests (every formation ever tested, the untested at p = 1).
Detected on 10544 bars of 68978; 3221 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 3946 trades, E -0.108R, 90% CI [-0.139, -0.077], PF 0.82, total -426.1R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| EURUSD@H1 | 3946 | -426.1 | 0.817 | 1 | ok |

_Run time 6 s._
