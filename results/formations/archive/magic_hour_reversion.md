# magic_hour_reversion · REJECTED

Magic-hour breakout reversion (Dokakuri) (reversal). Claim: against the detected side, 1.0 ATR within 3h.
Tracks: XAUUSD, NAS100, US500, XTIUSD × M5, M15. Tested 2026-10-10, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess +0.01 R, 90% CI top +0.02 < 0.1; as a trade -0.31R after costs on 45349

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 27457 | 2581 | +0.010 | [-0.003, +0.022] | 0.2103 |
| high | 9573 | 1916 | -0.002 | [-0.024, +0.019] | 0.8533 |
| low | 9707 | 1933 | +0.010 | [-0.011, +0.030] | 0.4320 |
| mid | 8177 | 2157 | +0.024 | [+0.002, +0.045] | 0.0686 |
| long | 13272 | 2502 | +0.017 | [-0.001, +0.036] | 0.1128 |
| short | 14185 | 2515 | +0.002 | [-0.015, +0.020] | 0.8339 |
| 1st half | 13728 | 1350 | -0.002 | [-0.020, +0.015] | 0.8249 |
| 2nd half | 13729 | 1232 | +0.022 | [+0.004, +0.040] | 0.0474 |
| NAS100@M15 | 3523 | 2545 | -0.010 | [-0.038, +0.018] | 0.5543 |
| NAS100@M5 | 3805 | 2568 | -0.023 | [-0.050, +0.004] | 0.1659 |
| US500@M15 | 3380 | 2519 | +0.000 | [-0.028, +0.028] | 0.9916 |
| US500@M5 | 3665 | 2553 | +0.008 | [-0.019, +0.036] | 0.6160 |
| XAUUSD@M15 | 3456 | 2540 | +0.032 | [+0.004, +0.060] | 0.0566 |
| XAUUSD@M5 | 3733 | 2555 | +0.033 | [+0.007, +0.060] | 0.0402 |
| XTIUSD@M15 | 2851 | 2186 | +0.023 | [-0.008, +0.054] | 0.2158 |
| XTIUSD@M5 | 3044 | 2215 | +0.017 | [-0.013, +0.047] | 0.3483 |

Target before stop: 50% of events vs 50% baseline (excess +0.005, 90% CI [-0.001, +0.011]).
FDR: p 0.2103, BH q 0.5380 over 220 tests (every formation ever tested, the untested at p = 1).
Detected on 49404 bars of 3926123; 27457 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 45349 trades, E -0.311R, 90% CI [-0.322, -0.301], PF 0.50, total -14126.2R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@M5 | 7512 | -1708.5 | 0.615 | 7 | ok |
| XAUUSD@M15 | 4840 | -743.6 | 0.727 | 9 | ok |
| NAS100@M5 | 7109 | -2322.8 | 0.473 | 349 | ok |
| NAS100@M15 | 4769 | -1107.4 | 0.601 | 44 | ok |
| US500@M5 | 6647 | -3253.2 | 0.289 | 713 | ok |
| US500@M15 | 4530 | -1546.8 | 0.451 | 136 | ok |
| XTIUSD@M5 | 5997 | -2391.1 | 0.411 | 17 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |
| XTIUSD@M15 | 3945 | -1052.6 | 0.565 | 2 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |

_Run time 76 s._
