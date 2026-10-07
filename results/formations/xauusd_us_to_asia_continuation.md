# xauusd_us_to_asia_continuation · REJECTED

XAUUSD continues the US session's direction through the Asian session (timing). Claim: with the detected side, 0.3 ATR within 8h.
Tracks: XAUUSD, XAGUSD × H1. Tested 2026-10-07, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.00 R, 90% CI top +0.01 < 0.1; as a trade -0.06R after costs on 4757

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 0.3 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 4759 | 2388 | +0.004 | [-0.004, +0.011] | 0.4426 |
| high | 1546 | 1057 | -0.002 | [-0.016, +0.011] | 0.7631 |
| low | 2068 | 1334 | +0.016 | [+0.005, +0.026] | 0.0115 |
| mid | 1145 | 906 | -0.010 | [-0.024, +0.004] | 0.2266 |
| long | 2484 | 1516 | +0.000 | [-0.011, +0.011] | 0.9723 |
| short | 2275 | 1412 | +0.007 | [-0.004, +0.018] | 0.3022 |
| 1st half | 2378 | 1194 | +0.004 | [-0.006, +0.015] | 0.5007 |
| 2nd half | 2381 | 1194 | +0.003 | [-0.008, +0.013] | 0.6808 |
| XAGUSD@H1 | 2377 | 2377 | -0.001 | [-0.010, +0.009] | 0.9146 |
| XAUUSD@H1 | 2382 | 2382 | +0.008 | [-0.001, +0.016] | 0.1554 |

Target before stop: 30% of events vs 29% baseline (excess +0.001, 90% CI [-0.011, +0.014]).
FDR: p 0.4426, BH q 0.7359 over 138 tests (every formation ever tested, the untested at p = 1).
Detected on 4759 bars of 127753; 4759 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 0.3 ATR, closed at the horizon), after costs: 4757 trades, E -0.060R, 90% CI [-0.067, -0.052], PF 0.58, total -283.6R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@H1 | 2381 | -27.5 | 0.898 | 0 | ok |
| XAGUSD@H1 | 2376 | -256.1 | 0.373 | 0 | ok |

_Run time 46 s._
