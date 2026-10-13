# disc_gbpusd_h1_252699_down05 · REJECTED

A steady rise of 2.7 ATR over 12 bars, before a 2-ATR move down within 6 bars (GBPUSD H1) (reversal). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: GBPUSD × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.04 R, 90% CI top +0.01 < 0.1; as a trade -0.10R after costs on 1868

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 1301 | 1119 | -0.043 | [-0.099, +0.012] | 0.1988 |
| high | 410 | 364 | -0.107 | [-0.202, -0.012] | 0.0637 |
| low | 491 | 443 | -0.047 | [-0.139, +0.045] | 0.3999 |
| mid | 400 | 364 | +0.027 | [-0.076, +0.129] | 0.6671 |
| short | 1301 | 1119 | -0.043 | [-0.099, +0.012] | 0.1988 |
| 1st half | 650 | 564 | -0.042 | [-0.119, +0.035] | 0.3696 |
| 2nd half | 651 | 555 | -0.044 | [-0.124, +0.035] | 0.3587 |
| GBPUSD@H1 | 1301 | 1119 | -0.043 | [-0.099, +0.012] | 0.1988 |

Target before stop: 20% of events vs 21% baseline (excess -0.015, 90% CI [-0.033, +0.003]).
FDR: p 0.1988, BH q 0.5705 over 315 tests (every formation ever tested, the untested at p = 1).
Detected on 3141 bars of 68977; 1301 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 1868 trades, E -0.103R, 90% CI [-0.149, -0.056], PF 0.83, total -191.8R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| GBPUSD@H1 | 1868 | -191.8 | 0.831 | 1 | ok |

_Run time 5 s._
