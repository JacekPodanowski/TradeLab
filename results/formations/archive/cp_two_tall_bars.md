# cp_two_tall_bars · REJECTED

Two tall up bars in a row (chart-pattern catalogue, #92) (continuation). Claim: with the detected side, 1.0 ATR within 1d.
Tracks: XAUUSD, NAS100, EURUSD, GBPUSD, USDJPY, BTCUSD, XTIUSD, US500, GER40 × H1, H4. Tested 2026-10-09, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.03 R, 90% CI top +0.05 < 0.1; as a trade -0.07R after costs on 8461

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 5849 | 2162 | +0.030 | [+0.006, +0.054] | 0.0376 |
| high | 2284 | 1190 | +0.006 | [-0.031, +0.044] | 0.7855 |
| low | 1805 | 1054 | +0.035 | [-0.007, +0.076] | 0.1664 |
| mid | 1760 | 1145 | +0.057 | [+0.016, +0.097] | 0.0202 |
| long | 5849 | 2162 | +0.030 | [+0.006, +0.054] | 0.0376 |
| 1st half | 2924 | 1127 | +0.061 | [+0.029, +0.093] | 0.0019 |
| 2nd half | 2925 | 1035 | -0.000 | [-0.036, +0.035] | 0.9818 |
| BTCUSD@H1 | 379 | 379 | +0.151 | [+0.067, +0.235] | 0.0032 |
| BTCUSD@H4 | 121 | 121 | +0.141 | [+0.002, +0.280] | 0.0964 |
| EURUSD@H1 | 592 | 592 | -0.035 | [-0.102, +0.032] | 0.3911 |
| EURUSD@H4 | 101 | 101 | +0.095 | [-0.052, +0.243] | 0.2871 |
| GBPUSD@H1 | 640 | 640 | +0.067 | [+0.002, +0.131] | 0.0880 |
| GBPUSD@H4 | 118 | 118 | +0.029 | [-0.111, +0.169] | 0.7302 |
| GER40@H1 | 508 | 508 | -0.002 | [-0.074, +0.071] | 0.9721 |
| GER40@H4 | 80 | 80 | +0.032 | [-0.126, +0.191] | 0.7372 |
| NAS100@H1 | 688 | 688 | +0.039 | [-0.024, +0.101] | 0.3072 |
| NAS100@H4 | 106 | 106 | +0.018 | [-0.134, +0.169] | 0.8459 |
| US500@H1 | 664 | 664 | -0.014 | [-0.077, +0.049] | 0.7150 |
| US500@H4 | 100 | 100 | -0.026 | [-0.182, +0.130] | 0.7825 |
| USDJPY@H1 | 426 | 426 | +0.021 | [-0.058, +0.100] | 0.6556 |
| USDJPY@H4 | 88 | 88 | +0.018 | [-0.145, +0.181] | 0.8568 |
| XAUUSD@H1 | 535 | 535 | +0.038 | [-0.032, +0.107] | 0.3748 |
| XAUUSD@H4 | 97 | 97 | -0.079 | [-0.229, +0.071] | 0.3825 |
| XTIUSD@H1 | 535 | 535 | +0.036 | [-0.034, +0.106] | 0.3974 |
| XTIUSD@H4 | 71 | 71 | +0.094 | [-0.092, +0.279] | 0.4023 |

Target before stop: 50% of events vs 48% baseline (excess +0.018, 90% CI [+0.006, +0.030]).
FDR: p 0.0376, BH q 0.2161 over 201 tests (every formation ever tested, the untested at p = 1).
Detected on 8391 bars of 721882; 5849 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 8461 trades, E -0.071R, 90% CI [-0.092, -0.051], PF 0.86, total -604.6R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@H1 | 761 | -55.2 | 0.856 | 1 | ok |
| XAUUSD@H4 | 138 | -10.1 | 0.841 | 0 | ok |
| NAS100@H1 | 1042 | -52.5 | 0.897 | 3 | ok |
| NAS100@H4 | 151 | -2.3 | 0.962 | 3 | ok |
| EURUSD@H1 | 891 | -109.5 | 0.777 | 0 | ok |
| EURUSD@H4 | 152 | +7.4 | 1.117 | 1 | ok |
| GBPUSD@H1 | 943 | -30.6 | 0.935 | 1 | ok |
| GBPUSD@H4 | 166 | -11.5 | 0.855 | 0 | ok |
| USDJPY@H1 | 577 | -25.8 | 0.911 | 0 | ok |
| USDJPY@H4 | 123 | +5.1 | 1.096 | 1 | ok |
| BTCUSD@H1 | 582 | -61.2 | 0.788 | 3 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| BTCUSD@H4 | 164 | +1.9 | 1.028 | 0 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| XTIUSD@H1 | 768 | -86.3 | 0.783 | 2 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |
| XTIUSD@H4 | 86 | -4.9 | 0.877 | 1 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |
| US500@H1 | 961 | -144.1 | 0.713 | 4 | ok |
| US500@H4 | 150 | -21.7 | 0.676 | 4 | ok |
| GER40@H1 | 707 | -3.0 | 0.991 | 0 | ok |
| GER40@H4 | 99 | -0.3 | 0.993 | 0 | ok |

_Run time 412 s._
