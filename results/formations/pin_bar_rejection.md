# pin_bar_rejection · REJECTED

Pin bar (hammer / shooting star) at a 20-bar extreme (reversal). Claim: with the detected side, 0.5 ATR within 5 bars, in 50% of cases.
Tracks: XAUUSD, NAS100, EURUSD, GBPUSD, USDJPY, BTCUSD × M15, H1. Tested 2026-10-01, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.02 ATR, 95% CI top +0.01 < 0.1

## Event study

Excess = the move to the horizon's close in the claimed direction, in ATR, minus the baseline's move (bars of the same track at the same local hour and ATR tercile of that hour in the year). Day-clustered errors.

| group | events | days | excess ATR | 95% CI | p |
|---|---|---|---|---|---|
| **all** | 20456 | 2596 | -0.022 | [-0.053, +0.010] | 0.1735 |
| high | 6622 | 2006 | -0.032 | [-0.079, +0.016] | 0.1928 |
| low | 6950 | 2029 | -0.031 | [-0.090, +0.029] | 0.3145 |
| mid | 6884 | 2244 | -0.003 | [-0.054, +0.048] | 0.9055 |
| long | 11202 | 2536 | -0.001 | [-0.042, +0.040] | 0.9626 |
| short | 9254 | 2488 | -0.047 | [-0.096, +0.002] | 0.0624 |
| 1st half | 10228 | 1271 | +0.026 | [-0.018, +0.070] | 0.2503 |
| 2nd half | 10228 | 1325 | -0.069 | [-0.113, -0.025] | 0.0020 |
| BTCUSD@H1 | 741 | 651 | -0.109 | [-0.261, +0.043] | 0.1611 |
| BTCUSD@M15 | 2851 | 1683 | +0.005 | [-0.068, +0.078] | 0.8841 |
| EURUSD@H1 | 700 | 642 | -0.077 | [-0.229, +0.075] | 0.3194 |
| EURUSD@M15 | 2810 | 1785 | +0.045 | [-0.034, +0.125] | 0.2658 |
| GBPUSD@H1 | 688 | 644 | -0.138 | [-0.287, +0.011] | 0.0700 |
| GBPUSD@M15 | 2785 | 1759 | -0.066 | [-0.144, +0.013] | 0.0997 |
| NAS100@H1 | 540 | 517 | +0.003 | [-0.214, +0.219] | 0.9818 |
| NAS100@M15 | 2409 | 1616 | +0.011 | [-0.094, +0.115] | 0.8426 |
| USDJPY@H1 | 651 | 607 | -0.077 | [-0.225, +0.071] | 0.3065 |
| USDJPY@M15 | 2709 | 1747 | +0.026 | [-0.049, +0.102] | 0.4902 |
| XAUUSD@H1 | 643 | 602 | +0.021 | [-0.137, +0.179] | 0.7932 |
| XAUUSD@M15 | 2929 | 1819 | -0.080 | [-0.149, -0.012] | 0.0212 |

Reached 0.5 ATR: 75% of events vs 73% baseline (excess +0.023, 95% CI [+0.017, +0.029]); claimed 50%.
FDR: p 0.1735, BH q 0.4798 over 47 tests (every formation ever tested, the untested at p = 1).
Detected on 21846 bars of 1877318; 20456 events after the no-overlap rule.

## Mini-backtest

Not run: the event study shows no edge that passes FDR.

_Run time 16 s._
