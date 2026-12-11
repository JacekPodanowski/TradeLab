# crypto_weekend_negative_monday_decline · REJECTED

Negative weekend crypto return -> Monday equity decline (timing). Claim: with the detected side, 1.0 ATR within 6 bars.
Tracks: NAS100, US500 × H1. Tested 2026-11-06, period 2016-05 .. 2026-05 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.01 R, 90% CI top +0.08 < 0.1; as a trade -0.10R after costs on 916

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 916 | 458 | +0.006 | [-0.064, +0.076] | 0.8865 |
| high | 290 | 165 | +0.070 | [-0.058, +0.197] | 0.3673 |
| low | 377 | 214 | -0.052 | [-0.155, +0.051] | 0.4043 |
| mid | 249 | 169 | +0.020 | [-0.105, +0.145] | 0.7916 |
| long | 476 | 238 | -0.025 | [-0.122, +0.073] | 0.6775 |
| short | 440 | 220 | +0.039 | [-0.063, +0.141] | 0.5267 |
| 1st half | 458 | 229 | +0.042 | [-0.056, +0.139] | 0.4810 |
| 2nd half | 458 | 229 | -0.030 | [-0.131, +0.072] | 0.6320 |
| NAS100@H1 | 458 | 458 | -0.025 | [-0.102, +0.052] | 0.5925 |
| US500@H1 | 458 | 458 | +0.037 | [-0.040, +0.114] | 0.4258 |

Target before stop: 50% of events vs 50% baseline (excess +0.007, 90% CI [-0.028, +0.042]).
FDR: p 0.8865, BH q 1.0000 over 647 tests (every formation ever tested, the untested at p = 1).
Detected on 916 bars of 131086; 916 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 916 trades, E -0.103R, 90% CI [-0.171, -0.036], PF 0.81, total -94.7R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| NAS100@H1 | 458 | -43.5 | 0.822 | 0 | ok |
| US500@H1 | 458 | -51.3 | 0.788 | 0 | ok |

_Run time 13 s._
