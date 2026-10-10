# midday_mean_reversion · REJECTED

Midday (lunch-break) mean reversion (reversal). Claim: with the detected side, 1.0 ATR within 2h.
Tracks: NAS100, US500, GER40, EURUSD, XAUUSD × M5, M15. Tested 2026-10-10, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.00 R, 90% CI top +0.02 < 0.1; as a trade -0.17R after costs on 25685

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 25714 | 2592 | +0.005 | [-0.011, +0.020] | 0.6342 |
| high | 10160 | 1956 | +0.001 | [-0.023, +0.026] | 0.9290 |
| low | 7599 | 1685 | +0.015 | [-0.011, +0.040] | 0.3414 |
| mid | 7955 | 2127 | -0.001 | [-0.025, +0.024] | 0.9525 |
| long | 11885 | 2254 | -0.000 | [-0.026, +0.025] | 0.9813 |
| short | 13829 | 2349 | +0.009 | [-0.014, +0.032] | 0.5265 |
| 1st half | 12856 | 1296 | -0.004 | [-0.027, +0.018] | 0.7456 |
| 2nd half | 12858 | 1296 | +0.014 | [-0.009, +0.036] | 0.3204 |
| EURUSD@M15 | 2587 | 2587 | +0.020 | [-0.010, +0.049] | 0.2722 |
| EURUSD@M5 | 2587 | 2587 | +0.030 | [-0.002, +0.062] | 0.1242 |
| GER40@M15 | 2542 | 2542 | -0.017 | [-0.044, +0.010] | 0.3098 |
| GER40@M5 | 2542 | 2542 | -0.012 | [-0.044, +0.020] | 0.5239 |
| NAS100@M15 | 2577 | 2577 | +0.012 | [-0.019, +0.043] | 0.5332 |
| NAS100@M5 | 2577 | 2577 | +0.023 | [-0.010, +0.055] | 0.2505 |
| US500@M15 | 2573 | 2573 | -0.013 | [-0.044, +0.019] | 0.5089 |
| US500@M5 | 2571 | 2571 | +0.013 | [-0.019, +0.045] | 0.5102 |
| XAUUSD@M15 | 2579 | 2579 | +0.003 | [-0.026, +0.032] | 0.8614 |
| XAUUSD@M5 | 2579 | 2579 | -0.013 | [-0.045, +0.019] | 0.5015 |

Target before stop: 45% of events vs 44% baseline (excess +0.004, 90% CI [-0.004, +0.012]).
FDR: p 0.6342, BH q 0.8736 over 219 tests (every formation ever tested, the untested at p = 1).
Detected on 25714 bars of 5224282; 25714 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 25685 trades, E -0.171R, 90% CI [-0.186, -0.155], PF 0.68, total -4387.7R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| NAS100@M5 | 2574 | -339.8 | 0.757 | 3 | ok |
| NAS100@M15 | 2577 | -284.2 | 0.786 | 0 | ok |
| US500@M5 | 2547 | -738.2 | 0.531 | 25 | ok |
| US500@M15 | 2571 | -573.1 | 0.61 | 3 | ok |
| GER40@M5 | 2542 | -528.5 | 0.628 | 0 | ok |
| GER40@M15 | 2542 | -336.6 | 0.697 | 0 | ok |
| EURUSD@M5 | 2587 | -438.5 | 0.703 | 0 | ok |
| EURUSD@M15 | 2587 | -274.4 | 0.778 | 0 | ok |
| XAUUSD@M5 | 2579 | -555.0 | 0.634 | 0 | ok |
| XAUUSD@M15 | 2579 | -319.5 | 0.743 | 0 | ok |

_Run time 82 s._
