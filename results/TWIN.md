# TWIN 2026-11-04T22:15:00Z

Each demo trade beside its backtest twin, the last 30 days (analyzer/twin.py, docs/REPORTS.md). R gap = demo R - twin R (+ the demo did better); entry gap in R, + the demo paid more. Under 100 pairs nothing is concluded. Pairs, missed and extra trades: data/twin.csv.

| version | tracks | paired | missed | extra | R gap (CI) | entry gap R | same exit | verdict |
|---|---|---|---|---|---|---|---|---|
| ger40_h1_dual_ma_long_trend@v6 | 1 | 10 | 0 | 0 | -0.028 (-0.168 .. +0.113) | -0.022 | 100% | n < 100: descriptive |
| ger40_h1_dual_ma_long_trend@v7 | 1 | 9 | 0 | 0 | -0.069 (-0.201 .. +0.062) | -0.030 | 100% | n < 100: descriptive |
| index_orb@v1 | 1 | 2 | 1 | 0 | -0.039 (-0.285 .. +0.207) | -0.121 | 100% | n < 100: descriptive |
| index_orb@v2 | 1 | 4 | 1 | 0 | +0.057 (-0.228 .. +0.342) | -0.063 | 100% | n < 100: descriptive |
| index_orb@v3 | 1 | 0 | 0 | 0 | - | - | - | n < 100: descriptive |
| index_orb@v4 | 1 | 7 | 0 | 0 | +0.060 (-0.021 .. +0.140) | -0.017 | 100% | n < 100: descriptive |
| index_orb@v5 | 1 | 3 | 0 | 0 | -0.030 (-0.105 .. +0.046) | -0.050 | 100% | n < 100: descriptive |
| index_orb@v6 | 1 | 2 | 0 | 0 | -0.015 (-0.145 .. +0.115) | -0.005 | 100% | n < 100: descriptive |
| index_orb@v7 | 1 | 2 | 0 | 0 | -0.019 (-0.127 .. +0.089) | -0.081 | 100% | n < 100: descriptive |
| keltner_breakout@v10 | 10 | 17 | 0 | 0 | -0.034 (-0.062 .. -0.006) | +0.016 | 100% | n < 100: descriptive |
| keltner_breakout@v11 | 10 | 2 | 0 | 0 | +0.009 (-0.029 .. +0.047) | +0.015 | 100% | n < 100: descriptive |
| keltner_breakout@v12 | 10 | 4 | 0 | 0 | -0.059 (-0.134 .. +0.016) | +0.044 | 100% | n < 100: descriptive |
| keltner_breakout@v13 | 10 | 5 | 0 | 0 | -0.033 (-0.070 .. +0.004) | +0.078 | 100% | n < 100: descriptive |
| keltner_breakout@v14 | 10 | 3 | 0 | 0 | -0.019 (-0.082 .. +0.045) | +0.077 | 100% | n < 100: descriptive |
| keltner_breakout@v6 | 10 | 0 | 0 | 0 | - | - | - | n < 100: descriptive |
| keltner_breakout@v9 | 10 | 14 | 0 | 0 | -0.051 (-0.083 .. -0.020) | +0.025 | 100% | n < 100: descriptive |
| supertrend_ema200_trend@v10 | 4 | 4 | 0 | 0 | +0.031 (-0.002 .. +0.065) | -0.034 | 100% | n < 100: descriptive |
| supertrend_ema200_trend@v11 | 4 | 2 | 0 | 0 | +0.077 (+0.040 .. +0.113) | -0.032 | 100% | n < 100: descriptive |
| supertrend_ema200_trend@v12 | 4 | 2 | 0 | 0 | +0.021 (-0.211 .. +0.252) | -0.021 | 100% | n < 100: descriptive |
| supertrend_ema200_trend@v13 | 4 | 4 | 0 | 0 | -0.016 (-0.046 .. +0.015) | -0.007 | 100% | n < 100: descriptive |
| supertrend_ema200_trend@v14 | 4 | 1 | 0 | 0 | -0.040 (- .. -) | -0.005 | 100% | n < 100: descriptive |
| supertrend_ema200_trend@v15 | 4 | 0 | 0 | 0 | - | - | - | n < 100: descriptive |
| supertrend_ema200_trend@v2 | 4 | 0 | 0 | 0 | - | - | - | n < 100: descriptive |
| supertrend_ema200_trend@v4 | 4 | 0 | 0 | 0 | - | - | - | n < 100: descriptive |
| supertrend_ema200_trend@v5 | 4 | 0 | 0 | 0 | - | - | - | n < 100: descriptive |
| supertrend_ema200_trend@v6 | 4 | 0 | 0 | 0 | - | - | - | n < 100: descriptive |
| supertrend_ema200_trend@v7 | 4 | 2 | 0 | 0 | +0.020 (-0.150 .. +0.189) | +0.007 | 100% | n < 100: descriptive |
| supertrend_ema200_trend@v8 | 4 | 6 | 0 | 0 | +0.047 (-0.008 .. +0.101) | -0.016 | 83% | n < 100: descriptive |
| supertrend_ema200_trend@v9 | 4 | 3 | 0 | 0 | +0.067 (+0.039 .. +0.095) | -0.025 | 100% | n < 100: descriptive |
| tokyo_fix_gotobi@v1 | 3 | 0 | 0 | 0 | - | - | - | n < 100: descriptive |
| tokyo_fix_gotobi@v2 | 3 | 6 | 3 | 0 | +0.016 (-0.060 .. +0.093) | -0.080 | 100% | n < 100: descriptive |
| tokyo_fix_gotobi@v3 | 3 | 6 | 0 | 0 | -0.022 (-0.068 .. +0.024) | -0.049 | 100% | n < 100: descriptive |
| tokyo_fix_gotobi@v4 | 3 | 6 | 0 | 0 | +0.037 (-0.008 .. +0.082) | -0.024 | 100% | n < 100: descriptive |
| tokyo_fix_gotobi@v5 | 3 | 6 | 0 | 0 | -0.061 (-0.087 .. -0.035) | +0.011 | 100% | n < 100: descriptive |
| xauusd_h4_breakout_ema@v4 | 1 | 0 | 0 | 0 | - | - | - | n < 100: descriptive |
| xauusd_h4_donchian@v7 | 1 | 0 | 0 | 0 | - | - | - | n < 100: descriptive |
| xauusd_h4_donchian@v8 | 1 | 0 | 0 | 0 | - | - | - | n < 100: descriptive |

## ger40_h1_dual_ma_long_trend@v6 (2026-10-13 .. 2026-11-04)
Backtest 3Y interval half-width: 0.142R a trade.
- 2026-10-27T16:00:00Z GER40 H1 long: demo -1.25R (SL), twin -1.05R (SL), gap -0.20R
- 2026-10-29T16:00:00Z GER40 H1 long: demo -1.22R (SL), twin -1.05R (SL), gap -0.17R
- 2026-11-03T16:00:00Z GER40 H1 long: demo -1.16R (SL), twin -1.01R (SL), gap -0.15R
- 2026-10-21T15:00:00Z GER40 H1 long: demo -1.15R (SL), twin -1.01R (SL), gap -0.14R
- 2026-11-02T16:00:00Z GER40 H1 long: demo -1.14R (SL), twin -1.01R (SL), gap -0.13R

## ger40_h1_dual_ma_long_trend@v7 (2026-10-16 .. 2026-11-04)
Backtest 3Y interval half-width: 0.142R a trade.
- 2026-10-27T16:00:00Z GER40 H1 long: demo -1.25R (SL), twin -1.05R (SL), gap -0.20R
- 2026-10-29T16:00:00Z GER40 H1 long: demo -1.23R (SL), twin -1.05R (SL), gap -0.17R
- 2026-10-21T15:00:00Z GER40 H1 long: demo -1.15R (SL), twin -1.01R (SL), gap -0.14R
- 2026-10-16T15:00:00Z GER40 H1 long: demo -1.14R (SL), twin -1.01R (SL), gap -0.13R
- 2026-10-20T15:00:00Z GER40 H1 long: demo -1.13R (SL), twin -1.01R (SL), gap -0.12R

## index_orb@v1 (2026-10-05 .. 2026-10-09)
Backtest 3Y interval half-width: 0.156R a trade.
- 2026-10-06T13:35:00Z NAS100 M5 short: demo -1.08R (SL), twin -1.01R (SL), gap -0.08R
- 2026-10-07T13:35:00Z NAS100 M5 long: demo -1.01R (SL), twin -1.01R (SL), gap +0.00R

## index_orb@v2 (2026-10-07 .. 2026-10-19)
Backtest 3Y interval half-width: 0.158R a trade.
- 2026-10-13T13:35:00Z NAS100 M5 long: demo +2.08R (FLATTEN), twin +2.25R (FLATTEN), gap -0.17R
- 2026-10-07T13:35:00Z NAS100 M5 long: demo -1.07R (SL), twin -1.01R (SL), gap -0.05R
- 2026-10-12T13:35:00Z NAS100 M5 short: demo +0.75R (FLATTEN), twin +0.69R (FLATTEN), gap +0.06R
- 2026-10-16T13:35:00Z NAS100 M5 short: demo +10.20R (TP), twin +9.81R (TP), gap +0.39R

## index_orb@v4 (2026-10-13 .. 2026-11-04)
Backtest 3Y interval half-width: 0.152R a trade.
- 2026-10-27T13:35:00Z NAS100 M5 long: demo -1.04R (SL), twin -1.01R (SL), gap -0.03R
- 2026-10-13T13:35:00Z NAS100 M5 long: demo +2.25R (FLATTEN), twin +2.25R (FLATTEN), gap -0.00R
- 2026-10-20T13:35:00Z NAS100 M5 short: demo -1.00R (SL), twin -1.01R (SL), gap +0.00R
- 2026-10-30T13:35:00Z NAS100 M5 short: demo -1.00R (SL), twin -1.00R (SL), gap +0.00R
- 2026-10-29T13:35:00Z NAS100 M5 short: demo -0.98R (SL), twin -1.00R (SL), gap +0.02R

## index_orb@v5 (2026-10-18 .. 2026-11-04)
Backtest 3Y interval half-width: 0.171R a trade.
- 2026-10-27T13:35:00Z NAS100 M5 long: demo -1.08R (SL), twin -1.01R (SL), gap -0.07R
- 2026-10-30T13:35:00Z NAS100 M5 short: demo -1.04R (SL), twin -1.00R (SL), gap -0.04R
- 2026-10-29T13:35:00Z NAS100 M5 short: demo -0.98R (SL), twin -1.00R (SL), gap +0.02R

## index_orb@v6 (2026-10-26 .. 2026-11-04)
Backtest 3Y interval half-width: 0.235R a trade.
- 2026-10-30T13:35:00Z NAS100 M5 short: demo -1.04R (SL), twin -1.00R (SL), gap -0.04R
- 2026-10-29T13:35:00Z NAS100 M5 short: demo -1.00R (SL), twin -1.00R (SL), gap +0.01R

## index_orb@v7 (2026-10-27 .. 2026-11-04)
Backtest 3Y interval half-width: 0.330R a trade.
- 2026-10-27T13:35:00Z NAS100 M5 long: demo -1.04R (SL), twin -1.01R (SL), gap -0.04R
- 2026-10-29T13:35:00Z NAS100 M5 short: demo -1.00R (SL), twin -1.00R (SL), gap -0.00R

## keltner_breakout@v10 (2026-10-17 .. 2026-11-04)
Backtest 3Y interval half-width: 0.098R a trade.
- 2026-10-26T10:00:00Z GER40 H1 long: demo -1.19R (SL), twin -1.03R (SL), gap -0.15R
- 2026-10-27T16:00:00Z GER40 H1 long: demo -1.19R (SL), twin -1.03R (SL), gap -0.15R
- 2026-10-29T13:00:00Z GER40 H4 long: demo -1.15R (SL), twin -1.02R (SL), gap -0.14R
- 2026-10-21T13:00:00Z GER40 H1 long: demo -1.13R (SL), twin -1.01R (SL), gap -0.13R
- 2026-10-21T15:00:00Z BTCUSD H1 long: demo -1.10R (SL), twin -1.06R (SL), gap -0.04R

## keltner_breakout@v11 (2026-10-17 .. 2026-11-04)
Backtest 3Y interval half-width: 0.144R a trade.
- 2026-10-23T16:00:00Z XTIUSD H1 long: demo +0.45R (FLATTEN), twin +0.45R (FLATTEN), gap +0.00R
- 2026-10-30T02:00:00Z XTIUSD H1 long: demo -1.00R (SL), twin -1.02R (SL), gap +0.01R

## keltner_breakout@v12 (2026-10-17 .. 2026-11-04)
Backtest 3Y interval half-width: 0.122R a trade.
- 2026-10-29T13:00:00Z GER40 H4 long: demo -1.16R (SL), twin -1.02R (SL), gap -0.14R
- 2026-10-23T16:00:00Z XTIUSD H1 long: demo +0.38R (FLATTEN), twin +0.45R (FLATTEN), gap -0.06R
- 2026-10-29T10:00:00Z GER40 H1 long: demo -0.25R (SIGNAL), twin -0.20R (SIGNAL), gap -0.05R
- 2026-10-30T02:00:00Z XTIUSD H1 long: demo -1.00R (SL), twin -1.02R (SL), gap +0.01R

## keltner_breakout@v13 (2026-10-18 .. 2026-11-04)
Backtest 3Y interval half-width: 0.111R a trade.
- 2026-10-23T16:00:00Z XTIUSD H1 long: demo +0.37R (FLATTEN), twin +0.45R (FLATTEN), gap -0.08R
- 2026-10-27T16:00:00Z NAS100 H1 long: demo -0.29R (SIGNAL), twin -0.22R (SIGNAL), gap -0.07R
- 2026-10-29T16:00:00Z BTCUSD H1 long: demo -1.02R (SL), twin -1.01R (SL), gap -0.01R
- 2026-10-21T15:00:00Z BTCUSD H1 long: demo -1.07R (SL), twin -1.06R (SL), gap -0.01R
- 2026-10-30T02:00:00Z XTIUSD H1 long: demo -1.01R (SL), twin -1.02R (SL), gap +0.00R

## keltner_breakout@v14 (2026-10-26 .. 2026-11-04)
Backtest 3Y interval half-width: 0.112R a trade.
- 2026-10-27T16:00:00Z NAS100 H1 long: demo -0.28R (SIGNAL), twin -0.22R (SIGNAL), gap -0.06R
- 2026-10-29T16:00:00Z BTCUSD H1 long: demo -1.02R (SL), twin -1.01R (SL), gap -0.01R
- 2026-10-30T02:00:00Z XTIUSD H1 long: demo -1.00R (SL), twin -1.02R (SL), gap +0.01R

## keltner_breakout@v9 (2026-10-17 .. 2026-11-04)
Backtest 3Y interval half-width: 0.106R a trade.
- 2026-10-26T10:00:00Z GER40 H1 long: demo -1.19R (SL), twin -1.03R (SL), gap -0.15R
- 2026-10-27T16:00:00Z GER40 H1 long: demo -1.18R (SL), twin -1.03R (SL), gap -0.15R
- 2026-10-29T13:00:00Z GER40 H4 long: demo -1.15R (SL), twin -1.02R (SL), gap -0.13R
- 2026-10-21T13:00:00Z GER40 H1 long: demo -1.13R (SL), twin -1.01R (SL), gap -0.13R
- 2026-10-27T16:00:00Z NAS100 H1 long: demo -0.30R (SIGNAL), twin -0.22R (SIGNAL), gap -0.07R

## supertrend_ema200_trend@v10 (2026-10-15 .. 2026-10-26)
Backtest 3Y interval half-width: 0.122R a trade.
- 2026-10-19T16:00:00Z BTCUSD H1 short: demo -1.02R (SL), twin -1.02R (SL), gap +0.00R
- 2026-10-21T00:00:00Z BTCUSD H4 long: demo -0.33R (SIGNAL), twin -0.34R (SIGNAL), gap +0.01R
- 2026-10-16T16:00:00Z BTCUSD H1 short: demo -0.39R (SIGNAL), twin -0.44R (SIGNAL), gap +0.05R
- 2026-10-18T15:00:00Z BTCUSD H1 short: demo -0.70R (SIGNAL), twin -0.76R (SIGNAL), gap +0.06R

## supertrend_ema200_trend@v11 (2026-10-15 .. 2026-10-26)
Backtest 3Y interval half-width: 0.205R a trade.
- 2026-10-18T14:00:00Z BTCUSD H1 short: demo -0.25R (SIGNAL), twin -0.32R (SIGNAL), gap +0.07R
- 2026-10-25T10:00:00Z BTCUSD H1 short: demo -0.18R (SIGNAL), twin -0.26R (SIGNAL), gap +0.08R

## supertrend_ema200_trend@v12 (2026-10-16 .. 2026-10-26)
Backtest 3Y interval half-width: 0.124R a trade.
- 2026-10-19T04:00:00Z BTCUSD H4 long: demo -0.18R (SIGNAL), twin -0.16R (SIGNAL), gap -0.02R
- 2026-10-20T15:00:00Z BTCUSD H1 long: demo +0.11R (SIGNAL), twin +0.05R (SIGNAL), gap +0.06R

## supertrend_ema200_trend@v13 (2026-10-17 .. 2026-11-04)
Backtest 3Y interval half-width: 0.130R a trade.
- 2026-10-29T16:00:00Z BTCUSD H4 long: demo -1.04R (SL), twin -1.00R (SL), gap -0.04R
- 2026-10-28T20:00:00Z BTCUSD H1 long: demo -1.06R (SL), twin -1.03R (SL), gap -0.03R
- 2026-10-19T04:00:00Z BTCUSD H4 long: demo -0.18R (SIGNAL), twin -0.16R (SIGNAL), gap -0.02R
- 2026-10-20T15:00:00Z BTCUSD H1 long: demo +0.07R (SIGNAL), twin +0.05R (SIGNAL), gap +0.02R

## supertrend_ema200_trend@v14 (2026-10-18 .. 2026-11-04)
Backtest 3Y interval half-width: 0.136R a trade.
- 2026-10-29T16:00:00Z BTCUSD H4 long: demo -1.04R (SL), twin -1.00R (SL), gap -0.04R

## supertrend_ema200_trend@v7 (2026-10-12 .. 2026-10-14)
Backtest 3Y interval half-width: 0.135R a trade.
- 2026-10-13T05:00:00Z XAUUSD H1 long: demo -1.01R (SL), twin -1.00R (SL), gap -0.01R
- 2026-10-12T13:00:00Z BTCUSD H1 short: demo -0.49R (SIGNAL), twin -0.53R (SIGNAL), gap +0.05R

## supertrend_ema200_trend@v8 (2026-10-14 .. 2026-10-26)
Backtest 3Y interval half-width: 0.155R a trade.
- 2026-10-20T01:00:00Z BTCUSD H1 short: demo -1.04R (SL), twin -1.01R (SL), gap -0.03R
- 2026-10-14T13:00:00Z XAUUSD H4 short: demo -0.99R (SL), twin -1.00R (SL), gap +0.01R
- 2026-10-21T08:00:00Z BTCUSD H4 long: demo -0.71R (SIGNAL), twin -0.73R (SIGNAL), gap +0.02R
- 2026-10-14T14:00:00Z BTCUSD H1 short: demo -0.05R (SIGNAL), twin -0.11R (SIGNAL), gap +0.06R
- 2026-10-16T18:00:00Z BTCUSD H1 short: demo -0.69R (SIGNAL), twin -0.76R (SIGNAL), gap +0.06R

## supertrend_ema200_trend@v9 (2026-10-14 .. 2026-10-19)
Backtest 3Y interval half-width: 0.093R a trade.
- 2026-10-16T16:00:00Z BTCUSD H1 short: demo -0.31R (SIGNAL), twin -0.36R (SIGNAL), gap +0.05R
- 2026-10-14T13:00:00Z BTCUSD H1 short: demo +0.66R (SIGNAL), twin +0.59R (SIGNAL), gap +0.07R
- 2026-10-18T14:00:00Z BTCUSD H1 short: demo -0.24R (SIGNAL), twin -0.32R (SIGNAL), gap +0.08R

## tokyo_fix_gotobi@v2 (2026-10-15 .. 2026-11-04)
Backtest 3Y interval half-width: 0.076R a trade.
- 2026-10-30T00:55:00Z EURJPY M5 short: demo -0.87R (TIME), twin -0.76R (TIME), gap -0.11R
- 2026-10-23T00:55:00Z EURJPY M5 short: demo +0.23R (TIME), twin +0.28R (TIME), gap -0.05R
- 2026-10-23T00:55:00Z USDJPY M5 short: demo +0.21R (TIME), twin +0.24R (TIME), gap -0.02R
- 2026-10-30T00:55:00Z GBPJPY M5 short: demo +0.24R (TIME), twin +0.19R (TIME), gap +0.05R
- 2026-10-23T00:55:00Z GBPJPY M5 short: demo +0.28R (TIME), twin +0.20R (TIME), gap +0.07R

## tokyo_fix_gotobi@v3 (2026-10-15 .. 2026-11-04)
Backtest 3Y interval half-width: 0.081R a trade.
- 2026-10-30T00:55:00Z EURJPY M5 short: demo -0.87R (TIME), twin -0.76R (TIME), gap -0.11R
- 2026-10-20T00:55:00Z EURJPY M5 short: demo -0.24R (TIME), twin -0.18R (TIME), gap -0.06R
- 2026-10-30T00:55:00Z GBPJPY M5 short: demo +0.18R (TIME), twin +0.19R (TIME), gap -0.01R
- 2026-10-20T00:55:00Z GBPJPY M5 short: demo -0.17R (TIME), twin -0.17R (TIME), gap -0.01R
- 2026-10-20T00:55:00Z USDJPY M5 short: demo -0.03R (TIME), twin -0.03R (TIME), gap +0.00R

## tokyo_fix_gotobi@v4 (2026-10-16 .. 2026-11-04)
Backtest 3Y interval half-width: 0.096R a trade.
- 2026-10-20T00:55:00Z EURJPY M5 short: demo -0.04R (TIME), twin +0.01R (TIME), gap -0.05R
- 2026-10-30T00:55:00Z EURJPY M5 short: demo -1.07R (SL), twin -1.08R (SL), gap +0.01R
- 2026-10-20T00:55:00Z USDJPY M5 short: demo -0.09R (TIME), twin -0.12R (TIME), gap +0.03R
- 2026-10-30T00:55:00Z GBPJPY M5 short: demo -0.31R (TIME), twin -0.36R (TIME), gap +0.05R
- 2026-10-20T00:55:00Z GBPJPY M5 short: demo -0.03R (TIME), twin -0.10R (TIME), gap +0.07R

## tokyo_fix_gotobi@v5 (2026-10-16 .. 2026-11-04)
Backtest 3Y interval half-width: 0.057R a trade.
- 2026-10-30T00:55:00Z GBPJPY M5 short: demo +0.02R (TIME), twin +0.12R (TIME), gap -0.11R
- 2026-10-30T00:55:00Z USDJPY M5 short: demo +0.53R (TIME), twin +0.62R (TIME), gap -0.09R
- 2026-10-20T00:55:00Z EURJPY M5 short: demo -0.19R (TIME), twin -0.12R (TIME), gap -0.06R
- 2026-10-30T00:55:00Z EURJPY M5 short: demo -0.55R (TIME), twin -0.49R (TIME), gap -0.06R
- 2026-10-20T00:55:00Z GBPJPY M5 short: demo -0.14R (TIME), twin -0.11R (TIME), gap -0.03R
