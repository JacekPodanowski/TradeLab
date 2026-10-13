# disc_ger40_h1_252699_down06 · NEEDS_MORE_DATA

A steady fall of 3.6 ATR over 12 bars, before a 2-ATR move down within 6 bars (GER40 H1) (continuation). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: GER40 × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** needs_more_data: inconclusive: excess +0.06 R, q 0.544; as a trade -0.02R after costs on 1187

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 930 | 839 | +0.063 | [-0.008, +0.133] | 0.1433 |
| high | 411 | 370 | +0.049 | [-0.056, +0.154] | 0.4448 |
| low | 242 | 235 | +0.127 | [-0.017, +0.270] | 0.1457 |
| mid | 277 | 263 | +0.028 | [-0.099, +0.155] | 0.7191 |
| short | 930 | 839 | +0.063 | [-0.008, +0.133] | 0.1433 |
| 1st half | 465 | 414 | +0.079 | [-0.023, +0.181] | 0.2037 |
| 2nd half | 465 | 425 | +0.047 | [-0.051, +0.144] | 0.4313 |
| GER40@H1 | 930 | 839 | +0.063 | [-0.008, +0.133] | 0.1433 |

Target before stop: 26% of events vs 21% baseline (excess +0.052, 90% CI [+0.028, +0.075]).
FDR: p 0.1433, BH q 0.5439 over 413 tests (every formation ever tested, the untested at p = 1).
Detected on 2177 bars of 64373; 930 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 1187 trades, E -0.025R, 90% CI [-0.085, +0.035], PF 0.96, total -29.3R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| GER40@H1 | 1187 | -29.3 | 0.959 | 6 | ok |

_Run time 4 s._
