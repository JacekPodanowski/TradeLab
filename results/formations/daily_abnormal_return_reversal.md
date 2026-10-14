# daily_abnormal_return_reversal · REJECTED

Gold reverses the day after an abnormal open-to-close move (reversal). Claim: with the detected side, 1.0 ATR within 6 bars.
Tracks: XAUUSD × H1. Tested 2026-10-14, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.00 R, 90% CI top +0.05 < 0.1; as a trade -0.12R after costs on 956

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 962 | 962 | +0.002 | [-0.044, +0.048] | 0.9432 |
| high | 294 | 294 | +0.018 | [-0.065, +0.100] | 0.7249 |
| low | 382 | 382 | +0.006 | [-0.067, +0.079] | 0.8916 |
| mid | 286 | 286 | -0.019 | [-0.105, +0.066] | 0.7066 |
| long | 442 | 442 | +0.004 | [-0.063, +0.072] | 0.9125 |
| short | 520 | 520 | -0.000 | [-0.063, +0.063] | 0.9971 |
| 1st half | 481 | 481 | +0.007 | [-0.057, +0.072] | 0.8508 |
| 2nd half | 481 | 481 | -0.003 | [-0.069, +0.062] | 0.9309 |
| XAUUSD@H1 | 962 | 962 | +0.002 | [-0.044, +0.048] | 0.9432 |

Target before stop: 34% of events vs 35% baseline (excess -0.009, 90% CI [-0.034, +0.016]).
FDR: p 0.9432, BH q 1.0000 over 535 tests (every formation ever tested, the untested at p = 1).
Detected on 962 bars of 65510; 962 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 956 trades, E -0.118R, 90% CI [-0.164, -0.071], PF 0.74, total -112.4R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@H1 | 956 | -112.4 | 0.742 | 6 | ok |

_Run time 7 s._
