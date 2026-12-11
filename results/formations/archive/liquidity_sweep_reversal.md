# liquidity_sweep_reversal · REJECTED

Liquidity sweep reversal (SMC sweep of recent swing extreme) (reversal). Claim: with the detected side, 1.0 ATR within 15 bars.
Tracks: XAUUSD, NAS100, EURUSD, GBPUSD, USDJPY × M5, M15, H1. Tested 2026-11-08, period 2016-05 .. 2026-05 (the 6-month holdout untouched).

**Verdict:** rejected: edge +0.01 R (q 0.000) doesn't pay: -0.30R after costs; with a 1.65-ATR stop -0.19R

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 228378 | 2606 | +0.011 | [+0.007, +0.014] | 0.0000 |
| high | 74251 | 2549 | +0.013 | [+0.006, +0.020] | 0.0012 |
| low | 84662 | 2499 | +0.005 | [-0.001, +0.011] | 0.1971 |
| mid | 69465 | 2577 | +0.015 | [+0.008, +0.022] | 0.0002 |
| long | 110905 | 2604 | +0.013 | [+0.007, +0.019] | 0.0002 |
| short | 117473 | 2606 | +0.008 | [+0.003, +0.014] | 0.0095 |
| 1st half | 114186 | 1331 | +0.014 | [+0.009, +0.019] | 0.0000 |
| 2nd half | 114192 | 1276 | +0.007 | [+0.001, +0.013] | 0.0412 |
| EURUSD@H1 | 2978 | 2322 | +0.021 | [-0.009, +0.051] | 0.2516 |
| EURUSD@M15 | 11363 | 2597 | +0.010 | [-0.005, +0.025] | 0.2613 |
| EURUSD@M5 | 32253 | 2603 | +0.026 | [+0.016, +0.035] | 0.0000 |
| GBPUSD@H1 | 2974 | 2326 | +0.004 | [-0.026, +0.034] | 0.8225 |
| GBPUSD@M15 | 11197 | 2596 | +0.005 | [-0.010, +0.021] | 0.5737 |
| GBPUSD@M5 | 32753 | 2602 | +0.023 | [+0.014, +0.032] | 0.0000 |
| NAS100@H1 | 2875 | 2245 | +0.001 | [-0.029, +0.032] | 0.9352 |
| NAS100@M15 | 10621 | 2581 | -0.008 | [-0.023, +0.008] | 0.4132 |
| NAS100@M5 | 30596 | 2584 | -0.002 | [-0.012, +0.007] | 0.7062 |
| USDJPY@H1 | 2833 | 2217 | -0.028 | [-0.059, +0.003] | 0.1367 |
| USDJPY@M15 | 11034 | 2596 | +0.023 | [+0.007, +0.038] | 0.0180 |
| USDJPY@M5 | 31764 | 2605 | +0.013 | [+0.003, +0.022] | 0.0266 |
| XAUUSD@H1 | 2710 | 2185 | -0.029 | [-0.061, +0.002] | 0.1277 |
| XAUUSD@M15 | 10824 | 2588 | -0.004 | [-0.020, +0.011] | 0.6547 |
| XAUUSD@M5 | 31603 | 2589 | +0.009 | [-0.000, +0.018] | 0.1093 |

Target before stop: 50% of events vs 49% baseline (excess +0.007, 90% CI [+0.005, +0.009]).
FDR: p 0.0000, BH q 0.0005 over 656 tests (every formation ever tested, the untested at p = 1).
Detected on 526201 bars of 5732110; 228378 events after the no-overlap rule.

## Mini-backtest

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 425608 trades, E -0.296R, 90% CI [-0.300, -0.292], PF 0.53, total -126164.1R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@M5 | 60974 | -19653.7 | 0.498 | 165 | ok |
| XAUUSD@M15 | 20974 | -4059.2 | 0.665 | 31 | ok |
| XAUUSD@H1 | 4948 | -626.1 | 0.771 | 10 | ok |
| NAS100@M5 | 55412 | -19364.3 | 0.441 | 4796 | ok |
| NAS100@M15 | 20421 | -5047.0 | 0.579 | 497 | ok |
| NAS100@H1 | 5075 | -567.2 | 0.791 | 21 | ok |
| EURUSD@M5 | 59282 | -20079.0 | 0.488 | 236 | ok |
| EURUSD@M15 | 21557 | -4145.3 | 0.67 | 46 | ok |
| EURUSD@H1 | 5368 | -438.6 | 0.846 | 3 | ok |
| GBPUSD@M5 | 60616 | -19010.9 | 0.512 | 445 | ok |
| GBPUSD@M15 | 21517 | -3802.7 | 0.69 | 59 | ok |
| GBPUSD@H1 | 5378 | -437.5 | 0.847 | 9 | ok |
| USDJPY@M5 | 58327 | -23774.6 | 0.417 | 345 | ok |
| USDJPY@M15 | 20530 | -4519.4 | 0.632 | 57 | ok |
| USDJPY@H1 | 5229 | -638.7 | 0.781 | 7 | ok |

Costs 0.329 ATR a round trip, so the claim was traded once more with a 1.65-ATR stop (5 x the costs): 363331 trades, E -0.192R, 90% CI [-0.195, -0.189], PF 0.57: rejected.

_Run time 562 s._
