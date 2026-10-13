# disc_xauusd_h1_252699_down03 · REJECTED

A steady rise of 2.2 ATR over 12 bars, before a 2-ATR move down within 6 bars (XAUUSD H1) (reversal). Claim: with the detected side, 2.0 ATR within 6 bars.
Tracks: XAUUSD × H1. Tested 2026-10-13, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.04 R, 90% CI top +0.01 < 0.1; as a trade -0.12R after costs on 3215

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 2.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 2219 | 1626 | -0.036 | [-0.078, +0.005] | 0.1510 |
| high | 656 | 522 | -0.108 | [-0.182, -0.034] | 0.0167 |
| low | 855 | 688 | -0.052 | [-0.120, +0.017] | 0.2151 |
| mid | 708 | 598 | +0.049 | [-0.023, +0.121] | 0.2655 |
| short | 2219 | 1626 | -0.036 | [-0.078, +0.005] | 0.1510 |
| 1st half | 1109 | 820 | -0.029 | [-0.088, +0.031] | 0.4283 |
| 2nd half | 1110 | 807 | -0.044 | [-0.103, +0.014] | 0.2149 |
| XAUUSD@H1 | 2219 | 1626 | -0.036 | [-0.078, +0.005] | 0.1510 |

Target before stop: 17% of events vs 19% baseline (excess -0.021, 90% CI [-0.034, -0.008]).
FDR: p 0.1510, BH q - over 284 tests (every formation ever tested, the untested at p = 1).
Detected on 6827 bars of 65510; 2219 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 2.0 ATR, closed at the horizon), after costs: 3215 trades, E -0.124R, 90% CI [-0.159, -0.089], PF 0.79, total -399.9R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@H1 | 3215 | -399.9 | 0.79 | 2 | ok |

_Run time 6 s._
