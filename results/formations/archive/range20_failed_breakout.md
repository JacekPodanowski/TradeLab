# range20_failed_breakout · REJECTED

20-bar range failed breakout (reversal). Claim: against the detected side, 0.5 ATR within 2 bars.
Tracks: EURUSD, GBPUSD, USDJPY, XAUUSD × M15, H1. Tested 2026-10-15, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.00 R, 90% CI top +0.00 < 0.1; as a trade -0.18R after costs on 124035

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 0.5 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 101106 | 2604 | -0.001 | [-0.005, +0.002] | 0.5844 |
| high | 31879 | 2350 | -0.001 | [-0.008, +0.005] | 0.7558 |
| low | 37905 | 2315 | -0.005 | [-0.010, +0.001] | 0.1961 |
| mid | 31322 | 2519 | +0.003 | [-0.003, +0.009] | 0.4609 |
| long | 48720 | 2601 | -0.000 | [-0.006, +0.005] | 0.8854 |
| short | 52386 | 2602 | -0.002 | [-0.007, +0.003] | 0.5219 |
| 1st half | 50553 | 1338 | +0.001 | [-0.004, +0.007] | 0.6419 |
| 2nd half | 50553 | 1267 | -0.004 | [-0.009, +0.001] | 0.2211 |
| EURUSD@H1 | 5217 | 2385 | +0.018 | [+0.004, +0.032] | 0.0365 |
| EURUSD@M15 | 20977 | 2598 | +0.000 | [-0.007, +0.008] | 0.9146 |
| GBPUSD@H1 | 5139 | 2379 | -0.002 | [-0.016, +0.012] | 0.8152 |
| GBPUSD@M15 | 20838 | 2597 | -0.007 | [-0.014, +0.001] | 0.1375 |
| USDJPY@H1 | 5018 | 2341 | +0.012 | [-0.002, +0.027] | 0.1601 |
| USDJPY@M15 | 19699 | 2600 | +0.006 | [-0.002, +0.013] | 0.2116 |
| XAUUSD@H1 | 4627 | 2260 | -0.009 | [-0.025, +0.006] | 0.3140 |
| XAUUSD@M15 | 19591 | 2588 | -0.011 | [-0.018, -0.003] | 0.0189 |

Target before stop: 55% of events vs 53% baseline (excess +0.015, 90% CI [+0.012, +0.017]).
FDR: p 0.5844, BH q 0.9603 over 551 tests (every formation ever tested, the untested at p = 1).
Detected on 136423 bars of 1361894; 101106 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 0.5 ATR, closed at the horizon), after costs: 124035 trades, E -0.176R, 90% CI [-0.179, -0.172], PF 0.52, total -21783.5R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| EURUSD@M15 | 25826 | -4975.6 | 0.486 | 84 | ok |
| EURUSD@H1 | 6353 | -492.8 | 0.753 | 12 | ok |
| GBPUSD@M15 | 25689 | -4694.9 | 0.509 | 108 | ok |
| GBPUSD@H1 | 6389 | -484.8 | 0.762 | 21 | ok |
| USDJPY@M15 | 23926 | -5487.2 | 0.422 | 106 | ok |
| USDJPY@H1 | 6086 | -620.1 | 0.687 | 23 | ok |
| XAUUSD@M15 | 24100 | -4471.4 | 0.507 | 61 | ok |
| XAUUSD@H1 | 5666 | -556.8 | 0.701 | 15 | ok |

_Run time 73 s._
