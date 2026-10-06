# nas100_opex_pin · REJECTED

NAS100 on monthly option-expiry Friday, drift back toward the open (reversal). Claim: with the detected side, 1.0 ATR within 3h.
Tracks: NAS100 × M5, M15. Tested 2026-10-06, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.12 R, 90% CI top +0.07 < 0.1; as a trade -0.22R after costs on 143

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 143 | 77 | -0.117 | [-0.307, +0.073] | 0.3098 |
| high | 56 | 33 | -0.173 | [-0.478, +0.133] | 0.3453 |
| low | 22 | 13 | -0.070 | [-0.607, +0.468] | 0.8210 |
| mid | 65 | 37 | -0.084 | [-0.363, +0.194] | 0.6121 |
| long | 94 | 50 | -0.157 | [-0.393, +0.080] | 0.2728 |
| short | 49 | 27 | -0.040 | [-0.375, +0.295] | 0.8404 |
| 1st half | 71 | 39 | -0.109 | [-0.383, +0.166] | 0.5084 |
| 2nd half | 72 | 38 | -0.124 | [-0.398, +0.149] | 0.4470 |
| NAS100@M15 | 66 | 66 | -0.124 | [-0.329, +0.080] | 0.3138 |
| NAS100@M5 | 77 | 77 | -0.110 | [-0.300, +0.080] | 0.3375 |

Target before stop: 43% of events vs 49% baseline (excess -0.058, 90% CI [-0.153, +0.037]).
FDR: p 0.3098, BH q 0.6742 over 108 tests (every formation ever tested, the untested at p = 1).
Detected on 143 bars of 1033095; 143 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 143 trades, E -0.225R, 90% CI [-0.408, -0.041], PF 0.63, total -32.1R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| NAS100@M5 | 77 | -16.7 | 0.633 | 0 | ok |
| NAS100@M15 | 66 | -15.4 | 0.616 | 0 | ok |

_Run time 50 s._
