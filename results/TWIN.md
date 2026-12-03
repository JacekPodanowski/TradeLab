# TWIN 2026-12-03T22:15:00Z

Each demo trade beside its backtest twin, the last 30 days (analyzer/twin.py, docs/REPORTS.md). R gap = demo R - twin R (+ the demo did better); entry gap in R, + the demo paid more. Under 100 pairs nothing is concluded. Pairs, missed and extra trades: data/twin.csv.

| version | tracks | paired | missed | extra | R gap (CI) | entry gap R | same exit | verdict |
|---|---|---|---|---|---|---|---|---|
| ger40_h1_dual_ma_long_trend@v6 | 1 | 7 | 0 | 0 | +0.213 (-0.035 .. +0.461) | -0.011 | 100% | n < 100: descriptive |
| ger40_h1_dual_ma_long_trend@v7 | 1 | 7 | 0 | 0 | +0.232 (-0.034 .. +0.497) | -0.010 | 100% | n < 100: descriptive |
| index_orb@v4 | 1 | 14 | 1 | 0 | +0.121 (-0.065 .. +0.307) | -0.031 | 100% | n < 100: descriptive |
| index_orb@v5 | 1 | 1 | 0 | 0 | -0.050 (- .. -) | +0.013 | 100% | n < 100: descriptive |
| index_orb@v6 | 1 | 0 | 0 | 0 | - | - | - | n < 100: descriptive |
| index_orb@v7 | 1 | 0 | 0 | 0 | - | - | - | n < 100: descriptive |
| keltner_breakout@v10 | 10 | 25 | 0 | 0 | +0.009 (-0.025 .. +0.043) | -0.010 | 96% | n < 100: descriptive |
| keltner_breakout@v11 | 10 | 2 | 0 | 0 | +0.089 (-0.038 .. +0.215) | +0.004 | 100% | n < 100: descriptive |
| keltner_breakout@v12 | 10 | 5 | 0 | 0 | +0.021 (-0.172 .. +0.215) | -0.038 | 100% | n < 100: descriptive |
| keltner_breakout@v13 | 10 | 2 | 0 | 0 | +0.106 (+0.091 .. +0.121) | -0.010 | 100% | n < 100: descriptive |
| keltner_breakout@v14 | 10 | 2 | 0 | 0 | +0.122 (+0.104 .. +0.140) | -0.012 | 100% | n < 100: descriptive |
| keltner_breakout@v9 | 10 | 14 | 0 | 0 | +0.015 (-0.056 .. +0.085) | -0.032 | 86% | n < 100: descriptive |
| supertrend_ema200_trend@v13 | 4 | 7 | 0 | 0 | +0.032 (-0.031 .. +0.094) | -0.010 | 100% | n < 100: descriptive |
| supertrend_ema200_trend@v14 | 4 | 0 | 0 | 0 | - | - | - | n < 100: descriptive |
| supertrend_ema200_trend@v15 | 4 | 4 | 0 | 0 | +0.009 (-0.073 .. +0.092) | -0.017 | 100% | n < 100: descriptive |
| tokyo_fix_gotobi@v2 | 3 | 18 | 0 | 0 | -0.038 (-0.095 .. +0.019) | +0.009 | 100% | n < 100: descriptive |
| tokyo_fix_gotobi@v3 | 3 | 15 | 0 | 0 | -0.064 (-0.132 .. +0.004) | +0.058 | 100% | n < 100: descriptive |
| tokyo_fix_gotobi@v4 | 3 | 15 | 0 | 0 | +0.010 (-0.086 .. +0.107) | +0.061 | 100% | n < 100: descriptive |
| tokyo_fix_gotobi@v5 | 3 | 15 | 0 | 0 | -0.030 (-0.096 .. +0.036) | +0.037 | 100% | n < 100: descriptive |
| xauusd_h4_donchian@v7 | 1 | 0 | 0 | 0 | - | - | - | n < 100: descriptive |
| xauusd_h4_donchian@v8 | 1 | 0 | 0 | 0 | - | - | - | n < 100: descriptive |

## ger40_h1_dual_ma_long_trend@v6 (2026-11-03 .. 2026-12-03)
Backtest 3Y interval half-width: 0.142R a trade.
- 2026-11-27T16:00:00Z GER40 H1 long: demo +1.71R (TIME), twin +1.88R (TIME), gap -0.16R
- 2026-11-04T16:00:00Z GER40 H1 long: demo -1.21R (SL), twin -1.05R (SL), gap -0.16R
- 2026-12-02T16:00:00Z GER40 H1 long: demo -1.16R (SL), twin -1.05R (SL), gap -0.11R
- 2026-11-13T16:00:00Z GER40 H1 long: demo +2.31R (TIME), twin +1.90R (TIME), gap +0.41R
- 2026-11-09T16:00:00Z GER40 H1 long: demo +4.13R (TP), twin +3.64R (TP), gap +0.50R

## ger40_h1_dual_ma_long_trend@v7 (2026-11-03 .. 2026-12-03)
Backtest 3Y interval half-width: 0.142R a trade.
- 2026-11-27T16:00:00Z GER40 H1 long: demo +1.67R (TIME), twin +1.88R (TIME), gap -0.20R
- 2026-11-04T16:00:00Z GER40 H1 long: demo -1.18R (SL), twin -1.05R (SL), gap -0.13R
- 2026-12-02T16:00:00Z GER40 H1 long: demo -1.18R (SL), twin -1.05R (SL), gap -0.13R
- 2026-12-01T16:00:00Z GER40 H1 long: demo +4.13R (TP), twin +3.64R (TP), gap +0.49R
- 2026-11-09T16:00:00Z GER40 H1 long: demo +4.13R (TP), twin +3.64R (TP), gap +0.50R

## index_orb@v4 (2026-11-03 .. 2026-12-03)
Backtest 3Y interval half-width: 0.152R a trade.
- 2026-11-09T14:35:00Z NAS100 M5 long: demo +3.69R (FLATTEN), twin +3.86R (FLATTEN), gap -0.17R
- 2026-11-18T14:35:00Z NAS100 M5 short: demo -1.07R (SL), twin -1.00R (SL), gap -0.06R
- 2026-11-19T14:35:00Z NAS100 M5 long: demo -1.06R (SL), twin -1.00R (SL), gap -0.06R
- 2026-11-26T14:35:00Z NAS100 M5 long: demo -1.06R (SL), twin -1.01R (SL), gap -0.05R
- 2026-11-12T14:35:00Z NAS100 M5 long: demo +0.98R (FLATTEN), twin +1.02R (FLATTEN), gap -0.04R

## index_orb@v5 (2026-11-03 .. 2026-12-03)
Backtest 3Y interval half-width: 0.171R a trade.
- 2026-11-12T14:35:00Z NAS100 M5 long: demo +0.97R (FLATTEN), twin +1.02R (FLATTEN), gap -0.05R

## keltner_breakout@v10 (2026-11-03 .. 2026-12-03)
Backtest 3Y interval half-width: 0.098R a trade.
- 2026-11-04T14:00:00Z GER40 H4 long: demo -1.15R (SL), twin -1.01R (SL), gap -0.14R
- 2026-11-23T16:00:00Z GER40 H1 long: demo -1.04R (SIGNAL), twin -0.91R (SIGNAL), gap -0.13R
- 2026-11-12T07:00:00Z GER40 H1 long: demo -1.12R (SL), twin -1.01R (SL), gap -0.12R
- 2026-11-12T10:00:00Z GER40 H4 long: demo -1.12R (SL), twin -1.00R (SL), gap -0.11R
- 2026-11-20T16:00:00Z BTCUSD H1 short: demo +0.79R (FLATTEN), twin +0.85R (FLATTEN), gap -0.06R

## keltner_breakout@v11 (2026-11-03 .. 2026-12-03)
Backtest 3Y interval half-width: 0.144R a trade.
- 2026-12-01T15:00:00Z XTIUSD H1 long: demo +0.17R (SIGNAL), twin +0.10R (SIGNAL), gap +0.07R
- 2026-11-25T15:00:00Z XTIUSD H1 long: demo +0.00R (SIGNAL), twin -0.10R (SIGNAL), gap +0.11R

## keltner_breakout@v12 (2026-11-03 .. 2026-12-03)
Backtest 3Y interval half-width: 0.122R a trade.
- 2026-11-04T14:00:00Z GER40 H4 long: demo -1.15R (SL), twin -1.01R (SL), gap -0.14R
- 2026-11-12T07:00:00Z GER40 H1 long: demo -1.12R (SL), twin -1.01R (SL), gap -0.12R
- 2026-11-12T10:00:00Z GER40 H4 long: demo -1.11R (SL), twin -1.00R (SL), gap -0.11R
- 2026-11-04T10:00:00Z GER40 H1 long: demo +2.01R (SIGNAL), twin +1.84R (SIGNAL), gap +0.17R
- 2026-11-09T14:00:00Z GER40 H1 long: demo +1.99R (SIGNAL), twin +1.69R (SIGNAL), gap +0.30R

## keltner_breakout@v13 (2026-11-03 .. 2026-12-03)
Backtest 3Y interval half-width: 0.111R a trade.
- 2026-12-01T15:00:00Z XTIUSD H1 long: demo +0.20R (SIGNAL), twin +0.10R (SIGNAL), gap +0.10R
- 2026-11-25T15:00:00Z XTIUSD H1 long: demo +0.00R (SIGNAL), twin -0.10R (SIGNAL), gap +0.11R

## keltner_breakout@v14 (2026-11-03 .. 2026-12-03)
Backtest 3Y interval half-width: 0.112R a trade.
- 2026-12-01T15:00:00Z XTIUSD H1 long: demo +0.22R (SIGNAL), twin +0.10R (SIGNAL), gap +0.12R
- 2026-11-25T15:00:00Z XTIUSD H1 long: demo +0.02R (SIGNAL), twin -0.10R (SIGNAL), gap +0.13R

## keltner_breakout@v9 (2026-11-03 .. 2026-12-03)
Backtest 3Y interval half-width: 0.106R a trade.
- 2026-11-23T16:00:00Z GER40 H1 long: demo -1.13R (OFFLINE_SL), twin -0.91R (SIGNAL), gap -0.22R
- 2026-11-04T14:00:00Z GER40 H4 long: demo -1.15R (SL), twin -1.01R (SL), gap -0.14R
- 2026-11-12T07:00:00Z GER40 H1 long: demo -1.13R (SL), twin -1.01R (SL), gap -0.12R
- 2026-11-12T10:00:00Z GER40 H4 long: demo -1.11R (SL), twin -1.00R (SL), gap -0.11R
- 2026-12-02T15:00:00Z GER40 H1 long: demo -0.68R (SIGNAL), twin -0.64R (SIGNAL), gap -0.04R

## supertrend_ema200_trend@v13 (2026-11-03 .. 2026-12-03)
Backtest 3Y interval half-width: 0.130R a trade.
- 2026-12-01T02:00:00Z XAUUSD H4 short: demo -0.99R (SIGNAL), twin -0.91R (SIGNAL), gap -0.09R
- 2026-12-01T16:00:00Z XAUUSD H1 short: demo -0.32R (SIGNAL), twin -0.31R (SIGNAL), gap -0.01R
- 2026-11-30T20:00:00Z BTCUSD H4 short: demo -1.00R (SL), twin -1.01R (SL), gap +0.01R
- 2026-11-24T16:00:00Z BTCUSD H4 short: demo -0.26R (SIGNAL), twin -0.27R (SIGNAL), gap +0.01R
- 2026-11-28T12:00:00Z BTCUSD H4 short: demo -0.39R (SIGNAL), twin -0.40R (SIGNAL), gap +0.01R

## supertrend_ema200_trend@v15 (2026-11-03 .. 2026-12-03)
Backtest 3Y interval half-width: 0.193R a trade.
- 2026-12-01T02:00:00Z XAUUSD H4 short: demo -0.99R (SIGNAL), twin -0.91R (SIGNAL), gap -0.09R
- 2026-11-24T16:00:00Z BTCUSD H4 short: demo -0.25R (SIGNAL), twin -0.27R (SIGNAL), gap +0.02R
- 2026-11-28T12:00:00Z BTCUSD H4 short: demo -0.38R (SIGNAL), twin -0.40R (SIGNAL), gap +0.02R
- 2026-11-19T17:00:00Z BTCUSD H1 short: demo +2.95R (SIGNAL), twin +2.86R (SIGNAL), gap +0.08R

## tokyo_fix_gotobi@v2 (2026-11-03 .. 2026-12-03)
Backtest 3Y interval half-width: 0.076R a trade.
- 2026-11-25T00:55:00Z GBPJPY M5 short: demo +0.03R (TIME), twin +0.20R (TIME), gap -0.17R
- 2026-11-10T00:55:00Z EURJPY M5 short: demo +0.01R (TIME), twin +0.17R (TIME), gap -0.16R
- 2026-11-10T00:55:00Z USDJPY M5 short: demo +0.21R (TIME), twin +0.37R (TIME), gap -0.16R
- 2026-11-25T00:55:00Z EURJPY M5 short: demo +0.12R (TIME), twin +0.26R (TIME), gap -0.14R
- 2026-11-20T00:55:00Z EURJPY M5 short: demo +0.28R (TIME), twin +0.41R (TIME), gap -0.13R

## tokyo_fix_gotobi@v3 (2026-11-03 .. 2026-12-03)
Backtest 3Y interval half-width: 0.081R a trade.
- 2026-11-25T00:55:00Z GBPJPY M5 short: demo -0.04R (TIME), twin +0.20R (TIME), gap -0.23R
- 2026-11-25T00:55:00Z EURJPY M5 short: demo +0.06R (TIME), twin +0.26R (TIME), gap -0.19R
- 2026-11-20T00:55:00Z GBPJPY M5 short: demo -0.19R (TIME), twin -0.03R (TIME), gap -0.16R
- 2026-11-20T00:55:00Z EURJPY M5 short: demo +0.25R (TIME), twin +0.41R (TIME), gap -0.15R
- 2026-11-20T00:55:00Z USDJPY M5 short: demo +0.11R (TIME), twin +0.24R (TIME), gap -0.13R

## tokyo_fix_gotobi@v4 (2026-11-03 .. 2026-12-03)
Backtest 3Y interval half-width: 0.096R a trade.
- 2026-11-20T00:55:00Z EURJPY M5 short: demo +0.31R (TIME), twin +0.51R (TIME), gap -0.19R
- 2026-11-25T00:55:00Z GBPJPY M5 short: demo -0.24R (TIME), twin -0.08R (TIME), gap -0.16R
- 2026-11-20T00:55:00Z GBPJPY M5 short: demo -0.10R (TIME), twin +0.05R (TIME), gap -0.15R
- 2026-11-20T00:55:00Z USDJPY M5 short: demo +0.16R (TIME), twin +0.30R (TIME), gap -0.13R
- 2026-11-25T00:55:00Z USDJPY M5 short: demo -0.34R (TIME), twin -0.21R (TIME), gap -0.13R

## tokyo_fix_gotobi@v5 (2026-11-03 .. 2026-12-03)
Backtest 3Y interval half-width: 0.057R a trade.
- 2026-11-25T00:55:00Z GBPJPY M5 short: demo -0.03R (TIME), twin +0.13R (TIME), gap -0.17R
- 2026-11-20T00:55:00Z EURJPY M5 short: demo +0.12R (TIME), twin +0.27R (TIME), gap -0.15R
- 2026-11-20T00:55:00Z GBPJPY M5 short: demo -0.15R (TIME), twin -0.02R (TIME), gap -0.13R
- 2026-11-25T00:55:00Z EURJPY M5 short: demo +0.05R (TIME), twin +0.17R (TIME), gap -0.12R
- 2026-11-20T00:55:00Z USDJPY M5 short: demo +0.04R (TIME), twin +0.16R (TIME), gap -0.12R
