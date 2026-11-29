# nas100_medium_gap_fill · REJECTED

NAS100 medium opening gap fill (reversal). Claim: with the detected side, 1.0 ATR within 26 bars.
Tracks: NAS100 × M15. Tested 2026-11-11, period 2016-05 .. 2026-05 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.06 R, 90% CI top +0.00 < 0.1; as a trade -0.15R after costs on 1085

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 725 | 724 | -0.060 | [-0.121, +0.001] | 0.1043 |
| high | 257 | 256 | -0.112 | [-0.215, -0.009] | 0.0732 |
| low | 253 | 253 | -0.064 | [-0.168, +0.039] | 0.3044 |
| mid | 215 | 215 | +0.007 | [-0.106, +0.119] | 0.9242 |
| long | 294 | 294 | -0.007 | [-0.104, +0.089] | 0.9031 |
| short | 431 | 431 | -0.097 | [-0.175, -0.018] | 0.0441 |
| 1st half | 362 | 362 | -0.142 | [-0.227, -0.056] | 0.0067 |
| 2nd half | 363 | 362 | +0.021 | [-0.066, +0.108] | 0.6950 |
| NAS100@M15 | 725 | 724 | -0.060 | [-0.121, +0.001] | 0.1043 |

Target before stop: 47% of events vs 50% baseline (excess -0.030, 90% CI [-0.061, +0.000]).
FDR: p 0.1043, BH q 0.4333 over 677 tests (every formation ever tested, the untested at p = 1).
Detected on 1089 bars of 259772; 725 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 1085 trades, E -0.154R, 90% CI [-0.202, -0.106], PF 0.72, total -167.1R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| NAS100@M15 | 1085 | -167.1 | 0.723 | 2 | ok |

_Run time 7 s._
