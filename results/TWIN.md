# TWIN 2026-11-28T22:15:00Z

Each demo trade beside its backtest twin, the last 30 days (analyzer/twin.py, docs/REPORTS.md). R gap = demo R - twin R (+ the demo did better); entry gap in R, + the demo paid more. Under 100 pairs nothing is concluded. Pairs, missed and extra trades: data/twin.csv.

| version | tracks | paired | missed | extra | R gap (CI) | entry gap R | same exit | verdict |
|---|---|---|---|---|---|---|---|---|
| ger40_h1_dual_ma_long_trend@v6 | 1 | 6 | 0 | 0 | +0.162 (-0.117 .. +0.442) | -0.030 | 100% | n < 100: descriptive |
| ger40_h1_dual_ma_long_trend@v7 | 1 | 6 | 0 | 0 | +0.204 (-0.090 .. +0.498) | -0.029 | 100% | n < 100: descriptive |
| index_orb@v4 | 1 | 16 | 0 | 0 | +0.117 (-0.044 .. +0.278) | -0.033 | 100% | n < 100: descriptive |
| index_orb@v5 | 1 | 2 | 0 | 0 | -0.043 (-0.085 .. -0.001) | -0.007 | 100% | n < 100: descriptive |
| index_orb@v6 | 1 | 1 | 0 | 0 | -0.036 (- .. -) | -0.011 | 100% | n < 100: descriptive |
| index_orb@v7 | 1 | 0 | 0 | 0 | - | - | - | n < 100: descriptive |
| keltner_breakout@v10 | 10 | 24 | 0 | 0 | +0.007 (-0.027 .. +0.042) | -0.008 | 96% | n < 100: descriptive |
| keltner_breakout@v11 | 10 | 2 | 0 | 0 | +0.062 (-0.235 .. +0.358) | +0.046 | 100% | n < 100: descriptive |
| keltner_breakout@v12 | 10 | 6 | 0 | 0 | +0.020 (-0.129 .. +0.169) | -0.015 | 100% | n < 100: descriptive |
| keltner_breakout@v13 | 10 | 2 | 0 | 0 | +0.056 (-0.275 .. +0.387) | +0.081 | 100% | n < 100: descriptive |
| keltner_breakout@v14 | 10 | 2 | 0 | 0 | +0.070 (-0.278 .. +0.418) | +0.077 | 100% | n < 100: descriptive |
| keltner_breakout@v9 | 10 | 13 | 0 | 0 | +0.011 (-0.064 .. +0.086) | -0.012 | 85% | n < 100: descriptive |
| supertrend_ema200_trend@v13 | 4 | 3 | 0 | 0 | +0.100 (-0.034 .. +0.234) | -0.013 | 100% | n < 100: descriptive |
| supertrend_ema200_trend@v14 | 4 | 0 | 0 | 0 | - | - | - | n < 100: descriptive |
| supertrend_ema200_trend@v15 | 4 | 2 | 0 | 0 | +0.049 (-0.166 .. +0.265) | -0.008 | 100% | n < 100: descriptive |
| tokyo_fix_gotobi@v2 | 3 | 18 | 0 | 0 | -0.065 (-0.103 .. -0.026) | +0.005 | 100% | n < 100: descriptive |
| tokyo_fix_gotobi@v3 | 3 | 15 | 0 | 0 | -0.102 (-0.137 .. -0.067) | +0.060 | 100% | n < 100: descriptive |
| tokyo_fix_gotobi@v4 | 3 | 15 | 0 | 0 | -0.046 (-0.092 .. +0.001) | +0.076 | 100% | n < 100: descriptive |
| tokyo_fix_gotobi@v5 | 3 | 15 | 0 | 0 | -0.084 (-0.111 .. -0.058) | +0.061 | 100% | n < 100: descriptive |
| xauusd_h4_donchian@v7 | 1 | 0 | 0 | 0 | - | - | - | n < 100: descriptive |
| xauusd_h4_donchian@v8 | 1 | 0 | 0 | 0 | - | - | - | n < 100: descriptive |

## ger40_h1_dual_ma_long_trend@v6 (2026-10-29 .. 2026-11-28)
Backtest 3Y interval half-width: 0.142R a trade.
- 2026-11-04T16:00:00Z GER40 H1 long: demo -1.21R (SL), twin -1.05R (SL), gap -0.16R
- 2026-11-03T16:00:00Z GER40 H1 long: demo -1.16R (SL), twin -1.01R (SL), gap -0.15R
- 2026-11-02T16:00:00Z GER40 H1 long: demo -1.14R (SL), twin -1.01R (SL), gap -0.13R
- 2026-11-13T16:00:00Z GER40 H1 long: demo +2.31R (TIME), twin +1.90R (TIME), gap +0.41R
- 2026-11-09T16:00:00Z GER40 H1 long: demo +4.13R (TP), twin +3.64R (TP), gap +0.50R

## ger40_h1_dual_ma_long_trend@v7 (2026-10-29 .. 2026-11-28)
Backtest 3Y interval half-width: 0.142R a trade.
- 2026-11-04T16:00:00Z GER40 H1 long: demo -1.18R (SL), twin -1.05R (SL), gap -0.13R
- 2026-11-02T16:00:00Z GER40 H1 long: demo -1.13R (SL), twin -1.01R (SL), gap -0.12R
- 2026-11-03T16:00:00Z GER40 H1 long: demo -1.12R (SL), twin -1.01R (SL), gap -0.11R
- 2026-11-09T16:00:00Z GER40 H1 long: demo +4.13R (TP), twin +3.64R (TP), gap +0.50R
- 2026-11-13T16:00:00Z GER40 H1 long: demo +2.41R (TIME), twin +1.90R (TIME), gap +0.51R

## index_orb@v4 (2026-10-29 .. 2026-11-28)
Backtest 3Y interval half-width: 0.152R a trade.
- 2026-11-09T14:35:00Z NAS100 M5 long: demo +3.69R (FLATTEN), twin +3.86R (FLATTEN), gap -0.17R
- 2026-11-18T14:35:00Z NAS100 M5 short: demo -1.07R (SL), twin -1.00R (SL), gap -0.06R
- 2026-11-19T14:35:00Z NAS100 M5 long: demo -1.06R (SL), twin -1.00R (SL), gap -0.06R
- 2026-11-26T14:35:00Z NAS100 M5 long: demo -1.06R (SL), twin -1.01R (SL), gap -0.05R
- 2026-11-12T14:35:00Z NAS100 M5 long: demo +0.98R (FLATTEN), twin +1.02R (FLATTEN), gap -0.04R

## index_orb@v5 (2026-10-29 .. 2026-11-28)
Backtest 3Y interval half-width: 0.171R a trade.
- 2026-11-12T14:35:00Z NAS100 M5 long: demo +0.97R (FLATTEN), twin +1.02R (FLATTEN), gap -0.05R
- 2026-10-30T13:35:00Z NAS100 M5 short: demo -1.04R (SL), twin -1.00R (SL), gap -0.04R

## index_orb@v6 (2026-10-29 .. 2026-11-28)
Backtest 3Y interval half-width: 0.235R a trade.
- 2026-10-30T13:35:00Z NAS100 M5 short: demo -1.04R (SL), twin -1.00R (SL), gap -0.04R

## keltner_breakout@v10 (2026-10-29 .. 2026-11-28)
Backtest 3Y interval half-width: 0.098R a trade.
- 2026-11-04T14:00:00Z GER40 H4 long: demo -1.15R (SL), twin -1.01R (SL), gap -0.14R
- 2026-11-23T16:00:00Z GER40 H1 long: demo -1.04R (SIGNAL), twin -0.91R (SIGNAL), gap -0.13R
- 2026-11-12T07:00:00Z GER40 H1 long: demo -1.12R (SL), twin -1.01R (SL), gap -0.12R
- 2026-11-12T10:00:00Z GER40 H4 long: demo -1.12R (SL), twin -1.00R (SL), gap -0.11R
- 2026-11-20T16:00:00Z BTCUSD H1 short: demo +0.79R (FLATTEN), twin +0.85R (FLATTEN), gap -0.06R

## keltner_breakout@v11 (2026-10-29 .. 2026-11-28)
Backtest 3Y interval half-width: 0.144R a trade.
- 2026-10-30T02:00:00Z XTIUSD H1 long: demo -1.00R (SL), twin -1.02R (SL), gap +0.01R
- 2026-11-25T15:00:00Z XTIUSD H1 long: demo +0.00R (SIGNAL), twin -0.10R (SIGNAL), gap +0.11R

## keltner_breakout@v12 (2026-10-29 .. 2026-11-28)
Backtest 3Y interval half-width: 0.122R a trade.
- 2026-11-04T14:00:00Z GER40 H4 long: demo -1.15R (SL), twin -1.01R (SL), gap -0.14R
- 2026-11-12T07:00:00Z GER40 H1 long: demo -1.12R (SL), twin -1.01R (SL), gap -0.12R
- 2026-11-12T10:00:00Z GER40 H4 long: demo -1.11R (SL), twin -1.00R (SL), gap -0.11R
- 2026-10-30T02:00:00Z XTIUSD H1 long: demo -1.00R (SL), twin -1.02R (SL), gap +0.01R
- 2026-11-04T10:00:00Z GER40 H1 long: demo +2.01R (SIGNAL), twin +1.84R (SIGNAL), gap +0.17R

## keltner_breakout@v13 (2026-10-29 .. 2026-11-28)
Backtest 3Y interval half-width: 0.111R a trade.
- 2026-10-30T02:00:00Z XTIUSD H1 long: demo -1.01R (SL), twin -1.02R (SL), gap +0.00R
- 2026-11-25T15:00:00Z XTIUSD H1 long: demo +0.00R (SIGNAL), twin -0.10R (SIGNAL), gap +0.11R

## keltner_breakout@v14 (2026-10-29 .. 2026-11-28)
Backtest 3Y interval half-width: 0.112R a trade.
- 2026-10-30T02:00:00Z XTIUSD H1 long: demo -1.00R (SL), twin -1.02R (SL), gap +0.01R
- 2026-11-25T15:00:00Z XTIUSD H1 long: demo +0.02R (SIGNAL), twin -0.10R (SIGNAL), gap +0.13R

## keltner_breakout@v9 (2026-10-29 .. 2026-11-28)
Backtest 3Y interval half-width: 0.106R a trade.
- 2026-11-23T16:00:00Z GER40 H1 long: demo -1.13R (OFFLINE_SL), twin -0.91R (SIGNAL), gap -0.22R
- 2026-11-04T14:00:00Z GER40 H4 long: demo -1.15R (SL), twin -1.01R (SL), gap -0.14R
- 2026-11-12T07:00:00Z GER40 H1 long: demo -1.13R (SL), twin -1.01R (SL), gap -0.12R
- 2026-11-12T10:00:00Z GER40 H4 long: demo -1.11R (SL), twin -1.00R (SL), gap -0.11R
- 2026-11-11T17:00:00Z NAS100 H1 long: demo -2.14R (MANUAL), twin -2.10R (SL), gap -0.03R

## supertrend_ema200_trend@v13 (2026-10-29 .. 2026-11-28)
Backtest 3Y interval half-width: 0.130R a trade.
- 2026-11-24T16:00:00Z BTCUSD H4 short: demo -0.26R (SIGNAL), twin -0.27R (SIGNAL), gap +0.01R
- 2026-11-19T17:00:00Z BTCUSD H1 short: demo +2.99R (SIGNAL), twin +2.86R (SIGNAL), gap +0.12R
- 2026-11-24T18:00:00Z XAUUSD H4 short: demo -0.00R (SIGNAL), twin -0.17R (SIGNAL), gap +0.17R

## supertrend_ema200_trend@v15 (2026-10-29 .. 2026-11-28)
Backtest 3Y interval half-width: 0.193R a trade.
- 2026-11-24T16:00:00Z BTCUSD H4 short: demo -0.25R (SIGNAL), twin -0.27R (SIGNAL), gap +0.02R
- 2026-11-19T17:00:00Z BTCUSD H1 short: demo +2.95R (SIGNAL), twin +2.86R (SIGNAL), gap +0.08R

## tokyo_fix_gotobi@v2 (2026-10-29 .. 2026-11-28)
Backtest 3Y interval half-width: 0.076R a trade.
- 2026-11-25T00:55:00Z GBPJPY M5 short: demo +0.03R (TIME), twin +0.20R (TIME), gap -0.17R
- 2026-11-10T00:55:00Z EURJPY M5 short: demo +0.01R (TIME), twin +0.17R (TIME), gap -0.16R
- 2026-11-10T00:55:00Z USDJPY M5 short: demo +0.21R (TIME), twin +0.37R (TIME), gap -0.16R
- 2026-11-25T00:55:00Z EURJPY M5 short: demo +0.12R (TIME), twin +0.26R (TIME), gap -0.14R
- 2026-11-20T00:55:00Z EURJPY M5 short: demo +0.28R (TIME), twin +0.41R (TIME), gap -0.13R

## tokyo_fix_gotobi@v3 (2026-10-29 .. 2026-11-28)
Backtest 3Y interval half-width: 0.081R a trade.
- 2026-11-25T00:55:00Z GBPJPY M5 short: demo -0.04R (TIME), twin +0.20R (TIME), gap -0.23R
- 2026-11-25T00:55:00Z EURJPY M5 short: demo +0.06R (TIME), twin +0.26R (TIME), gap -0.19R
- 2026-11-20T00:55:00Z GBPJPY M5 short: demo -0.19R (TIME), twin -0.03R (TIME), gap -0.16R
- 2026-11-20T00:55:00Z EURJPY M5 short: demo +0.25R (TIME), twin +0.41R (TIME), gap -0.15R
- 2026-11-20T00:55:00Z USDJPY M5 short: demo +0.11R (TIME), twin +0.24R (TIME), gap -0.13R

## tokyo_fix_gotobi@v4 (2026-10-29 .. 2026-11-28)
Backtest 3Y interval half-width: 0.096R a trade.
- 2026-11-20T00:55:00Z EURJPY M5 short: demo +0.31R (TIME), twin +0.51R (TIME), gap -0.19R
- 2026-11-25T00:55:00Z GBPJPY M5 short: demo -0.24R (TIME), twin -0.08R (TIME), gap -0.16R
- 2026-11-20T00:55:00Z GBPJPY M5 short: demo -0.10R (TIME), twin +0.05R (TIME), gap -0.15R
- 2026-11-20T00:55:00Z USDJPY M5 short: demo +0.16R (TIME), twin +0.30R (TIME), gap -0.13R
- 2026-11-25T00:55:00Z USDJPY M5 short: demo -0.34R (TIME), twin -0.21R (TIME), gap -0.13R

## tokyo_fix_gotobi@v5 (2026-10-29 .. 2026-11-28)
Backtest 3Y interval half-width: 0.057R a trade.
- 2026-11-25T00:55:00Z GBPJPY M5 short: demo -0.03R (TIME), twin +0.13R (TIME), gap -0.17R
- 2026-11-20T00:55:00Z EURJPY M5 short: demo +0.12R (TIME), twin +0.27R (TIME), gap -0.15R
- 2026-11-20T00:55:00Z GBPJPY M5 short: demo -0.15R (TIME), twin -0.02R (TIME), gap -0.13R
- 2026-11-25T00:55:00Z EURJPY M5 short: demo +0.05R (TIME), twin +0.17R (TIME), gap -0.12R
- 2026-11-20T00:55:00Z USDJPY M5 short: demo +0.04R (TIME), twin +0.16R (TIME), gap -0.12R
