# range_expansion_reversal · REJECTED

Range-expansion bar reversal (Mesfin 2026 MNQ) (reversal). Claim: with the detected side, 1.0 ATR within 6 bars.
Tracks: NAS100, US500 × M5. Tested 2026-11-04, period 2016-05 .. 2026-05 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.01 R, 90% CI top +0.02 < 0.1; as a trade -0.24R after costs on 48604

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 32450 | 2578 | +0.012 | [+0.002, +0.022] | 0.0591 |
| high | 13339 | 1803 | +0.005 | [-0.011, +0.022] | 0.5987 |
| low | 8940 | 1440 | +0.012 | [-0.007, +0.030] | 0.2951 |
| mid | 10171 | 1975 | +0.021 | [+0.004, +0.038] | 0.0479 |
| long | 16997 | 2577 | +0.015 | [+0.000, +0.030] | 0.0902 |
| short | 15453 | 2576 | +0.008 | [-0.007, +0.024] | 0.3826 |
| 1st half | 16224 | 1251 | +0.017 | [+0.002, +0.031] | 0.0576 |
| 2nd half | 16226 | 1328 | +0.007 | [-0.008, +0.022] | 0.4269 |
| NAS100@M5 | 15508 | 2578 | +0.005 | [-0.007, +0.018] | 0.4877 |
| US500@M5 | 16942 | 2577 | +0.018 | [+0.006, +0.030] | 0.0149 |

Target before stop: 47% of events vs 46% baseline (excess +0.013, 90% CI [+0.007, +0.018]).
FDR: p 0.0591, BH q 0.3221 over 641 tests (every formation ever tested, the untested at p = 1).
Detected on 56064 bars of 1543988; 32450 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 48604 trades, E -0.241R, 90% CI [-0.251, -0.232], PF 0.58, total -11728.1R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| NAS100@M5 | 23981 | -4239.4 | 0.675 | 31 | ok |
| US500@M5 | 24623 | -7488.7 | 0.488 | 245 | ok |

_Run time 36 s._
