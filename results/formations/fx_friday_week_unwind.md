# fx_friday_week_unwind · REJECTED

A strong FX week gives back on Friday afternoon (weekend de-risking) (reversal). Claim: with the detected side, 1.0 ATR within 4 bars.
Tracks: EURUSD, GBPUSD, USDJPY, AUDUSD, USDCAD, USDCHF, NZDUSD, EURJPY, GBPJPY × H1. Tested 2026-10-27, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.00 R, 90% CI top +0.08 < 0.1; as a trade -0.11R after costs on 1297

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 824 | 328 | +0.002 | [-0.070, +0.075] | 0.9575 |
| high | 311 | 159 | +0.065 | [-0.050, +0.179] | 0.3506 |
| low | 281 | 158 | -0.007 | [-0.117, +0.104] | 0.9214 |
| mid | 232 | 149 | -0.071 | [-0.196, +0.055] | 0.3538 |
| long | 424 | 228 | -0.021 | [-0.117, +0.074] | 0.7112 |
| short | 400 | 224 | +0.027 | [-0.069, +0.124] | 0.6400 |
| 1st half | 408 | 158 | +0.027 | [-0.075, +0.130] | 0.6590 |
| 2nd half | 416 | 170 | -0.022 | [-0.126, +0.081] | 0.7228 |
| AUDUSD@H1 | 87 | 87 | -0.005 | [-0.167, +0.157] | 0.9616 |
| EURJPY@H1 | 85 | 85 | +0.106 | [-0.054, +0.266] | 0.2721 |
| EURUSD@H1 | 86 | 86 | -0.111 | [-0.269, +0.048] | 0.2491 |
| GBPJPY@H1 | 93 | 93 | +0.105 | [-0.051, +0.260] | 0.2661 |
| GBPUSD@H1 | 86 | 86 | -0.058 | [-0.226, +0.110] | 0.5683 |
| NZDUSD@H1 | 94 | 94 | +0.028 | [-0.118, +0.174] | 0.7495 |
| USDCAD@H1 | 91 | 91 | +0.007 | [-0.160, +0.173] | 0.9466 |
| USDCHF@H1 | 91 | 91 | -0.059 | [-0.206, +0.088] | 0.5090 |
| USDJPY@H1 | 111 | 111 | +0.001 | [-0.137, +0.140] | 0.9871 |

Target before stop: 38% of events vs 36% baseline (excess +0.025, 90% CI [-0.014, +0.065]).
FDR: p 0.9575, BH q 1.0000 over 610 tests (every formation ever tested, the untested at p = 1).
Detected on 2063 bars of 620793; 824 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 1297 trades, E -0.113R, 90% CI [-0.175, -0.052], PF 0.76, total -147.0R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| EURUSD@H1 | 135 | -26.2 | 0.622 | 0 | ok |
| GBPUSD@H1 | 145 | -33.8 | 0.587 | 0 | ok |
| USDJPY@H1 | 179 | -24.2 | 0.717 | 0 | ok |
| AUDUSD@H1 | 128 | -21.4 | 0.668 | 0 | ok |
| USDCAD@H1 | 155 | -1.3 | 0.982 | 0 | ok |
| USDCHF@H1 | 144 | -18.9 | 0.729 | 0 | ok |
| NZDUSD@H1 | 134 | -11.8 | 0.803 | 0 | ok |
| EURJPY@H1 | 128 | -4.7 | 0.915 | 0 | ok |
| GBPJPY@H1 | 149 | -4.6 | 0.926 | 0 | ok |

_Run time 64 s._
