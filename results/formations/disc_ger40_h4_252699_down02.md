# disc_ger40_h4_252699_down02 · REJECTED

A steady fall of 2.0 ATR over 12 bars, before a 2-ATR move down within 6 bars (GER40 H4) (continuation). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: GER40 × H4. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.01 R, 90% CI top +0.08 < 0.1; as a trade -0.10R after costs on 1418

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 850 | 850 | +0.007 | [-0.065, +0.079] | 0.8689 |
| high | 293 | 293 | +0.047 | [-0.076, +0.170] | 0.5293 |
| low | 316 | 316 | -0.014 | [-0.133, +0.104] | 0.8428 |
| mid | 241 | 241 | -0.013 | [-0.147, +0.121] | 0.8719 |
| short | 850 | 850 | +0.007 | [-0.065, +0.079] | 0.8689 |
| 1st half | 425 | 425 | -0.063 | [-0.164, +0.038] | 0.3041 |
| 2nd half | 425 | 425 | +0.077 | [-0.025, +0.180] | 0.2141 |
| GER40@H4 | 850 | 850 | +0.007 | [-0.065, +0.079] | 0.8689 |

Target before stop: 24% of events vs 21% baseline (excess +0.030, 90% CI [+0.006, +0.054]).
FDR: p 0.8689, BH q 1.0000 over 417 tests (every formation ever tested, the untested at p = 1).
Detected on 3625 bars of 16919; 850 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 1418 trades, E -0.095R, 90% CI [-0.149, -0.042], PF 0.85, total -134.9R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| GER40@H4 | 1418 | -134.9 | 0.846 | 4 | ok |

_Run time 5 s._
