# manipulation_candle_sweep_reclaim · REJECTED

Manipulation candle sweep-and-reclaim (reversal). Claim: with the detected side, 1.0 ATR within 10 bars.
Tracks: XAUUSD, XTIUSD × M30, H1, H4. Tested 2026-11-11, period 2016-05 .. 2026-05 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.00 R, 90% CI top +0.00 < 0.1; as a trade -0.14R after costs on 81394

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 49813 | 2582 | -0.003 | [-0.009, +0.003] | 0.4468 |
| high | 16748 | 1876 | -0.007 | [-0.017, +0.004] | 0.2960 |
| low | 19039 | 2028 | -0.004 | [-0.014, +0.006] | 0.5475 |
| mid | 14026 | 2168 | +0.003 | [-0.009, +0.014] | 0.7038 |
| long | 24920 | 2582 | -0.000 | [-0.012, +0.012] | 0.9799 |
| short | 24893 | 2581 | -0.006 | [-0.017, +0.006] | 0.4469 |
| 1st half | 24906 | 1376 | -0.007 | [-0.015, +0.002] | 0.1993 |
| 2nd half | 24907 | 1207 | +0.001 | [-0.008, +0.010] | 0.8436 |
| XAUUSD@H1 | 8415 | 2580 | -0.021 | [-0.035, -0.006] | 0.0195 |
| XAUUSD@H4 | 1889 | 1455 | -0.019 | [-0.052, +0.014] | 0.3346 |
| XAUUSD@M30 | 16862 | 2582 | -0.004 | [-0.014, +0.007] | 0.5674 |
| XTIUSD@H1 | 7107 | 2248 | -0.009 | [-0.025, +0.007] | 0.3450 |
| XTIUSD@H4 | 1611 | 1250 | +0.017 | [-0.021, +0.055] | 0.4598 |
| XTIUSD@M30 | 13929 | 2258 | +0.012 | [+0.001, +0.023] | 0.0789 |

Target before stop: 46% of events vs 46% baseline (excess -0.003, 90% CI [-0.006, +0.000]).
FDR: p 0.4468, BH q 0.8180 over 681 tests (every formation ever tested, the untested at p = 1).
Detected on 157718 bars of 382071; 49813 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 81394 trades, E -0.145R, 90% CI [-0.150, -0.139], PF 0.73, total -11778.3R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@M30 | 26635 | -3421.0 | 0.76 | 28 | ok |
| XAUUSD@H1 | 13471 | -1487.2 | 0.792 | 13 | ok |
| XAUUSD@H4 | 3664 | -308.5 | 0.84 | 6 | ok |
| XTIUSD@M30 | 22684 | -4665.5 | 0.636 | 34 | 14 of 120 months without bars (2016-05 .. 2017-06); 1 thin months (2017-07) |
| XTIUSD@H1 | 11655 | -1628.8 | 0.739 | 17 | 14 of 120 months without bars (2016-05 .. 2017-06); 1 thin months (2017-07) |
| XTIUSD@H4 | 3285 | -267.2 | 0.846 | 6 | 14 of 120 months without bars (2016-05 .. 2017-06); 1 thin months (2017-07) |

_Run time 49 s._
