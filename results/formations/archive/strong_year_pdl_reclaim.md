# strong_year_pdl_reclaim · REJECTED

A reclaimed prior-day extreme in a strong year (the trend books buy the dip) (reversal). Claim: with the detected side, 0.5 ATR within 1d.
Tracks: XAUUSD, XAGUSD, NAS100, US500, GER40, UK100, JP225, BTCUSD, ETHUSD, USDJPY, EURUSD, GBPUSD × H1. Tested 2026-10-19, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.00 R, 90% CI top +0.01 < 0.1; as a trade -0.05R after costs on 3978

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 0.5 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 3979 | 1792 | -0.005 | [-0.021, +0.011] | 0.6169 |
| high | 1410 | 868 | -0.022 | [-0.049, +0.005] | 0.1726 |
| low | 1673 | 1016 | -0.001 | [-0.025, +0.022] | 0.9323 |
| mid | 896 | 679 | +0.015 | [-0.015, +0.046] | 0.4053 |
| long | 3409 | 1521 | -0.010 | [-0.027, +0.008] | 0.3823 |
| short | 570 | 452 | +0.022 | [-0.016, +0.060] | 0.3447 |
| 1st half | 1989 | 939 | -0.000 | [-0.024, +0.023] | 0.9861 |
| 2nd half | 1990 | 854 | -0.010 | [-0.033, +0.013] | 0.4858 |
| BTCUSD@H1 | 324 | 324 | -0.026 | [-0.073, +0.022] | 0.3726 |
| ETHUSD@H1 | 218 | 218 | +0.040 | [-0.017, +0.097] | 0.2432 |
| EURUSD@H1 | 337 | 337 | -0.008 | [-0.053, +0.037] | 0.7621 |
| GBPUSD@H1 | 322 | 322 | -0.010 | [-0.056, +0.036] | 0.7204 |
| GER40@H1 | 405 | 405 | -0.009 | [-0.053, +0.034] | 0.7178 |
| JP225@H1 | 273 | 273 | -0.013 | [-0.065, +0.039] | 0.6836 |
| NAS100@H1 | 493 | 493 | -0.014 | [-0.055, +0.027] | 0.5708 |
| UK100@H1 | 289 | 289 | -0.013 | [-0.063, +0.036] | 0.6543 |
| US500@H1 | 437 | 437 | +0.030 | [-0.012, +0.071] | 0.2386 |
| USDJPY@H1 | 261 | 261 | +0.004 | [-0.048, +0.057] | 0.8930 |
| XAGUSD@H1 | 283 | 283 | -0.024 | [-0.074, +0.026] | 0.4211 |
| XAUUSD@H1 | 337 | 337 | -0.010 | [-0.054, +0.035] | 0.7233 |

Target before stop: 36% of events vs 35% baseline (excess +0.010, 90% CI [-0.005, +0.025]).
FDR: p 0.6169, BH q 0.9390 over 591 tests (every formation ever tested, the untested at p = 1).
Detected on 9480 bars of 894428; 3979 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 0.5 ATR, closed at the horizon), after costs: 3978 trades, E -0.045R, 90% CI [-0.062, -0.028], PF 0.82, total -179.7R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@H1 | 320 | -5.6 | 0.92 | 0 | ok |
| XAGUSD@H1 | 269 | -24.4 | 0.64 | 0 | ok |
| NAS100@H1 | 510 | -19.7 | 0.85 | 0 | ok |
| US500@H1 | 443 | -11.6 | 0.891 | 0 | ok |
| GER40@H1 | 407 | -10.6 | 0.89 | 0 | ok |
| UK100@H1 | 276 | -9.0 | 0.859 | 0 | ok |
| JP225@H1 | 271 | -17.4 | 0.752 | 0 | ok |
| BTCUSD@H1 | 366 | -32.1 | 0.668 | 0 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| ETHUSD@H1 | 230 | -8.1 | 0.858 | 0 | 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10) |
| USDJPY@H1 | 233 | -10.1 | 0.827 | 0 | ok |
| EURUSD@H1 | 364 | -18.3 | 0.791 | 0 | ok |
| GBPUSD@H1 | 289 | -12.9 | 0.815 | 0 | ok |

_Run time 407 s._
