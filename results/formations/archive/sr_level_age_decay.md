# sr_level_age_decay · REJECTED

Support/resistance level age decay (penetration of stale levels) (continuation). Claim: against the detected side, 1.0 ATR within 10 bars.
Tracks: EURUSD, GBPUSD, XAUUSD, NAS100, US500, XTIUSD × M5, M15, H1, H4. Tested 2026-10-14, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.00 R, 90% CI top +0.01 < 0.1; as a trade -0.31R after costs on 344510

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 264519 | 2605 | +0.005 | [+0.002, +0.008] | 0.0078 |
| high | 86849 | 2536 | +0.005 | [-0.000, +0.010] | 0.1256 |
| low | 96670 | 2470 | +0.002 | [-0.003, +0.007] | 0.4322 |
| mid | 81000 | 2562 | +0.008 | [+0.002, +0.013] | 0.0190 |
| long | 131313 | 2602 | +0.005 | [-0.000, +0.010] | 0.1254 |
| short | 133206 | 2602 | +0.005 | [-0.001, +0.010] | 0.1515 |
| 1st half | 132258 | 1330 | +0.005 | [+0.001, +0.009] | 0.0567 |
| 2nd half | 132261 | 1276 | +0.005 | [+0.001, +0.009] | 0.0635 |
| EURUSD@H1 | 2866 | 1282 | +0.032 | [+0.005, +0.059] | 0.0472 |
| EURUSD@H4 | 706 | 589 | -0.027 | [-0.085, +0.032] | 0.4512 |
| EURUSD@M15 | 10737 | 1824 | +0.007 | [-0.007, +0.020] | 0.4057 |
| EURUSD@M5 | 33534 | 2456 | +0.013 | [+0.005, +0.021] | 0.0085 |
| GBPUSD@H1 | 2911 | 1304 | +0.002 | [-0.025, +0.029] | 0.9133 |
| GBPUSD@H4 | 590 | 476 | -0.046 | [-0.108, +0.016] | 0.2177 |
| GBPUSD@M15 | 10595 | 1837 | +0.021 | [+0.007, +0.035] | 0.0138 |
| GBPUSD@M5 | 33703 | 2463 | +0.006 | [-0.002, +0.014] | 0.1868 |
| NAS100@H1 | 2265 | 1072 | +0.008 | [-0.021, +0.038] | 0.6465 |
| NAS100@H4 | 586 | 469 | +0.028 | [-0.034, +0.090] | 0.4636 |
| NAS100@M15 | 9254 | 1684 | -0.005 | [-0.019, +0.010] | 0.6085 |
| NAS100@M5 | 29598 | 2397 | +0.005 | [-0.003, +0.014] | 0.3135 |
| US500@H1 | 2439 | 1116 | +0.024 | [-0.004, +0.051] | 0.1660 |
| US500@H4 | 513 | 402 | +0.019 | [-0.049, +0.086] | 0.6495 |
| US500@M15 | 9754 | 1713 | -0.006 | [-0.020, +0.009] | 0.5224 |
| US500@M5 | 29733 | 2397 | -0.001 | [-0.010, +0.008] | 0.8839 |
| XAUUSD@H1 | 2781 | 1259 | -0.000 | [-0.028, +0.027] | 0.9840 |
| XAUUSD@H4 | 593 | 499 | +0.015 | [-0.048, +0.078] | 0.6962 |
| XAUUSD@M15 | 10427 | 1729 | -0.007 | [-0.020, +0.007] | 0.4260 |
| XAUUSD@M5 | 32916 | 2424 | +0.010 | [+0.002, +0.018] | 0.0346 |
| XTIUSD@H1 | 2359 | 1075 | +0.008 | [-0.022, +0.039] | 0.6496 |
| XTIUSD@H4 | 519 | 424 | -0.026 | [-0.094, +0.041] | 0.5195 |
| XTIUSD@M15 | 8616 | 1518 | -0.005 | [-0.021, +0.011] | 0.6204 |
| XTIUSD@M5 | 26524 | 2112 | -0.004 | [-0.013, +0.006] | 0.5170 |

Target before stop: 47% of events vs 47% baseline (excess +0.002, 90% CI [+0.001, +0.004]).
FDR: p 0.0078, BH q 0.1155 over 531 tests (every formation ever tested, the untested at p = 1).
Detected on 553706 bars of 6617420; 264519 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 344510 trades, E -0.311R, 90% CI [-0.315, -0.307], PF 0.50, total -107266.1R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| EURUSD@M5 | 44724 | -14368.5 | 0.504 | 127 | ok |
| EURUSD@M15 | 13613 | -2706.2 | 0.654 | 26 | ok |
| EURUSD@H1 | 3578 | -314.6 | 0.83 | 5 | ok |
| EURUSD@H4 | 1145 | -44.2 | 0.924 | 1 | ok |
| GBPUSD@M5 | 45271 | -13166.0 | 0.535 | 281 | ok |
| GBPUSD@M15 | 13528 | -2280.0 | 0.697 | 29 | ok |
| GBPUSD@H1 | 3615 | -342.3 | 0.817 | 4 | ok |
| GBPUSD@H4 | 935 | -71.9 | 0.855 | 2 | ok |
| XAUUSD@M5 | 43221 | -13522.1 | 0.5 | 96 | ok |
| XAUUSD@M15 | 13302 | -2538.3 | 0.661 | 11 | ok |
| XAUUSD@H1 | 3496 | -321.8 | 0.822 | 3 | ok |
| XAUUSD@H4 | 913 | -77.6 | 0.84 | 0 | ok |
| NAS100@M5 | 37370 | -12030.4 | 0.465 | 2642 | ok |
| NAS100@M15 | 11586 | -2680.2 | 0.585 | 259 | ok |
| NAS100@H1 | 2817 | -246.8 | 0.826 | 5 | ok |
| NAS100@H4 | 910 | -76.3 | 0.84 | 1 | ok |
| US500@M5 | 36746 | -16830.9 | 0.304 | 5315 | ok |
| US500@M15 | 12403 | -4543.4 | 0.405 | 701 | ok |
| US500@H1 | 3106 | -579.7 | 0.654 | 12 | ok |
| US500@H4 | 762 | -65.0 | 0.836 | 3 | ok |
| XTIUSD@M5 | 36218 | -16427.4 | 0.347 | 842 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |
| XTIUSD@M15 | 11457 | -3425.8 | 0.509 | 20 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |
| XTIUSD@H1 | 2996 | -508.8 | 0.691 | 3 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |
| XTIUSD@H4 | 798 | -97.8 | 0.777 | 0 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |

_Run time 517 s._
