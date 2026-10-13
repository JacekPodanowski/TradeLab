# disc_gbpusd_h1_252699_down04 · REJECTED

A steady fall of 2.0 ATR over 12 bars, before a 2-ATR move down within 6 bars (GBPUSD H1) (continuation). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: GBPUSD × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.02 R, 90% CI top +0.02 < 0.1; as a trade -0.12R after costs on 2955

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 2401 | 1722 | -0.024 | [-0.063, +0.016] | 0.3298 |
| high | 740 | 583 | -0.064 | [-0.133, +0.006] | 0.1303 |
| low | 923 | 736 | +0.004 | [-0.062, +0.069] | 0.9282 |
| mid | 738 | 600 | -0.017 | [-0.086, +0.052] | 0.6814 |
| short | 2401 | 1722 | -0.024 | [-0.063, +0.016] | 0.3298 |
| 1st half | 1200 | 865 | +0.029 | [-0.029, +0.087] | 0.4168 |
| 2nd half | 1201 | 857 | -0.076 | [-0.130, -0.021] | 0.0220 |
| GBPUSD@H1 | 2401 | 1722 | -0.024 | [-0.063, +0.016] | 0.3298 |

Target before stop: 19% of events vs 19% baseline (excess -0.004, 90% CI [-0.017, +0.009]).
FDR: p 0.3298, BH q 0.7558 over 315 tests (every formation ever tested, the untested at p = 1).
Detected on 7331 bars of 68977; 2401 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 2955 trades, E -0.117R, 90% CI [-0.152, -0.081], PF 0.80, total -345.1R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| GBPUSD@H1 | 2955 | -345.1 | 0.801 | 2 | ok |

_Run time 6 s._
