# disc_audusd_h1_252699_up05 · REJECTED

A steady rise of 2.1 ATR over 12 bars, before a 2-ATR move up within 6 bars (AUDUSD H1) (continuation). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: AUDUSD × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.03 R, 90% CI top +0.01 < 0.1; as a trade -0.15R after costs on 3413

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 2826 | 1888 | -0.027 | [-0.062, +0.008] | 0.2104 |
| high | 821 | 629 | +0.048 | [-0.016, +0.112] | 0.2166 |
| low | 1149 | 845 | -0.072 | [-0.130, -0.015] | 0.0392 |
| mid | 856 | 701 | -0.037 | [-0.101, +0.027] | 0.3371 |
| long | 2826 | 1888 | -0.027 | [-0.062, +0.008] | 0.2104 |
| 1st half | 1413 | 946 | -0.025 | [-0.075, +0.025] | 0.4144 |
| 2nd half | 1413 | 943 | -0.029 | [-0.078, +0.021] | 0.3403 |
| AUDUSD@H1 | 2826 | 1888 | -0.027 | [-0.062, +0.008] | 0.2104 |

Target before stop: 17% of events vs 18% baseline (excess -0.011, 90% CI [-0.022, +0.000]).
FDR: p 0.2104, BH q - over 448 tests (every formation ever tested, the untested at p = 1).
Detected on 9926 bars of 68978; 2826 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 3413 trades, E -0.151R, 90% CI [-0.182, -0.119], PF 0.75, total -513.9R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| AUDUSD@H1 | 3413 | -513.9 | 0.748 | 11 | ok |

_Run time 5 s._
