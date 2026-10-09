# cp_triple_bottom · NEEDS_MORE_DATA

Triple bottom (chart-pattern catalogue, #8) (reversal). Claim: with the detected side, 1.0 ATR within 2d.
Tracks: XAUUSD, NAS100, EURUSD, GBPUSD, USDJPY, BTCUSD, XTIUSD, US500, GER40 × H1, H4. Tested 2026-10-09, period 2016-04 .. 2026-04 (the 6-month holdout untouched).

**Verdict:** needs_more_data: inconclusive: excess +0.01 R, q 1.000; as a trade -0.12R after costs on 181

## Event study

Excess = the claim as a trade (entry at the next bar's open, 1-ATR stop, target 1.0 ATR, closed at the horizon) in R before costs, minus the same trade's mean R on baseline bars (the same track, side, local hour and ATR tercile of that hour over the previous 60 trading days, earlier bars only): a placebo of random entries. Day-clustered errors.

| group | events | days | excess R | 90% CI | p |
|---|---|---|---|---|---|
| **all** | 166 | 156 | +0.015 | [-0.116, +0.145] | 0.8535 |
| high | 62 | 60 | +0.165 | [-0.044, +0.373] | 0.1918 |
| low | 49 | 47 | -0.159 | [-0.392, +0.074] | 0.2580 |
| mid | 55 | 53 | +0.000 | [-0.234, +0.235] | 0.9988 |
| long | 166 | 156 | +0.015 | [-0.116, +0.145] | 0.8535 |
| 1st half | 83 | 82 | -0.068 | [-0.251, +0.115] | 0.5368 |
| 2nd half | 83 | 74 | +0.097 | [-0.092, +0.287] | 0.3952 |
| BTCUSD@H1 | 8 | 8 | -0.244 | [-0.947, +0.459] | 0.5318 |
| BTCUSD@H4 | 3 | 3 | +0.192 | [-1.517, +1.902] | 0.7740 |
| EURUSD@H1 | 21 | 21 | -0.251 | [-0.622, +0.120] | 0.2574 |
| EURUSD@H4 | 5 | 5 | -0.175 | [-1.208, +0.859] | 0.7369 |
| GBPUSD@H1 | 24 | 24 | -0.223 | [-0.566, +0.119] | 0.2747 |
| GBPUSD@H4 | 4 | 4 | -0.216 | [-1.360, +0.928] | 0.6870 |
| GER40@H1 | 13 | 13 | -0.011 | [-0.500, +0.478] | 0.9693 |
| GER40@H4 | 2 | 2 | +0.215 | [-4.465, +4.894] | 0.8206 |
| NAS100@H1 | 11 | 11 | +0.238 | [-0.318, +0.794] | 0.4555 |
| NAS100@H4 | 1 | 1 | +0.986 | - | - |
| US500@H1 | 13 | 13 | +0.194 | [-0.312, +0.701] | 0.5066 |
| US500@H4 | 4 | 4 | -0.386 | [-1.483, +0.711] | 0.4680 |
| USDJPY@H1 | 21 | 21 | +0.155 | [-0.217, +0.526] | 0.4809 |
| USDJPY@H4 | 7 | 7 | -0.066 | [-0.810, +0.677] | 0.8677 |
| XAUUSD@H1 | 13 | 13 | +0.199 | [-0.302, +0.701] | 0.4927 |
| XAUUSD@H4 | 7 | 7 | +0.338 | [-0.407, +1.083] | 0.4122 |
| XTIUSD@H1 | 7 | 7 | +0.818 | [+0.470, +1.166] | 0.0038 |
| XTIUSD@H4 | 2 | 2 | -1.085 | [-1.265, -0.905] | 0.0167 |

Target before stop: 49% of events vs 48% baseline (excess +0.008, 90% CI [-0.058, +0.074]).
FDR: p 0.8535, BH q 1.0000 over 201 tests (every formation ever tested, the untested at p = 1).
Detected on 175 bars of 721882; 166 events after the no-overlap rule.

## Mini-backtest

A screen (the event study passed no FDR edge, so this adds no test): what the claim earns as a trade; a 90% interval wholly below 0 rejects the formation.

The claim as a trade (1-ATR stop, target 1.0 ATR, closed at the horizon), after costs: 181 trades, E -0.122R, 90% CI [-0.246, +0.001], PF 0.77, total -22.2R.

| track | trades | R | PF | skipped | data |
|---|---|---|---|---|---|
| XAUUSD@H1 | 13 | +1.8 | 1.344 | 0 | ok |
| XAUUSD@H4 | 8 | +3.2 | 2.568 | 0 | ok |
| NAS100@H1 | 12 | +0.5 | 1.095 | 0 | ok |
| NAS100@H4 | 3 | +2.9 | - | 0 | ok |
| EURUSD@H1 | 22 | -8.7 | 0.43 | 0 | ok |
| EURUSD@H4 | 7 | -3.3 | 0.361 | 0 | ok |
| GBPUSD@H1 | 24 | -8.3 | 0.499 | 0 | ok |
| GBPUSD@H4 | 5 | -3.2 | 0.221 | 0 | ok |
| USDJPY@H1 | 21 | +2.1 | 1.245 | 0 | ok |
| USDJPY@H4 | 7 | -2.4 | 0.441 | 0 | ok |
| BTCUSD@H1 | 8 | -2.9 | 0.439 | 0 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| BTCUSD@H4 | 3 | +0.4 | 1.345 | 0 | 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06) |
| XTIUSD@H1 | 9 | +4.0 | 2.919 | 0 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |
| XTIUSD@H4 | 3 | -3.1 | - | 0 | 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07) |
| US500@H1 | 14 | +0.6 | 1.112 | 0 | ok |
| US500@H4 | 5 | -1.5 | 0.532 | 0 | ok |
| GER40@H1 | 14 | -3.9 | 0.57 | 0 | ok |
| GER40@H4 | 3 | -0.4 | 0.696 | 0 | ok |

_Run time 269 s._
