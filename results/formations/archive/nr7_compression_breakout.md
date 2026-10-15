# nr7_compression_breakout · REJECTED

NR7 narrow-range compression breakout (breakout). Claim: with the detected side, 1.0 ATR within 10 bars.
Tracks: XAUUSD, NAS100, XTIUSD, EURUSD × H1, H4. Tested 2026-10-15, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.01 R, 90% CI top +0.00 < 0.1; as a trade -0.12R after costs on 18474

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 17331 | 2591 | -0.011 | [-0.023, +0.001] | 0.1294 |
| high | 5789 | 1826 | -0.018 | [-0.038, +0.002] | 0.1388 |
| low | 6565 | 1985 | +0.002 | [-0.018, +0.021] | 0.8850 |
| mid | 4977 | 2029 | -0.019 | [-0.042, +0.003] | 0.1514 |
| long | 8871 | 2532 | -0.012 | [-0.030, +0.006] | 0.2653 |
| short | 8460 | 2538 | -0.010 | [-0.029, +0.009] | 0.3949 |
| 1st half | 8665 | 1333 | -0.005 | [-0.021, +0.012] | 0.6373 |
| 2nd half | 8666 | 1259 | -0.017 | [-0.034, -0.000] | 0.0974 |
| EURUSD@H1 | 3817 | 2301 | -0.059 | [-0.084, -0.035] | 0.0001 |
| EURUSD@H4 | 845 | 819 | +0.070 | [+0.014, +0.126] | 0.0393 |
| NAS100@H1 | 3710 | 2292 | +0.006 | [-0.017, +0.030] | 0.6671 |
| NAS100@H4 | 832 | 805 | +0.010 | [-0.047, +0.066] | 0.7795 |
| XAUUSD@H1 | 3662 | 2256 | -0.013 | [-0.038, +0.012] | 0.3872 |
| XAUUSD@H4 | 833 | 812 | -0.004 | [-0.061, +0.052] | 0.9002 |
| XTIUSD@H1 | 2952 | 1883 | -0.010 | [-0.038, +0.018] | 0.5718 |
| XTIUSD@H4 | 680 | 662 | +0.039 | [-0.023, +0.102] | 0.2983 |

Target before stop: 44% of events vs 45% baseline (excess -0.006, 90% CI [-0.012, +0.000]).
FDR: p 0.1294, BH q 0.5363 over 551 tests (every formation ever tested, the untested at p = 1).
Detected on 24182 bars of 316189; 17331 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 18474 trades, E -0.117R, 90% CI [-0.128, -0.105], PF 0.78, total -2153.4R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@H1 | 3845 | -419.7 | 0.792 | 11 | ok |
| XAUUSD@H4 | 1135 | -54.7 | 0.907 | 0 | ok |
| NAS100@H1 | 3647 | -561.7 | 0.693 | 9 | ok |
| NAS100@H4 | 1170 | -85.6 | 0.858 | 0 | ok |
| XTIUSD@H1 | 2910 | -401.0 | 0.732 | 21 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |
| XTIUSD@H4 | 931 | -65.1 | 0.866 | 0 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |
| EURUSD@H1 | 3697 | -597.9 | 0.703 | 16 | ok |
| EURUSD@H4 | 1139 | +32.3 | 1.059 | 0 | ok |

_Run time 42 s._
