# cp_head_and_shoulders_bottom · NEEDS_MORE_DATA

Head-and-shoulders bottom (chart-pattern catalogue, #2) (reversal). Claim: with the detected side, 1.0 ATR within 2d.
Tracks: XAUUSD, NAS100, EURUSD, GBPUSD, USDJPY, BTCUSD, XTIUSD, US500, GER40 × H1, H4. Tested 2026-10-09, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** needs_more_data: inconclusive: excess +0.08 R, q 0.444; as a trade -0.04R after costs on 413

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 374 | 337 | +0.084 | [-0.002, +0.170] | 0.1081 |
| high | 146 | 134 | +0.001 | [-0.137, +0.139] | 0.9922 |
| low | 113 | 110 | +0.159 | [+0.001, +0.316] | 0.0987 |
| mid | 115 | 108 | +0.117 | [-0.041, +0.275] | 0.2208 |
| long | 374 | 337 | +0.084 | [-0.002, +0.170] | 0.1081 |
| 1st half | 187 | 170 | +0.161 | [+0.040, +0.281] | 0.0284 |
| 2nd half | 187 | 167 | +0.008 | [-0.116, +0.131] | 0.9174 |
| BTCUSD@H1 | 32 | 32 | +0.139 | [-0.165, +0.443] | 0.4430 |
| BTCUSD@H4 | 15 | 15 | +0.071 | [-0.404, +0.545] | 0.7973 |
| EURUSD@H1 | 35 | 35 | +0.198 | [-0.087, +0.484] | 0.2486 |
| EURUSD@H4 | 7 | 7 | +0.423 | [-0.292, +1.138] | 0.2944 |
| GBPUSD@H1 | 30 | 30 | +0.133 | [-0.179, +0.444] | 0.4757 |
| GBPUSD@H4 | 10 | 10 | -0.203 | [-0.814, +0.408] | 0.5584 |
| GER40@H1 | 34 | 34 | +0.109 | [-0.183, +0.401] | 0.5316 |
| GER40@H4 | 8 | 8 | -0.541 | [-1.175, +0.093] | 0.1502 |
| NAS100@H1 | 39 | 39 | +0.098 | [-0.160, +0.356] | 0.5269 |
| NAS100@H4 | 5 | 5 | -0.266 | [-1.311, +0.780] | 0.6168 |
| US500@H1 | 34 | 34 | +0.058 | [-0.231, +0.347] | 0.7359 |
| US500@H4 | 9 | 9 | +0.305 | [-0.316, +0.926] | 0.3883 |
| USDJPY@H1 | 32 | 32 | -0.079 | [-0.377, +0.219] | 0.6547 |
| USDJPY@H4 | 5 | 5 | -0.620 | [-1.478, +0.237] | 0.1980 |
| XAUUSD@H1 | 31 | 31 | +0.168 | [-0.131, +0.467] | 0.3486 |
| XAUUSD@H4 | 8 | 8 | -0.162 | [-0.842, +0.518] | 0.6648 |
| XTIUSD@H1 | 36 | 36 | +0.223 | [-0.057, +0.503] | 0.1865 |
| XTIUSD@H4 | 4 | 4 | +0.316 | [-0.822, +1.455] | 0.5601 |

Target before stop: 54% of events vs 49% baseline (excess +0.046, 90% CI [+0.002, +0.090]).
FDR: p 0.1081, BH q 0.4440 over 193 tests (every formation ever tested, the untested at p = 1).
Detected on 403 bars of 721882; 374 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 413 trades, E -0.040R, 90% CI [-0.117, +0.036], PF 0.92, total -16.6R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@H1 | 36 | -2.1 | 0.877 | 0 | ok |
| XAUUSD@H4 | 9 | -0.9 | 0.8 | 0 | ok |
| NAS100@H1 | 40 | +1.6 | 1.093 | 0 | ok |
| NAS100@H4 | 6 | -0.5 | 0.836 | 0 | ok |
| EURUSD@H1 | 38 | +5.1 | 1.319 | 0 | ok |
| EURUSD@H4 | 8 | +2.5 | 1.914 | 0 | ok |
| GBPUSD@H1 | 32 | +1.4 | 1.097 | 0 | ok |
| GBPUSD@H4 | 11 | -2.2 | 0.65 | 0 | ok |
| USDJPY@H1 | 35 | -6.4 | 0.689 | 0 | ok |
| USDJPY@H4 | 9 | -5.4 | 0.26 | 0 | ok |
| BTCUSD@H1 | 33 | -3.6 | 0.781 | 0 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| BTCUSD@H4 | 15 | -1.2 | 0.838 | 0 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| XTIUSD@H1 | 44 | -2.2 | 0.897 | 0 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |
| XTIUSD@H4 | 5 | -0.3 | 0.872 | 0 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |
| US500@H1 | 36 | -2.7 | 0.836 | 0 | ok |
| US500@H4 | 11 | +4.2 | 2.361 | 0 | ok |
| GER40@H1 | 35 | +0.3 | 1.02 | 0 | ok |
| GER40@H4 | 10 | -4.3 | 0.396 | 0 | ok |

_Run time 813 s._
