# sixty_min_range_reversal · REJECTED

60-minute range extreme reversal (reversal). Claim: with the detected side, 1.0 ATR within 12 bars.
Tracks: EURUSD, XAUUSD, GBPUSD × M5. Tested 2026-10-15, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.01 R, 90% CI top +0.02 < 0.1; as a trade -0.34R after costs on 103814

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 80759 | 2605 | +0.009 | [+0.003, +0.015] | 0.0138 |
| high | 26153 | 2454 | +0.009 | [-0.001, +0.020] | 0.1441 |
| low | 29656 | 2395 | +0.007 | [-0.003, +0.017] | 0.2558 |
| mid | 24950 | 2541 | +0.012 | [+0.001, +0.023] | 0.0765 |
| long | 39454 | 2599 | +0.010 | [+0.001, +0.019] | 0.0679 |
| short | 41305 | 2604 | +0.008 | [-0.000, +0.017] | 0.1050 |
| 1st half | 40379 | 1360 | +0.011 | [+0.003, +0.020] | 0.0266 |
| 2nd half | 40380 | 1246 | +0.007 | [-0.002, +0.016] | 0.1943 |
| EURUSD@M5 | 28395 | 2604 | +0.014 | [+0.004, +0.024] | 0.0259 |
| GBPUSD@M5 | 27819 | 2603 | +0.007 | [-0.003, +0.017] | 0.2235 |
| XAUUSD@M5 | 24545 | 2587 | +0.006 | [-0.004, +0.017] | 0.3297 |

Target before stop: 49% of events vs 48% baseline (excess +0.004, 90% CI [+0.001, +0.007]).
FDR: p 0.0138, BH q 0.1655 over 551 tests (every formation ever tested, the untested at p = 1).
Detected on 111690 bars of 2439911; 80759 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 103814 trades, E -0.342R, 90% CI [-0.348, -0.336], PF 0.48, total -35511.4R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| EURUSD@M5 | 36915 | -13237.8 | 0.464 | 131 | ok |
| XAUUSD@M5 | 31084 | -10363.7 | 0.482 | 113 | ok |
| GBPUSD@M5 | 35815 | -11910.0 | 0.487 | 207 | ok |

_Run time 74 s._
