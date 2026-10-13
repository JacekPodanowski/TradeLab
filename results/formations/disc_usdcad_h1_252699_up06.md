# disc_usdcad_h1_252699_up06 · REJECTED

A steady fall of 3.5 ATR over 12 bars, before a 2-ATR move up within 6 bars (USDCAD H1) (reversal). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: USDCAD × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: doesn't pay: excess +0.05 R (q 0.590), but as a trade -0.09R after costs, 90% CI top -0.04 < 0 on 1396

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 962 | 875 | +0.053 | [-0.011, +0.117] | 0.1730 |
| high | 317 | 298 | +0.035 | [-0.075, +0.144] | 0.6040 |
| low | 356 | 337 | +0.029 | [-0.078, +0.135] | 0.6586 |
| mid | 289 | 272 | +0.103 | [-0.013, +0.219] | 0.1438 |
| long | 962 | 875 | +0.053 | [-0.011, +0.117] | 0.1730 |
| 1st half | 481 | 434 | +0.043 | [-0.046, +0.131] | 0.4275 |
| 2nd half | 481 | 441 | +0.063 | [-0.029, +0.156] | 0.2603 |
| USDCAD@H1 | 962 | 875 | +0.053 | [-0.011, +0.117] | 0.1730 |

Target before stop: 21% of events vs 20% baseline (excess +0.012, 90% CI [-0.009, +0.033]).
FDR: p 0.1730, BH q 0.5897 over 465 tests (every formation ever tested, the untested at p = 1).
Detected on 2303 bars of 68977; 962 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 1396 trades, E -0.089R, 90% CI [-0.143, -0.036], PF 0.84, total -124.8R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| USDCAD@H1 | 1396 | -124.8 | 0.844 | 1 | ok |

_Run time 5 s._
