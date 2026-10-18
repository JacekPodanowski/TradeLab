# JOB trend-volk-wide | filter | xauusd_h4_donchian@v6, xauusd_h4_breakout_ema@v2, golden_master@v10, ger40_h1_dual_ma_long_trend@v7, keltner_d1_trend@v3, nas100_macd_session@v2, crypto_donchian_trend@v2 | 2026-10-18 02:00 UTC | 150 runs in 1121s
Q: Do the library's other trend rules earn more when the year's move is large against its own volatility?
read: mean R per trade ±90% interval (per trade); an edge shows only when the interval stays above 0; `screen ✓` = worth a closer look (the gate screen.job, docs/EVIDENCE.md: a screen, not a verdict); `n<100` = too few trades to conclude anything; `!` = data warning; every period ends where the holdout begins.
filters: `+name` = the version with the filter added (the trades it keeps), `-name` = with its negation (the trades it removes; a condition still unknown, e.g. in warm-up, blocks both). A filter helps when + beats base and - is below it, both by more than the intervals; every + variant is counted for the evolver's FDR (data/research/jobs/variants.jsonl).
score = the swing score of the variant's tracks together, total R ÷ (sd of daily R × √days): the measure the better-version switch compares (CLAUDE.md task F); a version wins on a higher score, not a higher mean, so a filter whose + scores below base removes trades that still pay.

## By variant and period (tracks pooled)
| strategy | variant | period | N | R | mean R/tr ±90% | score | note |
|---|---|---|---|---|---|---|---|
| xauusd_h4_donchian@v6 | base | 5Y | 131 | +52.2 | +0.398 ±0.210 | +3.07 | screen ✓ |
| xauusd_h4_donchian@v6 | base | 10Y | 215 | +41.8 | +0.194 ±0.162 | +2.00 | screen ✓ |
| xauusd_h4_donchian@v6 | +volk05 | 5Y | 103 | +52.5 | +0.510 ±0.238 | +3.35 | screen ✓ |
| xauusd_h4_donchian@v6 | +volk05 | 10Y | 167 | +47.9 | +0.287 ±0.186 | +2.53 | screen ✓ |
| xauusd_h4_donchian@v6 | -volk05 | 5Y | 30 | -2.4 | -0.080 ±0.405 | -0.34 | n<100 |
| xauusd_h4_donchian@v6 | -volk05 | 10Y | 50 | -8.2 | -0.164 ±0.313 | -0.88 | n<100 |
| xauusd_h4_donchian@v6 | +volk10 | 5Y | 72 | +36.3 | +0.504 ±0.285 | +2.77 | n<100 screen ✓ |
| xauusd_h4_donchian@v6 | +volk10 | 10Y | 113 | +31.7 | +0.280 ±0.226 | +2.03 | screen ✓ |
| xauusd_h4_donchian@v6 | -volk10 | 5Y | 61 | +19.6 | +0.322 ±0.307 | +1.75 | n<100 screen ✓ |
| xauusd_h4_donchian@v6 | -volk10 | 10Y | 108 | +18.7 | +0.173 ±0.228 | +1.26 | screen ✓ |
| xauusd_h4_breakout_ema@v2 | base | 5Y | 142 | +46.6 | +0.328 ±0.195 | +2.73 | screen ✓ |
| xauusd_h4_breakout_ema@v2 | base | 10Y | 241 | +40.9 | +0.170 ±0.147 | +1.91 | screen ✓ |
| xauusd_h4_breakout_ema@v2 | +volk05 | 5Y | 113 | +44.6 | +0.395 ±0.222 | +2.84 | screen ✓ |
| xauusd_h4_breakout_ema@v2 | +volk05 | 10Y | 187 | +45.3 | +0.242 ±0.169 | +2.35 | screen ✓ |
| xauusd_h4_breakout_ema@v2 | -volk05 | 5Y | 30 | +1.0 | +0.032 ±0.391 | +0.14 | n<100 |
| xauusd_h4_breakout_ema@v2 | -volk05 | 10Y | 55 | -5.4 | -0.099 ±0.290 | -0.56 | n<100 |
| xauusd_h4_breakout_ema@v2 | +volk10 | 5Y | 80 | +34.1 | +0.426 ±0.264 | +2.54 | n<100 screen ✓ |
| xauusd_h4_breakout_ema@v2 | +volk10 | 10Y | 127 | +28.2 | +0.222 ±0.204 | +1.77 | screen ✓ |
| xauusd_h4_breakout_ema@v2 | -volk10 | 5Y | 65 | +15.3 | +0.236 ±0.284 | +1.40 | n<100 screen ✓ |
| xauusd_h4_breakout_ema@v2 | -volk10 | 10Y | 121 | +15.4 | +0.128 ±0.207 | +1.03 | screen ✓ |
| golden_master@v10 | base | 5Y | 183 | +66.2 | +0.362 ±0.231 | +2.50 | screen ✓ |
| golden_master@v10 | base | 10Y | 311 | +55.4 | +0.178 ±0.171 | +1.68 | screen ✓ |
| golden_master@v10 | +volk05 | 5Y | 142 | +52.8 | +0.372 ±0.262 | +2.26 | screen ✓ |
| golden_master@v10 | +volk05 | 10Y | 221 | +37.0 | +0.168 ±0.199 | +1.35 | screen ✓ |
| golden_master@v10 | -volk05 | 5Y | 42 | +12.4 | +0.294 ±0.489 | +0.98 | n<100 screen ✓ |
| golden_master@v10 | -volk05 | 10Y | 92 | +21.0 | +0.228 ±0.334 | +1.12 | n<100 screen ✓ |
| golden_master@v10 | +volk10 | 5Y | 92 | +20.3 | +0.221 ±0.306 | +1.15 | n<100 screen ✓ |
| golden_master@v10 | +volk10 | 10Y | 136 | +13.6 | +0.100 ±0.242 | +0.66 |  |
| golden_master@v10 | -volk10 | 5Y | 91 | +45.9 | +0.505 ±0.347 | +2.33 | n<100 screen ✓ |
| golden_master@v10 | -volk10 | 10Y | 176 | +45.3 | +0.257 ±0.239 | +1.74 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v7 | base | 5Y | 390 | +89.8 | +0.230 ±0.118 | +3.26 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v7 | base | 10Y | 642 | +92.1 | +0.144 ±0.085 | +2.84 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v7 | +volk05 | 5Y | 349 | +80.0 | +0.229 ±0.125 | +3.08 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v7 | +volk05 | 10Y | 487 | +81.5 | +0.167 ±0.098 | +2.85 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v7 | -volk05 | 5Y | 41 | +9.8 | +0.239 ±0.382 | +1.07 | n<100 screen ✓ |
| ger40_h1_dual_ma_long_trend@v7 | -volk05 | 10Y | 155 | +10.6 | +0.069 ±0.169 | +0.69 |  |
| ger40_h1_dual_ma_long_trend@v7 | +volk10 | 5Y | 221 | +23.2 | +0.105 ±0.150 | +1.19 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v7 | +volk10 | 10Y | 317 | +32.5 | +0.102 ±0.116 | +1.49 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v7 | -volk10 | 5Y | 169 | +66.6 | +0.394 ±0.189 | +3.43 | screen ✓ |
| ger40_h1_dual_ma_long_trend@v7 | -volk10 | 10Y | 325 | +59.7 | +0.184 ±0.124 | +2.48 | screen ✓ |
| keltner_d1_trend@v3 | base | 5Y | 158 | +43.0 | +0.272 ±0.235 | +1.88 | screen ✓ |
| keltner_d1_trend@v3 | base | 10Y | 288 | +40.1 | +0.139 ±0.155 | +1.46 | screen ✓ |
| keltner_d1_trend@v3 | +volk05 | 5Y | 122 | +44.6 | +0.366 ±0.292 | +2.04 | screen ✓ |
| keltner_d1_trend@v3 | +volk05 | 10Y | 224 | +38.1 | +0.170 ±0.187 | +1.48 | screen ✓ |
| keltner_d1_trend@v3 | -volk05 | 5Y | 47 | +1.8 | +0.038 ±0.260 | +0.24 | n<100 |
| keltner_d1_trend@v3 | -volk05 | 10Y | 88 | +2.2 | +0.025 ±0.202 | +0.20 | n<100 |
| keltner_d1_trend@v3 | +volk10 | 5Y | 96 | +15.8 | +0.165 ±0.293 | +0.93 | n<100 screen ✓ |
| keltner_d1_trend@v3 | +volk10 | 10Y | 172 | +12.8 | +0.074 ±0.200 | +0.60 |  |
| keltner_d1_trend@v3 | -volk10 | 5Y | 90 | +23.7 | +0.263 ±0.296 | +1.45 | n<100 screen ✓ |
| keltner_d1_trend@v3 | -volk10 | 10Y | 156 | +20.9 | +0.134 ±0.203 | +1.08 | screen ✓ |
| nas100_macd_session@v2 | base | 5Y | 360 | +33.6 | +0.093 ±0.087 | +1.76 | screen ✓ |
| nas100_macd_session@v2 | base | 10Y | 648 | +20.6 | +0.032 ±0.064 | +0.82 |  |
| nas100_macd_session@v2 | +volk05 | 5Y | 269 | +29.7 | +0.110 ±0.101 | +1.81 | screen ✓ |
| nas100_macd_session@v2 | +volk05 | 10Y | 485 | +39.6 | +0.082 ±0.074 | +1.83 | screen ✓ |
| nas100_macd_session@v2 | -volk05 | 5Y | 92 | +2.9 | +0.032 ±0.173 | +0.30 | n<100 |
| nas100_macd_session@v2 | -volk05 | 10Y | 165 | -19.6 | -0.118 ±0.127 | -1.50 |  |
| nas100_macd_session@v2 | +volk10 | 5Y | 172 | +20.2 | +0.117 ±0.126 | +1.56 | screen ✓ |
| nas100_macd_session@v2 | +volk10 | 10Y | 336 | +18.7 | +0.056 ±0.088 | +1.06 | screen ✓ |
| nas100_macd_session@v2 | -volk10 | 5Y | 190 | +11.4 | +0.060 ±0.121 | +0.81 |  |
| nas100_macd_session@v2 | -volk10 | 10Y | 314 | -0.2 | -0.001 ±0.093 | -0.01 |  |
| crypto_donchian_trend@v2 | base | 5Y | 75 | +40.4 | +0.539 ±0.482 | +1.79 | n<100 screen ✓ |
| crypto_donchian_trend@v2 | base | 10Y | 126 | +67.8 | +0.538 ±0.388 | +2.20 | screen ✓ |
| crypto_donchian_trend@v2 | +volk05 | 5Y | 37 | +18.8 | +0.509 ±0.776 | +1.07 | n<100 screen ✓ |
| crypto_donchian_trend@v2 | +volk05 | 10Y | 69 | +43.2 | +0.626 ±0.535 | +1.89 | n<100 screen ✓ |
| crypto_donchian_trend@v2 | -volk05 | 5Y | 33 | +12.5 | +0.378 ±0.644 | +0.95 | n<100 screen ✓ |
| crypto_donchian_trend@v2 | -volk05 | 10Y | 54 | +4.3 | +0.080 ±0.488 | +0.27 | n<100 |
| crypto_donchian_trend@v2 | +volk10 | 5Y | 25 | +10.8 | +0.430 ±0.759 | +0.96 | n<100 |
| crypto_donchian_trend@v2 | +volk10 | 10Y | 55 | +32.8 | +0.596 ±0.567 | +1.71 | n<100 screen ✓ |
| crypto_donchian_trend@v2 | -volk10 | 5Y | 50 | +37.7 | +0.755 ±0.681 | +1.77 | n<100 screen ✓ |
| crypto_donchian_trend@v2 | -volk10 | 10Y | 77 | +37.4 | +0.486 ±0.514 | +1.50 | n<100 screen ✓ |

## Runs
| strategy | variant | symbol | tf | period | N | R | mean R/tr ±90% | PF | max DD R | note |
|---|---|---|---|---|---|---|---|---|---|---|
| xauusd_h4_donchian@v6 | base | XAUUSD | H4 | 5Y | 131 | +52.2 | +0.398 ±0.210 | 1.764 | 10.0 |  |
| xauusd_h4_donchian@v6 | base | XAUUSD | H4 | 10Y | 215 | +41.8 | +0.194 ±0.162 | 1.324 | 14.4 |  |
| xauusd_h4_donchian@v6 | +volk05 | XAUUSD | H4 | 5Y | 103 | +52.5 | +0.510 ±0.238 | 2.048 | 5.7 |  |
| xauusd_h4_donchian@v6 | +volk05 | XAUUSD | H4 | 10Y | 167 | +47.9 | +0.287 ±0.186 | 1.506 | 13.5 |  |
| xauusd_h4_donchian@v6 | -volk05 | XAUUSD | H4 | 5Y | 30 | -2.4 | -0.080 ±0.405 | 0.881 | 9.6 | n<100 |
| xauusd_h4_donchian@v6 | -volk05 | XAUUSD | H4 | 10Y | 50 | -8.2 | -0.164 ±0.313 | 0.775 | 9.6 | n<100 |
| xauusd_h4_donchian@v6 | +volk10 | XAUUSD | H4 | 5Y | 72 | +36.3 | +0.504 ±0.285 | 2.043 | 5.4 | n<100 |
| xauusd_h4_donchian@v6 | +volk10 | XAUUSD | H4 | 10Y | 113 | +31.7 | +0.280 ±0.226 | 1.494 | 11.7 |  |
| xauusd_h4_donchian@v6 | -volk10 | XAUUSD | H4 | 5Y | 61 | +19.6 | +0.322 ±0.307 | 1.587 | 9.6 | n<100 |
| xauusd_h4_donchian@v6 | -volk10 | XAUUSD | H4 | 10Y | 108 | +18.7 | +0.173 ±0.228 | 1.283 | 9.6 |  |
| xauusd_h4_breakout_ema@v2 | base | XAUUSD | H4 | 5Y | 142 | +46.6 | +0.328 ±0.195 | 1.636 | 9.2 |  |
| xauusd_h4_breakout_ema@v2 | base | XAUUSD | H4 | 10Y | 241 | +40.9 | +0.170 ±0.147 | 1.296 | 11.5 |  |
| xauusd_h4_breakout_ema@v2 | +volk05 | XAUUSD | H4 | 5Y | 113 | +44.6 | +0.395 ±0.222 | 1.787 | 6.3 |  |
| xauusd_h4_breakout_ema@v2 | +volk05 | XAUUSD | H4 | 10Y | 187 | +45.3 | +0.242 ±0.169 | 1.444 | 13.7 |  |
| xauusd_h4_breakout_ema@v2 | -volk05 | XAUUSD | H4 | 5Y | 30 | +1.0 | +0.032 ±0.391 | 1.054 | 9.5 | n<100 |
| xauusd_h4_breakout_ema@v2 | -volk05 | XAUUSD | H4 | 10Y | 55 | -5.4 | -0.099 ±0.290 | 0.853 | 10.7 | n<100 |
| xauusd_h4_breakout_ema@v2 | +volk10 | XAUUSD | H4 | 5Y | 80 | +34.1 | +0.426 ±0.264 | 1.882 | 6.3 | n<100 |
| xauusd_h4_breakout_ema@v2 | +volk10 | XAUUSD | H4 | 10Y | 127 | +28.2 | +0.222 ±0.204 | 1.409 | 12.9 |  |
| xauusd_h4_breakout_ema@v2 | -volk10 | XAUUSD | H4 | 5Y | 65 | +15.3 | +0.236 ±0.284 | 1.429 | 9.2 | n<100 |
| xauusd_h4_breakout_ema@v2 | -volk10 | XAUUSD | H4 | 10Y | 121 | +15.4 | +0.128 ±0.207 | 1.213 | 11.5 |  |
| golden_master@v10 | base | XAUUSD | H1 | 5Y | 183 | +66.2 | +0.362 ±0.231 | 1.632 | 8.2 |  |
| golden_master@v10 | base | XAUUSD | H1 | 10Y | 311 | +55.4 | +0.178 ±0.171 | 1.283 | 36.0 |  |
| golden_master@v10 | +volk05 | XAUUSD | H1 | 5Y | 142 | +52.8 | +0.372 ±0.262 | 1.66 | 7.7 |  |
| golden_master@v10 | +volk05 | XAUUSD | H1 | 10Y | 221 | +37.0 | +0.168 ±0.199 | 1.276 | 23.1 |  |
| golden_master@v10 | -volk05 | XAUUSD | H1 | 5Y | 42 | +12.4 | +0.294 ±0.489 | 1.479 | 7.6 | n<100 |
| golden_master@v10 | -volk05 | XAUUSD | H1 | 10Y | 92 | +21.0 | +0.228 ±0.334 | 1.335 | 16.1 | n<100 |
| golden_master@v10 | +volk10 | XAUUSD | H1 | 5Y | 92 | +20.3 | +0.221 ±0.306 | 1.381 | 7.7 | n<100 |
| golden_master@v10 | +volk10 | XAUUSD | H1 | 10Y | 136 | +13.6 | +0.100 ±0.242 | 1.166 | 15.0 |  |
| golden_master@v10 | -volk10 | XAUUSD | H1 | 5Y | 91 | +45.9 | +0.505 ±0.347 | 1.892 | 9.6 | n<100 |
| golden_master@v10 | -volk10 | XAUUSD | H1 | 10Y | 176 | +45.3 | +0.257 ±0.239 | 1.398 | 25.9 |  |
| ger40_h1_dual_ma_long_trend@v7 | base | GER40 | H1 | 5Y | 390 | +89.8 | +0.230 ±0.118 | 1.512 | 14.0 |  |
| ger40_h1_dual_ma_long_trend@v7 | base | GER40 | H1 | 10Y | 642 | +92.1 | +0.144 ±0.085 | 1.325 | 14.6 |  |
| ger40_h1_dual_ma_long_trend@v7 | +volk05 | GER40 | H1 | 5Y | 349 | +80.0 | +0.229 ±0.125 | 1.511 | 10.7 |  |
| ger40_h1_dual_ma_long_trend@v7 | +volk05 | GER40 | H1 | 10Y | 487 | +81.5 | +0.167 ±0.098 | 1.386 | 10.7 |  |
| ger40_h1_dual_ma_long_trend@v7 | -volk05 | GER40 | H1 | 5Y | 41 | +9.8 | +0.239 ±0.382 | 1.52 | 12.5 | n<100 |
| ger40_h1_dual_ma_long_trend@v7 | -volk05 | GER40 | H1 | 10Y | 155 | +10.6 | +0.069 ±0.169 | 1.146 | 19.1 |  |
| ger40_h1_dual_ma_long_trend@v7 | +volk10 | GER40 | H1 | 5Y | 221 | +23.2 | +0.105 ±0.150 | 1.222 | 11.1 |  |
| ger40_h1_dual_ma_long_trend@v7 | +volk10 | GER40 | H1 | 10Y | 317 | +32.5 | +0.102 ±0.116 | 1.236 | 11.1 |  |
| ger40_h1_dual_ma_long_trend@v7 | -volk10 | GER40 | H1 | 5Y | 169 | +66.6 | +0.394 ±0.189 | 1.94 | 14.0 |  |
| ger40_h1_dual_ma_long_trend@v7 | -volk10 | GER40 | H1 | 10Y | 325 | +59.7 | +0.184 ±0.124 | 1.407 | 17.0 |  |
| keltner_d1_trend@v3 | base | BTCUSD | H4 | 5Y | 16 | +12.6 | +0.785 ±1.008 | 3.139 | 2.0 | n<100 |
| keltner_d1_trend@v3 | base | BTCUSD | H4 | 10Y | 33 | +19.6 | +0.593 ±0.604 | 2.553 | 4.2 | n<100 ! |
| keltner_d1_trend@v3 | base | XAUUSD | H4 | 5Y | 26 | +7.0 | +0.269 ±0.564 | 1.593 | 3.6 | n<100 |
| keltner_d1_trend@v3 | base | XAUUSD | H4 | 10Y | 38 | +10.5 | +0.277 ±0.437 | 1.623 | 3.6 | n<100 |
| keltner_d1_trend@v3 | base | NAS100 | H4 | 5Y | 20 | +2.5 | +0.123 ±0.392 | 1.38 | 1.9 | n<100 |
| keltner_d1_trend@v3 | base | NAS100 | H4 | 10Y | 43 | -4.6 | -0.107 ±0.222 | 0.728 | 8.2 | n<100 |
| keltner_d1_trend@v3 | base | GER40 | H4 | 5Y | 19 | -0.6 | -0.029 ±0.459 | 0.936 | 4.9 | n<100 |
| keltner_d1_trend@v3 | base | GER40 | H4 | 10Y | 34 | -4.5 | -0.132 ±0.293 | 0.721 | 8.9 | n<100 |
| keltner_d1_trend@v3 | base | US500 | H4 | 5Y | 14 | +3.4 | +0.242 ±0.520 | 1.799 | 2.2 | n<100 |
| keltner_d1_trend@v3 | base | US500 | H4 | 10Y | 41 | -4.4 | -0.108 ±0.324 | 0.769 | 11.4 | n<100 |
| keltner_d1_trend@v3 | base | XAGUSD | H4 | 5Y | 19 | +10.0 | +0.525 ±0.912 | 2.364 | 3.8 | n<100 |
| keltner_d1_trend@v3 | base | XAGUSD | H4 | 10Y | 31 | +11.6 | +0.376 ±0.642 | 1.848 | 5.9 | n<100 |
| keltner_d1_trend@v3 | base | ETHUSD | H4 | 5Y | 17 | +1.4 | +0.084 ±0.619 | 1.177 | 2.8 | n<100 |
| keltner_d1_trend@v3 | base | ETHUSD | H4 | 10Y | 34 | +5.7 | +0.168 ±0.421 | 1.358 | 3.2 | n<100 ! |
| keltner_d1_trend@v3 | base | USDJPY | H4 | 5Y | 27 | +6.8 | +0.250 ±0.689 | 1.568 | 4.0 | n<100 |
| keltner_d1_trend@v3 | base | USDJPY | H4 | 10Y | 34 | +6.2 | +0.183 ±0.558 | 1.43 | 4.0 | n<100 |
| keltner_d1_trend@v3 | +volk05 | BTCUSD | H4 | 5Y | 15 | +12.6 | +0.842 ±1.076 | 3.17 | 1.8 | n<100 |
| keltner_d1_trend@v3 | +volk05 | BTCUSD | H4 | 10Y | 30 | +19.1 | +0.637 ±0.663 | 2.589 | 3.7 | n<100 ! |
| keltner_d1_trend@v3 | +volk05 | XAUUSD | H4 | 5Y | 21 | +6.0 | +0.286 ±0.663 | 1.631 | 3.6 | n<100 |
| keltner_d1_trend@v3 | +volk05 | XAUUSD | H4 | 10Y | 30 | +9.9 | +0.329 ±0.503 | 1.768 | 3.6 | n<100 |
| keltner_d1_trend@v3 | +volk05 | NAS100 | H4 | 5Y | 18 | +1.9 | +0.107 ±0.429 | 1.314 | 3.3 | n<100 |
| keltner_d1_trend@v3 | +volk05 | NAS100 | H4 | 10Y | 40 | -6.9 | -0.174 ±0.234 | 0.602 | 10.0 | n<100 |
| keltner_d1_trend@v3 | +volk05 | GER40 | H4 | 5Y | 18 | -0.6 | -0.035 ±0.467 | 0.924 | 4.5 | n<100 |
| keltner_d1_trend@v3 | +volk05 | GER40 | H4 | 10Y | 26 | -1.3 | -0.052 ±0.361 | 0.888 | 5.2 | n<100 |
| keltner_d1_trend@v3 | +volk05 | US500 | H4 | 5Y | 12 | +2.3 | +0.188 ±0.583 | 1.533 | 3.4 | n<100 |
| keltner_d1_trend@v3 | +volk05 | US500 | H4 | 10Y | 34 | -3.3 | -0.098 ±0.379 | 0.798 | 9.2 | n<100 |
| keltner_d1_trend@v3 | +volk05 | XAGUSD | H4 | 5Y | 13 | +9.6 | +0.737 ±1.273 | 3.059 | 3.4 | n<100 |
| keltner_d1_trend@v3 | +volk05 | XAGUSD | H4 | 10Y | 21 | +4.8 | +0.230 ±0.820 | 1.477 | 8.2 | n<100 |
| keltner_d1_trend@v3 | +volk05 | ETHUSD | H4 | 5Y | 10 | +1.4 | +0.144 ±0.966 | 1.264 | 2.5 | n<100 |
| keltner_d1_trend@v3 | +volk05 | ETHUSD | H4 | 10Y | 25 | +6.1 | +0.243 ±0.536 | 1.5 | 3.2 | n<100 ! |
| keltner_d1_trend@v3 | +volk05 | USDJPY | H4 | 5Y | 15 | +11.4 | +0.760 ±1.181 | 3.181 | 2.8 | n<100 |
| keltner_d1_trend@v3 | +volk05 | USDJPY | H4 | 10Y | 18 | +9.9 | +0.547 ±0.997 | 2.457 | 2.8 | n<100 |
| keltner_d1_trend@v3 | -volk05 | BTCUSD | H4 | 5Y | 2 | -1.1 | -0.534 ±0.115 | 0.0 | 1.1 | n<100 |
| keltner_d1_trend@v3 | -volk05 | BTCUSD | H4 | 10Y | 4 | -0.6 | -0.142 ±0.635 | 0.641 | 1.1 | n<100 ! |
| keltner_d1_trend@v3 | -volk05 | XAUUSD | H4 | 5Y | 7 | +0.8 | +0.116 ±0.768 | 1.274 | 1.9 | n<100 |
| keltner_d1_trend@v3 | -volk05 | XAUUSD | H4 | 10Y | 11 | +2.3 | +0.212 ±0.720 | 1.493 | 1.9 | n<100 |
| keltner_d1_trend@v3 | -volk05 | NAS100 | H4 | 5Y | 4 | +2.9 | +0.734 ±1.277 | 4.538 | 0.8 | n<100 |
| keltner_d1_trend@v3 | -volk05 | NAS100 | H4 | 10Y | 7 | +4.3 | +0.611 ±0.701 | 6.159 | 0.8 | n<100 |
| keltner_d1_trend@v3 | -volk05 | GER40 | H4 | 5Y | 2 | +1.6 | +0.802 ±2.034 | 4.689 | 0.4 | n<100 |
| keltner_d1_trend@v3 | -volk05 | GER40 | H4 | 10Y | 10 | -1.4 | -0.138 ±0.462 | 0.664 | 3.4 | n<100 |
| keltner_d1_trend@v3 | -volk05 | US500 | H4 | 5Y | 4 | +1.9 | +0.469 ±0.915 | 3.7 | 0.7 | n<100 |
| keltner_d1_trend@v3 | -volk05 | US500 | H4 | 10Y | 12 | -1.7 | -0.139 ±0.400 | 0.639 | 4.2 | n<100 |
| keltner_d1_trend@v3 | -volk05 | XAGUSD | H4 | 5Y | 7 | +0.9 | +0.134 ±0.801 | 1.355 | 2.5 | n<100 |
| keltner_d1_trend@v3 | -volk05 | XAGUSD | H4 | 10Y | 14 | +6.4 | +0.456 ±0.772 | 2.205 | 2.5 | n<100 |
| keltner_d1_trend@v3 | -volk05 | ETHUSD | H4 | 5Y | 8 | -0.1 | -0.010 ±0.595 | 0.97 | 2.1 | n<100 |
| keltner_d1_trend@v3 | -volk05 | ETHUSD | H4 | 10Y | 11 | -1.3 | -0.115 ±0.492 | 0.73 | 3.2 | n<100 ! |
| keltner_d1_trend@v3 | -volk05 | USDJPY | H4 | 5Y | 13 | -5.2 | -0.401 ±0.331 | 0.282 | 5.2 | n<100 |
| keltner_d1_trend@v3 | -volk05 | USDJPY | H4 | 10Y | 19 | -6.0 | -0.313 ±0.311 | 0.406 | 6.0 | n<100 |
| keltner_d1_trend@v3 | +volk10 | BTCUSD | H4 | 5Y | 12 | +7.5 | +0.621 ±1.142 | 2.522 | 2.3 | n<100 |
| keltner_d1_trend@v3 | +volk10 | BTCUSD | H4 | 10Y | 26 | +13.1 | +0.505 ±0.695 | 2.112 | 4.6 | n<100 ! |
| keltner_d1_trend@v3 | +volk10 | XAUUSD | H4 | 5Y | 15 | +3.5 | +0.232 ±0.842 | 1.469 | 3.8 | n<100 |
| keltner_d1_trend@v3 | +volk10 | XAUUSD | H4 | 10Y | 22 | +3.1 | +0.141 ±0.608 | 1.293 | 4.1 | n<100 |
| keltner_d1_trend@v3 | +volk10 | NAS100 | H4 | 5Y | 17 | -0.2 | -0.012 ±0.347 | 0.966 | 3.6 | n<100 |
| keltner_d1_trend@v3 | +volk10 | NAS100 | H4 | 10Y | 36 | -9.4 | -0.261 ±0.215 | 0.46 | 10.3 | n<100 |
| keltner_d1_trend@v3 | +volk10 | GER40 | H4 | 5Y | 16 | -4.5 | -0.282 ±0.437 | 0.463 | 6.0 | n<100 |
| keltner_d1_trend@v3 | +volk10 | GER40 | H4 | 10Y | 21 | -3.5 | -0.168 ±0.380 | 0.653 | 5.5 | n<100 |
| keltner_d1_trend@v3 | +volk10 | US500 | H4 | 5Y | 10 | -0.1 | -0.006 ±0.656 | 0.985 | 3.7 | n<100 |
| keltner_d1_trend@v3 | +volk10 | US500 | H4 | 10Y | 25 | -1.2 | -0.049 ±0.490 | 0.901 | 4.7 | n<100 |
| keltner_d1_trend@v3 | +volk10 | XAGUSD | H4 | 5Y | 10 | +8.3 | +0.831 ±1.680 | 2.674 | 4.1 | n<100 |
| keltner_d1_trend@v3 | +volk10 | XAGUSD | H4 | 10Y | 13 | +5.9 | +0.451 ±1.319 | 1.791 | 6.6 | n<100 |
| keltner_d1_trend@v3 | +volk10 | ETHUSD | H4 | 5Y | 5 | -1.2 | -0.243 ±0.590 | 0.463 | 1.2 | n<100 |
| keltner_d1_trend@v3 | +volk10 | ETHUSD | H4 | 10Y | 18 | +2.2 | +0.124 ±0.499 | 1.297 | 3.7 | n<100 ! |
| keltner_d1_trend@v3 | +volk10 | USDJPY | H4 | 5Y | 11 | +2.6 | +0.235 ±0.681 | 1.553 | 3.3 | n<100 |
| keltner_d1_trend@v3 | +volk10 | USDJPY | H4 | 10Y | 11 | +2.6 | +0.235 ±0.681 | 1.553 | 3.3 | n<100 |
| keltner_d1_trend@v3 | -volk10 | BTCUSD | H4 | 5Y | 9 | +7.8 | +0.866 ±1.244 | 3.424 | 1.3 | n<100 |
| keltner_d1_trend@v3 | -volk10 | BTCUSD | H4 | 10Y | 15 | +12.5 | +0.836 ±0.889 | 3.861 | 1.3 | n<100 ! |
| keltner_d1_trend@v3 | -volk10 | XAUUSD | H4 | 5Y | 12 | +2.7 | +0.225 ±0.680 | 1.522 | 2.8 | n<100 |
| keltner_d1_trend@v3 | -volk10 | XAUUSD | H4 | 10Y | 19 | +5.7 | +0.298 ±0.550 | 1.707 | 2.8 | n<100 |
| keltner_d1_trend@v3 | -volk10 | NAS100 | H4 | 5Y | 6 | +3.0 | +0.492 ±1.015 | 2.965 | 0.8 | n<100 |
| keltner_d1_trend@v3 | -volk10 | NAS100 | H4 | 10Y | 14 | +1.9 | +0.139 ±0.472 | 1.503 | 1.9 | n<100 |
| keltner_d1_trend@v3 | -volk10 | GER40 | H4 | 5Y | 8 | +1.4 | +0.179 ±0.733 | 1.438 | 2.5 | n<100 |
| keltner_d1_trend@v3 | -volk10 | GER40 | H4 | 10Y | 18 | -3.5 | -0.193 ±0.370 | 0.608 | 7.4 | n<100 |
| keltner_d1_trend@v3 | -volk10 | US500 | H4 | 5Y | 7 | +2.1 | +0.300 ±0.621 | 2.323 | 0.9 | n<100 |
| keltner_d1_trend@v3 | -volk10 | US500 | H4 | 10Y | 20 | -5.3 | -0.266 ±0.291 | 0.433 | 8.1 | n<100 |
| keltner_d1_trend@v3 | -volk10 | XAGUSD | H4 | 5Y | 13 | -1.5 | -0.113 ±0.454 | 0.731 | 3.7 | n<100 |
| keltner_d1_trend@v3 | -volk10 | XAGUSD | H4 | 10Y | 23 | +1.6 | +0.071 ±0.500 | 1.156 | 4.4 | n<100 |
| keltner_d1_trend@v3 | -volk10 | ETHUSD | H4 | 5Y | 15 | +2.9 | +0.193 ±0.688 | 1.441 | 2.4 | n<100 |
| keltner_d1_trend@v3 | -volk10 | ETHUSD | H4 | 10Y | 20 | +3.2 | +0.160 ±0.581 | 1.33 | 2.4 | n<100 ! |
| keltner_d1_trend@v3 | -volk10 | USDJPY | H4 | 5Y | 20 | +5.3 | +0.264 ±0.897 | 1.589 | 5.6 | n<100 |
| keltner_d1_trend@v3 | -volk10 | USDJPY | H4 | 10Y | 27 | +4.7 | +0.176 ±0.677 | 1.412 | 5.6 | n<100 |
| nas100_macd_session@v2 | base | NAS100 | H1 | 5Y | 360 | +33.6 | +0.093 ±0.087 | 1.217 | 9.8 |  |
| nas100_macd_session@v2 | base | NAS100 | H1 | 10Y | 648 | +20.6 | +0.032 ±0.064 | 1.07 | 31.9 |  |
| nas100_macd_session@v2 | +volk05 | NAS100 | H1 | 5Y | 269 | +29.7 | +0.110 ±0.101 | 1.262 | 10.0 |  |
| nas100_macd_session@v2 | +volk05 | NAS100 | H1 | 10Y | 485 | +39.6 | +0.082 ±0.074 | 1.191 | 13.6 |  |
| nas100_macd_session@v2 | -volk05 | NAS100 | H1 | 5Y | 92 | +2.9 | +0.032 ±0.173 | 1.069 | 5.7 | n<100 |
| nas100_macd_session@v2 | -volk05 | NAS100 | H1 | 10Y | 165 | -19.6 | -0.118 ±0.127 | 0.778 | 25.8 |  |
| nas100_macd_session@v2 | +volk10 | NAS100 | H1 | 5Y | 172 | +20.2 | +0.117 ±0.126 | 1.282 | 10.6 |  |
| nas100_macd_session@v2 | +volk10 | NAS100 | H1 | 10Y | 336 | +18.7 | +0.056 ±0.088 | 1.127 | 15.5 |  |
| nas100_macd_session@v2 | -volk10 | NAS100 | H1 | 5Y | 190 | +11.4 | +0.060 ±0.121 | 1.133 | 8.4 |  |
| nas100_macd_session@v2 | -volk10 | NAS100 | H1 | 10Y | 314 | -0.2 | -0.001 ±0.093 | 0.998 | 24.4 |  |
| crypto_donchian_trend@v2 | base | BTCUSD | H4 | 5Y | 41 | +14.9 | +0.364 ±0.677 | 1.585 | 7.3 | n<100 |
| crypto_donchian_trend@v2 | base | BTCUSD | H4 | 10Y | 68 | +40.0 | +0.589 ±0.591 | 1.894 | 9.6 | n<100 ! |
| crypto_donchian_trend@v2 | base | ETHUSD | H4 | 5Y | 34 | +25.5 | +0.749 ±0.688 | 2.643 | 5.2 | n<100 |
| crypto_donchian_trend@v2 | base | ETHUSD | H4 | 10Y | 58 | +27.8 | +0.479 ±0.484 | 1.887 | 10.5 | n<100 ! |
| crypto_donchian_trend@v2 | +volk05 | BTCUSD | H4 | 5Y | 23 | +15.5 | +0.673 ±1.021 | 2.273 | 3.1 | n<100 |
| crypto_donchian_trend@v2 | +volk05 | BTCUSD | H4 | 10Y | 41 | +27.4 | +0.669 ±0.737 | 2.192 | 4.0 | n<100 ! |
| crypto_donchian_trend@v2 | +volk05 | ETHUSD | H4 | 5Y | 14 | +3.3 | +0.238 ±1.219 | 1.412 | 4.5 | n<100 |
| crypto_donchian_trend@v2 | +volk05 | ETHUSD | H4 | 10Y | 28 | +15.8 | +0.563 ±0.775 | 2.123 | 4.5 | n<100 ! |
| crypto_donchian_trend@v2 | -volk05 | BTCUSD | H4 | 5Y | 15 | -3.4 | -0.227 ±0.919 | 0.713 | 6.3 | n<100 |
| crypto_donchian_trend@v2 | -volk05 | BTCUSD | H4 | 10Y | 24 | -2.1 | -0.086 ±0.801 | 0.9 | 6.4 | n<100 ! |
| crypto_donchian_trend@v2 | -volk05 | ETHUSD | H4 | 5Y | 18 | +15.9 | +0.881 ±0.873 | 3.099 | 2.5 | n<100 |
| crypto_donchian_trend@v2 | -volk05 | ETHUSD | H4 | 10Y | 30 | +6.4 | +0.212 ±0.611 | 1.324 | 9.8 | n<100 ! |
| crypto_donchian_trend@v2 | +volk10 | BTCUSD | H4 | 5Y | 17 | +12.8 | +0.754 ±1.051 | 2.492 | 2.3 | n<100 |
| crypto_donchian_trend@v2 | +volk10 | BTCUSD | H4 | 10Y | 34 | +25.1 | +0.738 ±0.827 | 2.245 | 4.4 | n<100 ! |
| crypto_donchian_trend@v2 | +volk10 | ETHUSD | H4 | 5Y | 8 | -2.1 | -0.258 ±0.730 | 0.597 | 2.4 | n<100 |
| crypto_donchian_trend@v2 | +volk10 | ETHUSD | H4 | 10Y | 21 | +7.7 | +0.367 ±0.663 | 1.762 | 2.9 | n<100 ! |
| crypto_donchian_trend@v2 | -volk10 | BTCUSD | H4 | 5Y | 24 | +14.5 | +0.604 ±1.092 | 1.938 | 6.3 | n<100 |
| crypto_donchian_trend@v2 | -volk10 | BTCUSD | H4 | 10Y | 37 | +20.7 | +0.559 ±0.834 | 1.791 | 7.9 | n<100 ! |
| crypto_donchian_trend@v2 | -volk10 | ETHUSD | H4 | 5Y | 26 | +23.2 | +0.894 ±0.856 | 3.024 | 4.1 | n<100 |
| crypto_donchian_trend@v2 | -volk10 | ETHUSD | H4 | 10Y | 40 | +16.7 | +0.417 ±0.629 | 1.68 | 10.5 | n<100 ! |

Data warnings:
- keltner_d1_trend@v3|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v3|base|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v3|+volk05|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v3|+volk05|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v3|-volk05|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v3|-volk05|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v3|+volk10|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v3|+volk10|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v3|-volk10|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v3|-volk10|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- crypto_donchian_trend@v2|base|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- crypto_donchian_trend@v2|base|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- crypto_donchian_trend@v2|+volk05|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- crypto_donchian_trend@v2|+volk05|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- crypto_donchian_trend@v2|-volk05|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- crypto_donchian_trend@v2|-volk05|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- crypto_donchian_trend@v2|+volk10|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- crypto_donchian_trend@v2|+volk10|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- crypto_donchian_trend@v2|-volk10|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- crypto_donchian_trend@v2|-volk10|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
