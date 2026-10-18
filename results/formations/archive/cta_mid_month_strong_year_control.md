# cta_mid_month_strong_year_control · REJECTED

Control: mid-month in a strong year (no rebalance), against the month turn (continuation). Claim: with the detected side, 0.5 ATR within 3d.
Tracks: NAS100, US500, GER40, UK100, JP225, XAUUSD, XAGUSD, XTIUSD, EURUSD, GBPUSD, USDJPY, AUDUSD, USDCAD, USDCHF, NZDUSD × H1. Tested 2026-10-18, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** rejected: no edge: excess -0.06 R, 90% CI top -0.00 < 0.1; as a trade -0.10R after costs on 665

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 0.5 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 720 | 119 | -0.058 | [-0.116, -0.001] | 0.0970 |
| high | 276 | 87 | -0.055 | [-0.138, +0.028] | 0.2733 |
| low | 288 | 90 | -0.058 | [-0.139, +0.023] | 0.2393 |
| mid | 156 | 75 | -0.064 | [-0.164, +0.035] | 0.2846 |
| long | 558 | 111 | -0.069 | [-0.133, -0.005] | 0.0746 |
| short | 162 | 90 | -0.020 | [-0.111, +0.071] | 0.7156 |
| 1st half | 360 | 64 | -0.060 | [-0.139, +0.019] | 0.2118 |
| 2nd half | 360 | 55 | -0.057 | [-0.143, +0.029] | 0.2751 |
| AUDUSD@H1 | 32 | 32 | +0.009 | [-0.155, +0.173] | 0.9260 |
| EURUSD@H1 | 53 | 53 | +0.041 | [-0.093, +0.174] | 0.6125 |
| GBPUSD@H1 | 48 | 48 | -0.049 | [-0.201, +0.103] | 0.5941 |
| GER40@H1 | 63 | 63 | -0.124 | [-0.256, +0.007] | 0.1201 |
| JP225@H1 | 56 | 56 | -0.099 | [-0.231, +0.033] | 0.2144 |
| NAS100@H1 | 80 | 80 | -0.054 | [-0.165, +0.057] | 0.4229 |
| NZDUSD@H1 | 28 | 28 | -0.019 | [-0.215, +0.177] | 0.8714 |
| UK100@H1 | 46 | 46 | -0.181 | [-0.333, -0.029] | 0.0519 |
| US500@H1 | 77 | 77 | -0.110 | [-0.223, +0.004] | 0.1122 |
| USDCAD@H1 | 26 | 26 | -0.162 | [-0.368, +0.043] | 0.1898 |
| USDCHF@H1 | 38 | 38 | +0.126 | [-0.016, +0.267] | 0.1423 |
| USDJPY@H1 | 45 | 45 | +0.018 | [-0.132, +0.167] | 0.8431 |
| XAGUSD@H1 | 47 | 47 | -0.044 | [-0.172, +0.083] | 0.5610 |
| XAUUSD@H1 | 57 | 57 | +0.025 | [-0.089, +0.139] | 0.7196 |
| XTIUSD@H1 | 24 | 24 | -0.322 | [-0.544, -0.099] | 0.0211 |

Target before stop: 42% of events vs 51% baseline (excess -0.093, 90% CI [-0.140, -0.046]).
FDR: p 0.0970, BH q 0.4172 over 589 tests (every formation ever tested, the untested at p = 1).
Detected on 720 bars of 1145574; 720 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 0.5 ATR, closed at the horizon), after costs: 665 trades, E -0.105R, 90% CI [-0.164, -0.046], PF 0.66, total -69.7R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| NAS100@H1 | 75 | -8.2 | 0.649 | 0 | ok |
| US500@H1 | 71 | -14.7 | 0.425 | 0 | ok |
| GER40@H1 | 60 | -12.9 | 0.455 | 0 | ok |
| UK100@H1 | 40 | -10.2 | 0.371 | 0 | ok |
| JP225@H1 | 53 | -7.9 | 0.531 | 0 | ok |
| XAUUSD@H1 | 53 | +3.2 | 1.322 | 0 | ok |
| XAGUSD@H1 | 43 | -5.8 | 0.534 | 0 | ok |
| XTIUSD@H1 | 24 | -7.7 | 0.312 | 0 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |
| EURUSD@H1 | 53 | +0.1 | 1.01 | 0 | ok |
| GBPUSD@H1 | 37 | -2.5 | 0.795 | 0 | ok |
| USDJPY@H1 | 37 | -0.3 | 0.965 | 0 | ok |
| AUDUSD@H1 | 32 | -0.8 | 0.907 | 0 | ok |
| USDCAD@H1 | 25 | -3.4 | 0.588 | 0 | ok |
| USDCHF@H1 | 38 | +2.9 | 1.409 | 0 | ok |
| NZDUSD@H1 | 24 | -1.5 | 0.777 | 0 | ok |

_Run time 234 s._
