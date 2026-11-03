# asia_range_sweep_reclaim · REJECTED

Asian-session range sweep and reclaim (XAUUSD) (reversal). Claim: with the detected side, 2.0 ATR within 24 bars.
Tracks: XAUUSD × M5, M15. Tested 2026-11-03, period 2016-05 .. 2026-05 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.06 R, 90% CI top -0.02 < 0.1; as a trade -0.31R after costs on 7442

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 4394 | 1855 | -0.057 | [-0.097, -0.017] | 0.0185 |
| high | 1440 | 759 | -0.103 | [-0.171, -0.035] | 0.0130 |
| low | 1668 | 852 | -0.050 | [-0.111, +0.011] | 0.1782 |
| mid | 1286 | 809 | -0.015 | [-0.088, +0.059] | 0.7438 |
| long | 2111 | 999 | -0.055 | [-0.115, +0.004] | 0.1244 |
| short | 2283 | 1083 | -0.059 | [-0.114, -0.004] | 0.0787 |
| 1st half | 2197 | 935 | -0.069 | [-0.126, -0.012] | 0.0450 |
| 2nd half | 2197 | 920 | -0.045 | [-0.101, +0.011] | 0.1868 |
| XAUUSD@M15 | 1921 | 1724 | -0.051 | [-0.103, +0.001] | 0.1073 |
| XAUUSD@M5 | 2473 | 1814 | -0.062 | [-0.108, -0.016] | 0.0271 |

Target before stop: 31% of events vs 33% baseline (excess -0.021, 90% CI [-0.034, -0.008]).
FDR: p 0.0185, BH q 0.1701 over 634 tests (every formation ever tested, the untested at p = 1).
Detected on 14981 bars of 1046916; 4394 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 7442 trades, E -0.309R, 90% CI [-0.340, -0.278], PF 0.61, total -2298.2R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@M5 | 4490 | -1622.0 | 0.559 | 3 | ok |
| XAUUSD@M15 | 2952 | -676.3 | 0.7 | 0 | ok |

_Run time 26 s._
