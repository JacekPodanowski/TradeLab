# momentum12_exhaustion · REJECTED

12-bar momentum exhaustion (reversal). Claim: against the detected side, 0.6 ATR within 1 bars.
Tracks: EURUSD, GBPUSD, USDJPY × M15, H1. Tested 2026-10-15, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.01 R, 90% CI top +0.01 < 0.1; as a trade -0.17R after costs on 42586

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 0.6 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 38249 | 2597 | +0.005 | [+0.000, +0.010] | 0.0927 |
| high | 11526 | 1988 | +0.008 | [-0.001, +0.016] | 0.1444 |
| low | 14921 | 2120 | +0.001 | [-0.007, +0.009] | 0.7890 |
| mid | 11802 | 2340 | +0.007 | [-0.002, +0.016] | 0.1761 |
| long | 18579 | 2588 | +0.008 | [+0.001, +0.015] | 0.0777 |
| short | 19670 | 2593 | +0.003 | [-0.004, +0.009] | 0.5361 |
| 1st half | 19124 | 1310 | +0.008 | [+0.001, +0.015] | 0.0610 |
| 2nd half | 19125 | 1288 | +0.002 | [-0.005, +0.009] | 0.6043 |
| EURUSD@H1 | 2760 | 1754 | +0.003 | [-0.014, +0.021] | 0.7621 |
| EURUSD@M15 | 9999 | 2538 | +0.004 | [-0.005, +0.014] | 0.4684 |
| GBPUSD@H1 | 2728 | 1732 | -0.002 | [-0.020, +0.016] | 0.8651 |
| GBPUSD@M15 | 10166 | 2545 | +0.007 | [-0.002, +0.016] | 0.2253 |
| USDJPY@H1 | 2606 | 1683 | +0.011 | [-0.006, +0.029] | 0.2925 |
| USDJPY@M15 | 9990 | 2534 | +0.005 | [-0.005, +0.014] | 0.4039 |

Target before stop: 32% of events vs 32% baseline (excess +0.006, 90% CI [+0.002, +0.009]).
FDR: p 0.0927, BH q 0.4444 over 551 tests (every formation ever tested, the untested at p = 1).
Detected on 42700 bars of 1034516; 38249 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 0.6 ATR, closed at the horizon), after costs: 42586 trades, E -0.171R, 90% CI [-0.176, -0.166], PF 0.48, total -7261.7R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| EURUSD@M15 | 11149 | -2071.9 | 0.458 | 24 | ok |
| EURUSD@H1 | 3067 | -251.8 | 0.701 | 10 | ok |
| GBPUSD@M15 | 11392 | -1892.1 | 0.492 | 30 | ok |
| GBPUSD@H1 | 3028 | -237.0 | 0.714 | 8 | ok |
| USDJPY@M15 | 11077 | -2515.3 | 0.381 | 32 | ok |
| USDJPY@H1 | 2873 | -293.6 | 0.634 | 9 | ok |

_Run time 49 s._
