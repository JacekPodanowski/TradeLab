# thestrat_momo_stack · REJECTED

TheStrat momentum-stack pullback continuation (continuation). Claim: with the detected side, 1.0 ATR within 10 bars.
Tracks: XAUUSD, NAS100, EURUSD, GBPUSD, USDJPY, BTCUSD, XTIUSD × M15, M30, H1, H4. Tested 2026-10-16, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: moves the other way: excess -0.01 R (q 0.029); the inverse thestrat_momo_stack_inverse: rejected

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 95740 | 2605 | -0.011 | [-0.016, -0.005] | 0.0015 |
| high | 32246 | 2455 | -0.018 | [-0.027, -0.009] | 0.0011 |
| low | 35079 | 2445 | -0.003 | [-0.013, +0.006] | 0.5698 |
| mid | 28415 | 2547 | -0.011 | [-0.021, -0.002] | 0.0556 |
| long | 49132 | 2603 | -0.004 | [-0.012, +0.004] | 0.4542 |
| short | 46608 | 2603 | -0.018 | [-0.026, -0.009] | 0.0005 |
| 1st half | 47870 | 1365 | -0.013 | [-0.021, -0.005] | 0.0063 |
| 2nd half | 47870 | 1241 | -0.008 | [-0.016, -0.000] | 0.0811 |
| BTCUSD@H1 | 1759 | 1305 | +0.031 | [-0.009, +0.070] | 0.1992 |
| BTCUSD@H4 | 425 | 396 | +0.070 | [-0.008, +0.148] | 0.1417 |
| BTCUSD@M15 | 7194 | 2220 | +0.004 | [-0.018, +0.026] | 0.7617 |
| BTCUSD@M30 | 3579 | 1904 | -0.015 | [-0.044, +0.015] | 0.4112 |
| EURUSD@H1 | 2063 | 1551 | -0.071 | [-0.106, -0.036] | 0.0008 |
| EURUSD@H4 | 387 | 364 | +0.002 | [-0.080, +0.084] | 0.9721 |
| EURUSD@M15 | 8367 | 2525 | -0.040 | [-0.057, -0.023] | 0.0001 |
| EURUSD@M30 | 4172 | 2194 | -0.035 | [-0.058, -0.011] | 0.0177 |
| GBPUSD@H1 | 2036 | 1512 | -0.038 | [-0.072, -0.003] | 0.0715 |
| GBPUSD@H4 | 359 | 338 | +0.010 | [-0.075, +0.096] | 0.8434 |
| GBPUSD@M15 | 8236 | 2527 | -0.042 | [-0.059, -0.025] | 0.0000 |
| GBPUSD@M30 | 4076 | 2176 | -0.010 | [-0.033, +0.014] | 0.5122 |
| NAS100@H1 | 1891 | 1447 | +0.012 | [-0.023, +0.048] | 0.5680 |
| NAS100@H4 | 375 | 348 | -0.021 | [-0.103, +0.061] | 0.6717 |
| NAS100@M15 | 7763 | 2515 | +0.004 | [-0.013, +0.021] | 0.7113 |
| NAS100@M30 | 3858 | 2100 | -0.015 | [-0.040, +0.010] | 0.3290 |
| USDJPY@H1 | 2037 | 1490 | +0.022 | [-0.013, +0.057] | 0.2979 |
| USDJPY@H4 | 380 | 356 | +0.098 | [+0.014, +0.183] | 0.0558 |
| USDJPY@M15 | 7880 | 2511 | +0.016 | [-0.002, +0.033] | 0.1346 |
| USDJPY@M30 | 4094 | 2168 | +0.010 | [-0.014, +0.034] | 0.4979 |
| XAUUSD@H1 | 1929 | 1472 | -0.019 | [-0.055, +0.017] | 0.3862 |
| XAUUSD@H4 | 363 | 334 | +0.028 | [-0.057, +0.113] | 0.5824 |
| XAUUSD@M15 | 7877 | 2496 | -0.017 | [-0.034, +0.001] | 0.1124 |
| XAUUSD@M30 | 3734 | 2080 | +0.009 | [-0.016, +0.034] | 0.5536 |
| XTIUSD@H1 | 1530 | 1201 | -0.009 | [-0.049, +0.032] | 0.7223 |
| XTIUSD@H4 | 297 | 271 | -0.060 | [-0.153, +0.034] | 0.2945 |
| XTIUSD@M15 | 6018 | 2125 | -0.023 | [-0.043, -0.003] | 0.0609 |
| XTIUSD@M30 | 3061 | 1734 | +0.022 | [-0.006, +0.051] | 0.1918 |

Target before stop: 46% of events vs 46% baseline (excess -0.003, 90% CI [-0.006, -0.000]).
FDR: p 0.0015, BH q 0.0289 over 567 tests (every formation ever tested, the untested at p = 1).
Detected on 113007 bars of 3251948; 95740 events after the no-overlap rule.

## Mini-backtest

Not run for this claim: the market moves the other way. The inverse was tested as a trade: [thestrat_momo_stack_inverse](thestrat_momo_stack_inverse.md) (rejected).

_Run time 193 s._
