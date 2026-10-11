# gold_london_open_0815 · REJECTED

Gold London-open 08:00-08:15 GMT candle continuation (timing). Claim: with the detected side, 1.0 ATR within 12 bars.
Tracks: XAUUSD × M15. Tested 2026-10-11, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.02 R, 90% CI top +0.02 < 0.1; as a trade -0.20R after costs on 2574

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 2574 | 2574 | -0.017 | [-0.049, +0.015] | 0.3829 |
| high | 872 | 872 | -0.019 | [-0.074, +0.036] | 0.5696 |
| low | 956 | 956 | -0.017 | [-0.071, +0.036] | 0.5881 |
| mid | 746 | 746 | -0.014 | [-0.074, +0.046] | 0.6949 |
| long | 1318 | 1318 | -0.010 | [-0.055, +0.035] | 0.7195 |
| short | 1256 | 1256 | -0.025 | [-0.071, +0.021] | 0.3784 |
| 1st half | 1287 | 1287 | -0.041 | [-0.087, +0.004] | 0.1348 |
| 2nd half | 1287 | 1287 | +0.007 | [-0.039, +0.053] | 0.7960 |
| XAUUSD@M15 | 2574 | 2574 | -0.017 | [-0.049, +0.015] | 0.3829 |

Target before stop: 49% of events vs 49% baseline (excess -0.008, 90% CI [-0.024, +0.009]).
FDR: p 0.3829, BH q 0.7489 over 226 tests (every formation ever tested, the untested at p = 1).
Detected on 2574 bars of 261868; 2574 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 2574 trades, E -0.203R, 90% CI [-0.234, -0.172], PF 0.65, total -521.8R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@M15 | 2574 | -521.8 | 0.65 | 0 | ok |

_Run time 5 s._
