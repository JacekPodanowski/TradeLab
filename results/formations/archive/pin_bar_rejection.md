# pin_bar_rejection · REJECTED

Pin bar (hammer / shooting star) at a 20-bar extreme (reversal). Claim: with the detected side, 0.5 ATR within 5 bars, in 50% of cases.
Tracks: XAUUSD, NAS100, EURUSD, GBPUSD, USDJPY, BTCUSD × M15, H1. Tested 2026-10-01, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.02 ATR, 90% CI top +0.01 < 0.1

## Event study

Excess = the move to the horizon's close in the claimed direction, in ATR, minus the baseline's move (bars of the same track at the same local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only). Day-clustered errors.

| group | events | days | excess ATR | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 20434 | 2596 | -0.021 | [-0.047, +0.005] | 0.1885 |
| high | 6834 | 2053 | -0.041 | [-0.083, +0.000] | 0.1039 |
| low | 7435 | 2062 | -0.009 | [-0.055, +0.037] | 0.7385 |
| mid | 6165 | 2197 | -0.012 | [-0.057, +0.032] | 0.6438 |
| long | 11188 | 2536 | -0.002 | [-0.037, +0.032] | 0.9062 |
| short | 9246 | 2488 | -0.043 | [-0.084, -0.002] | 0.0846 |
| 1st half | 10217 | 1273 | +0.030 | [-0.007, +0.067] | 0.1876 |
| 2nd half | 10217 | 1324 | -0.071 | [-0.108, -0.035] | 0.0014 |
| BTCUSD@H1 | 733 | 643 | -0.105 | [-0.232, +0.022] | 0.1750 |
| BTCUSD@M15 | 2841 | 1678 | +0.011 | [-0.050, +0.072] | 0.7717 |
| EURUSD@H1 | 700 | 642 | -0.077 | [-0.204, +0.050] | 0.3177 |
| EURUSD@M15 | 2810 | 1785 | +0.048 | [-0.018, +0.114] | 0.2341 |
| GBPUSD@H1 | 688 | 644 | -0.138 | [-0.263, -0.013] | 0.0698 |
| GBPUSD@M15 | 2785 | 1759 | -0.070 | [-0.135, -0.004] | 0.0804 |
| NAS100@H1 | 539 | 516 | +0.016 | [-0.167, +0.198] | 0.8862 |
| NAS100@M15 | 2409 | 1616 | +0.009 | [-0.078, +0.097] | 0.8619 |
| USDJPY@H1 | 651 | 607 | -0.082 | [-0.207, +0.042] | 0.2763 |
| USDJPY@M15 | 2709 | 1747 | +0.028 | [-0.036, +0.091] | 0.4713 |
| XAUUSD@H1 | 640 | 601 | +0.017 | [-0.117, +0.151] | 0.8330 |
| XAUUSD@M15 | 2929 | 1819 | -0.080 | [-0.138, -0.023] | 0.0215 |

Reached 0.5 ATR: 75% of events vs 73% baseline (excess +0.023, 90% CI [+0.018, +0.028]); claimed 50%.
FDR: p 0.1885, BH q 0.4112 over 72 tests (every formation ever tested, the untested at p = 1).
Detected on 21821 bars of 1877318; 20434 events after the no-overlap rule.

## Mini-backtest

Not run: the event study shows no edge that passes FDR.

_Run time 76 s._
