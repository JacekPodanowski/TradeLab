# magic_hours_premarket_reversion · REJECTED

Magic Hours premarket hourly-range reversion (NQ/NAS100) (reversal). Claim: with the detected side, 1.0 ATR within 12 bars.
Tracks: NAS100 × M15. Tested 2026-11-03, period 2016-05 .. 2026-05 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.00 R, 90% CI top +0.03 < 0.1; as a trade -0.20R after costs on 4262

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 3213 | 2380 | +0.003 | [-0.025, +0.032] | 0.8442 |
| high | 1178 | 908 | +0.028 | [-0.019, +0.075] | 0.3316 |
| low | 1101 | 893 | -0.025 | [-0.074, +0.024] | 0.3993 |
| mid | 934 | 802 | +0.006 | [-0.049, +0.061] | 0.8541 |
| long | 1556 | 1556 | +0.041 | [-0.001, +0.083] | 0.1067 |
| short | 1657 | 1657 | -0.032 | [-0.072, +0.009] | 0.1975 |
| 1st half | 1606 | 1198 | +0.034 | [-0.007, +0.076] | 0.1732 |
| 2nd half | 1607 | 1182 | -0.027 | [-0.068, +0.013] | 0.2652 |
| NAS100@M15 | 3213 | 2380 | +0.003 | [-0.025, +0.032] | 0.8442 |

Target before stop: 50% of events vs 50% baseline (excess +0.002, 90% CI [-0.013, +0.016]).
FDR: p 0.8442, BH q 1.0000 over 636 tests (every formation ever tested, the untested at p = 1).
Detected on 4420 bars of 259772; 3213 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 4262 trades, E -0.199R, 90% CI [-0.224, -0.175], PF 0.65, total -849.8R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| NAS100@M15 | 4262 | -849.8 | 0.65 | 23 | ok |

_Run time 8 s._
