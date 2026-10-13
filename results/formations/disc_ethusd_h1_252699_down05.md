# disc_ethusd_h1_252699_down05 · REJECTED

A steady rise of 3.7 ATR over 12 bars, before a 2-ATR move down within 6 bars (ETHUSD H1) (reversal). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: ETHUSD × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.10 R, 90% CI top -0.04 < 0.1; as a trade -0.43R after costs on 1736

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 1047 | 862 | -0.102 | [-0.166, -0.038] | 0.0084 |
| high | 394 | 338 | +0.006 | [-0.105, +0.116] | 0.9342 |
| low | 366 | 313 | -0.170 | [-0.274, -0.065] | 0.0078 |
| mid | 287 | 259 | -0.164 | [-0.276, -0.052] | 0.0162 |
| short | 1047 | 862 | -0.102 | [-0.166, -0.038] | 0.0084 |
| 1st half | 523 | 428 | -0.168 | [-0.262, -0.073] | 0.0035 |
| 2nd half | 524 | 434 | -0.037 | [-0.123, +0.049] | 0.4770 |
| ETHUSD@H1 | 1047 | 862 | -0.102 | [-0.166, -0.038] | 0.0084 |

Target before stop: 16% of events vs 20% baseline (excess -0.039, 90% CI [-0.058, -0.021]).
FDR: p 0.0084, BH q 0.1156 over 481 tests (every formation ever tested, the untested at p = 1).
Detected on 3018 bars of 58022; 1047 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 1736 trades, E -0.430R, 90% CI [-0.483, -0.376], PF 0.43, total -746.0R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| ETHUSD@H1 | 1736 | -746.0 | 0.435 | 107 | 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10) |

_Run time 4 s._
