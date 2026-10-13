# disc_gbpusd_h1_252699_up06 · REJECTED

A steady fall of 4.0 ATR over 12 bars, before a 2-ATR move up within 6 bars (GBPUSD H1) (reversal). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: GBPUSD × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: doesn't pay: excess +0.07 R (q 0.560), but as a trade -0.08R after costs, 90% CI top -0.01 < 0 on 847

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 594 | 577 | +0.066 | [-0.019, +0.151] | 0.2002 |
| high | 259 | 251 | +0.049 | [-0.077, +0.176] | 0.5185 |
| low | 165 | 163 | +0.011 | [-0.153, +0.176] | 0.9096 |
| mid | 170 | 170 | +0.145 | [-0.015, +0.305] | 0.1345 |
| long | 594 | 577 | +0.066 | [-0.019, +0.151] | 0.2002 |
| 1st half | 297 | 294 | +0.005 | [-0.114, +0.123] | 0.9491 |
| 2nd half | 297 | 283 | +0.128 | [+0.006, +0.250] | 0.0856 |
| GBPUSD@H1 | 594 | 577 | +0.066 | [-0.019, +0.151] | 0.2002 |

Target before stop: 22% of events vs 21% baseline (excess +0.013, 90% CI [-0.014, +0.041]).
FDR: p 0.2002, BH q 0.5604 over 315 tests (every formation ever tested, the untested at p = 1).
Detected on 1171 bars of 68977; 594 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 847 trades, E -0.082R, 90% CI [-0.152, -0.012], PF 0.86, total -69.5R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| GBPUSD@H1 | 847 | -69.5 | 0.86 | 0 | ok |

_Run time 4 s._
