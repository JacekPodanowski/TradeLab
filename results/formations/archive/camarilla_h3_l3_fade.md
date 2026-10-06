# camarilla_h3_l3_fade · REJECTED

Price turns back at yesterday's Camarilla H3 / L3 level (reversal). Claim: with the detected side, 1.0 ATR within 2h.
Tracks: XAUUSD, NAS100, EURUSD, GBPUSD, USDJPY, XTIUSD, BTCUSD × M15. Tested 2026-10-06, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.00 R, 90% CI top +0.00 < 0.1; as a trade -0.24R after costs on 64275

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 42863 | 2604 | -0.004 | [-0.012, +0.004] | 0.4025 |
| high | 15506 | 2377 | -0.002 | [-0.016, +0.011] | 0.7657 |
| low | 14313 | 2295 | -0.001 | [-0.015, +0.013] | 0.9026 |
| mid | 13044 | 2460 | -0.009 | [-0.023, +0.005] | 0.2733 |
| long | 21394 | 2574 | -0.008 | [-0.019, +0.004] | 0.2569 |
| short | 21469 | 2582 | -0.000 | [-0.011, +0.011] | 0.9710 |
| 1st half | 21431 | 1348 | -0.008 | [-0.019, +0.004] | 0.2611 |
| 2nd half | 21432 | 1257 | -0.000 | [-0.011, +0.011] | 0.9625 |
| BTCUSD@M15 | 6045 | 2000 | -0.006 | [-0.026, +0.015] | 0.6458 |
| EURUSD@M15 | 6409 | 2330 | -0.006 | [-0.025, +0.014] | 0.6417 |
| GBPUSD@M15 | 6270 | 2334 | -0.001 | [-0.022, +0.020] | 0.9189 |
| NAS100@M15 | 6043 | 2272 | +0.019 | [-0.001, +0.039] | 0.1228 |
| USDJPY@M15 | 6373 | 2301 | -0.027 | [-0.047, -0.007] | 0.0283 |
| XAUUSD@M15 | 6428 | 2276 | -0.029 | [-0.048, -0.009] | 0.0150 |
| XTIUSD@M15 | 5295 | 2002 | +0.028 | [+0.006, +0.050] | 0.0350 |

Target before stop: 44% of events vs 44% baseline (excess +0.002, 90% CI [-0.002, +0.006]).
FDR: p 0.4025, BH q 0.7653 over 116 tests (every formation ever tested, the untested at p = 1).
Detected on 95883 bars of 1777407; 42863 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 64275 trades, E -0.236R, 90% CI [-0.244, -0.229], PF 0.59, total -15198.5R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@M15 | 9626 | -2127.4 | 0.608 | 13 | ok |
| NAS100@M15 | 9181 | -1373.6 | 0.718 | 7 | ok |
| EURUSD@M15 | 9775 | -1839.8 | 0.666 | 17 | ok |
| GBPUSD@M15 | 9611 | -1739.6 | 0.676 | 16 | ok |
| USDJPY@M15 | 9341 | -2282.7 | 0.586 | 26 | ok |
| XTIUSD@M15 | 8433 | -2622.8 | 0.479 | 20 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |
| BTCUSD@M15 | 8308 | -3212.6 | 0.393 | 654 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |

_Run time 194 s._
